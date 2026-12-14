// r19 (2026-12-11): the shop page test. A seller's product page with a "Try on" button.
// Address options:
//   mode=A   today: nothing of the try-on loads until "Try on" is clicked
//   mode=B   the owner's idea: after the shop page has loaded, the try-on files download at low
//            priority and the face and hand models are set up and warmed up on a grey picture in
//            the background, WITHOUT the camera; the camera starts only on the click
//   mode=C   as B, but the hand model is not loaded before the click (with lazyhand=1 in the
//            address, app.js loads it after the first glasses)
//   run=NAME saves this page's record to results/proto/preload/NAME/shop-log.json once the
//            try-on has drawn glasses for afterS seconds (default 8)
// app.js reads the same address (test=1, delegate=, lazyhand=1 ...).
// r20 (2026-12-11), modes added (each one change against B):
//   mode=W   as B; the runner adds trackworker=1, so app.js sets up, warms up and runs the trackers
//            in a worker thread (tracker-worker.js)
//   mode=I   as B, but the background load starts on the first sign of interest: the pointer enters
//            a zone around "Try on" (the button's box widened by 120 px left, right and top; not
//            down, where the wishlist button is), or a touch, focus or pointer on the button
//   mode=J   I and W together (the runner adds trackworker=1)
//   rdir=warmup  saves under results/proto/warmup instead of results/proto/preload
// r23 (2026-12-13): a COPY of r20's shop.js (scripts/proto/r23/page/). Changed: the background load
// leaves out the hand model with nohand=1 and adds the frame file with frame=1; the saved record
// also holds the worker's own Resource Timing. The r23 server saves every record under results/proto/r23.
const Q = new URLSearchParams(location.search);
const MODE = (Q.get('mode') || 'A').toUpperCase();
const RUN = Q.get('run');
const SAVE_DIR = Q.get('rdir') === 'warmup' ? 'warmup' : 'preload';
const AFTER_S = Number(Q.get('afterS') || 8);
const R = window.shopRec;
const shop = window.shop = { mode: MODE, status: 'loading', click: null, preload: null, mem: [], raf: [], probes: [], notes: [] };
const $ = (id) => document.getElementById(id);
const now = () => performance.now();
const memNow = (label) => {
  const m = performance.memory;
  shop.mem.push({ label, at: +now().toFixed(1), used: m ? m.usedJSHeapSize : null, total: m ? m.totalJSHeapSize : null });
};
function statusLine(t) { $('shopStatus').textContent = t; }

// the try-on's files, in the order they are needed (face part first)
const FACE_FILES = ['/gl/vendor/three.module.min.js', '/mp/vision_bundle.mjs', '/mp/wasm/vision_wasm_internal.js',
  '/mp/wasm/vision_wasm_internal.wasm', '/models/face_landmarker.task'];
const HAND_FILES = ['/models/hand_landmarker.task'];

// low priority: wait for an idle moment of the page, unless the shopper has clicked "Try on"
let urgent = false;
const idle = (timeout = 500) => (urgent ? Promise.resolve() : new Promise((r) => requestIdleCallback(() => r(), { timeout })));
window.__tryonYield = async (step) => { const t = now(); await idle(); (shop.preload || shop).yields = ((shop.preload || shop).yields || []).concat([[step, +t.toFixed(1), +(now() - t).toFixed(1), urgent]]); };

// a moving offer strip, driven by script on every frame: its frame times show when the page stalls
let tickX = 0;
function tick(t) {
  shop.raf.push(+t.toFixed(1));
  tickX = (tickX + 2) % 900;
  $('tickerText').style.transform = `translateX(${-tickX}px)`;
  if (shop.status !== 'saved') requestAnimationFrame(tick);
}
if (Q.get('ticker') !== '0') requestAnimationFrame(tick);   // design check of 17:47: ticker=0, no moving strip

// a small button the test clicks many times while the page loads: time from click to the next frame
let wishes = 0;
$('wishBtn').addEventListener('click', (ev) => {
  const start = now();
  wishes += 1; $('wishCount').textContent = String(wishes);
  requestAnimationFrame((t) => shop.probes.push({ ts: +ev.timeStamp.toFixed(1), handler: +(start - ev.timeStamp).toFixed(1), frame: +(t - ev.timeStamp).toFixed(1), frameNow: +(now() - ev.timeStamp).toFixed(1) }));
});

async function backgroundPreload() {
  const P = shop.preload = { startAt: +now().toFixed(1), files: [], yields: [] };
  memNow('preload-start');
  let files = MODE === 'C' || Q.get('nohand') === '1' ? FACE_FILES : FACE_FILES.concat(HAND_FILES);   // r23: nohand=1
  if (Q.get('frame') === '1') files = files.concat(['/gl/vendor/GLTFLoader.js', '/gl/utils/BufferGeometryUtils.js', '/frames/frame.glb']);   // r23: frame=1
  // r23 pagefetch=1: after a click during the background load the page still downloads the remaining
  // files itself (at normal priority, without idle waits) instead of leaving them to the worker; the
  // click waits for that. Reason (r23 test 2 smoke, 02:34): Chrome's DevTools network throttling did
  // not slow the worker's own downloads, so every try-on file must come through the page to be measured
  const PAGEFETCH = Q.get('pagefetch') === '1';
  let filesDone = null; shop.filesDoneP = new Promise((r) => { filesDone = r; });
  for (const f of files) {
    if (urgent && !PAGEFETCH) { P.files.push({ f, skipped: 'clicked' }); continue; }
    const t = now();
    try {
      const r = await fetch(f, { priority: urgent ? 'auto' : 'low' });
      const b = await r.arrayBuffer();
      P.files.push({ f, bytes: b.byteLength, ms: +(now() - t).toFixed(1) });
    } catch (e) { P.files.push({ f, error: String(e) }); }
    await idle();
  }
  P.filesAt = +now().toFixed(1);
  filesDone();
  await idle();
  await import('./app.js');
  P.importAt = +now().toFixed(1);
  await window.tryonApi.prepare();
  P.doneAt = +now().toFixed(1);
  P.clickedBeforeDone = urgent;
  memNow('preload-done');
  statusLine(`(test) try-on ready in the background, mode ${MODE}`);
}

function resourceBytes(until) {
  const all = [performance.getEntriesByType('navigation')[0], ...performance.getEntriesByType('resource')];
  let bytes = 0, tryonBytes = 0, n = 0, firstTryonStart = null;
  for (const e of all) {
    if (e.responseEnd > until) continue;
    n += 1; bytes += e.transferSize || 0;
    const name = e.name.replace(location.origin, '');
    if (/^\/(mp|models|gl)\//.test(name)) { tryonBytes += e.transferSize || 0; if (firstTryonStart == null || e.startTime < firstTryonStart) firstTryonStart = e.startTime; }
  }
  return { bytes, tryonBytes, n, firstTryonStart: firstTryonStart != null ? +firstTryonStart.toFixed(1) : null };
}

$('tryBtn').addEventListener('click', async (ev) => {
  if (shop.click) return;
  urgent = Q.get('ayield') !== '1';   // design check of 17:47: ayield=1 keeps the idle waits between the set-up steps after the click
  const C = shop.click = { at: +ev.timeStamp.toFixed(1), handlerAt: +now().toFixed(1), gumBefore: R.gum.length, enumerateBefore: R.enumerate.length,
    glBefore: R.gl.length, preloadState: shop.preload ? (shop.preload.doneAt ? 'done' : 'running') : 'none', before: resourceBytes(ev.timeStamp) };
  memNow('click');
  // design checks of 17:43 (mode A's warm-ups took 5.4 s, B's 1.8 s): overlay=late opens the
  // try-on layer only after the models are ready; afetch=1 (mode A) first fetches the files as B does
  if (Q.get('overlay') !== 'late') $('tryon').classList.add('open');
  try {
    if (Q.get('afetch') === '1' && !shop.preload) {
      // r23: the same file list as the background load (no hand model with nohand=1; the frame files with frame=1)
      let af = FACE_FILES.concat(Q.get('lazyhand') === '1' || Q.get('nohand') === '1' ? [] : HAND_FILES);
      if (Q.get('frame') === '1') af = af.concat(['/gl/vendor/GLTFLoader.js', '/gl/utils/BufferGeometryUtils.js', '/frames/frame.glb']);
      for (const f of af) await fetch(f).then((r) => r.arrayBuffer());
      C.afetchAt = +now().toFixed(1);
    }
    if (Q.get('pagefetch') === '1' && shop.preload && shop.filesDoneP && !shop.preload.filesAt) {   // r23: wait for the page's own downloads
      await shop.filesDoneP; C.pagefetchAt = +now().toFixed(1);
    }
    if (!window.tryonApi) { C.importStartAt = +now().toFixed(1); await import('./app.js'); C.importAt = +now().toFixed(1); }
    await window.tryonApi.prepare();
    C.preparedAt = +now().toFixed(1);
    $('tryon').classList.add('open');
    await window.tryonApi.start();
    C.startedAt = +now().toFixed(1);
    const t0 = now();
    while (window.proto.firstGlassesAt == null && window.proto.status !== 'failed' && now() - t0 < 30000) await new Promise((r) => setTimeout(r, 50));
    C.firstGlassesSeenAt = +now().toFixed(1);
    await new Promise((r) => setTimeout(r, AFTER_S * 1000));
  } catch (e) {
    shop.notes.push(`try-on failed: ${e && e.stack || e}`);
  }
  memNow('end');
  await save();
});

async function save() {
  shop.status = 'saving';
  const p = window.proto || {};
  const nav = performance.getEntriesByType('navigation')[0];
  const res = performance.getEntriesByType('resource').map((e) => ({ name: e.name.replace(location.origin, ''), type: e.initiatorType, transferSize: e.transferSize,
    encodedBodySize: e.encodedBodySize, decodedBodySize: e.decodedBodySize, startTime: +e.startTime.toFixed(1), responseStart: +e.responseStart.toFixed(1), responseEnd: +e.responseEnd.toFixed(1) }));
  let workerResources = null;   // r23
  try { if (window.tryonApi && window.tryonApi.workerResources) workerResources = await window.tryonApi.workerResources(); } catch (e) { shop.notes.push(`worker resources: ${e}`); }
  const body = JSON.stringify({ mode: MODE, url: location.href, userAgent: navigator.userAgent, hardwareConcurrency: navigator.hardwareConcurrency,
    nav: { domContentLoaded: +nav.domContentLoadedEventEnd.toFixed(1), loadEventEnd: +nav.loadEventEnd.toFixed(1), transferSize: nav.transferSize },
    shop: { ...shop, raf: undefined }, raf: shop.raf, rec: R,
    proto: { status: p.status, error: p.error, options: p.options, prep: p.prep, cam: p.cam, startup: p.startup, firstFrameAt: p.firstFrameAt,
      firstFaceAt: p.firstFaceAt, firstGlassesAt: p.firstGlassesAt, handReadyAt: p.handReadyAt, handInitMs: p.handInitMs, handError: p.handError || null,
      loopErrors: p.loopErrors || 0, lastError: p.lastError || null, frames: p.frames },
    frames: (p.log || []).map((r) => ({ i: r.i, t: r.t, code: r.code, face_ms: r.face_ms, hand_ms: r.hand_ms, total_ms: r.total_ms, done_at: r.done_at, face: r.face, hrun: r.hrun, state: r.state })),
    resources: res, workerResources, navTiming: { responseEnd: +nav.responseEnd.toFixed(1), domInteractive: +nav.domInteractive.toFixed(1), encodedBodySize: nav.encodedBodySize, decodedBodySize: nav.decodedBodySize } });
  try {
    const a = await fetch(`/save?dir=${SAVE_DIR}&path=${encodeURIComponent(`${RUN}/shop-log.json`)}`, { method: 'POST', body });
    shop.status = a.ok ? 'saved' : 'save-failed';
  } catch (e) { shop.status = 'save-failed'; shop.notes.push(String(e)); }
}

// r20, way 2: start the background load only on a sign of interest in "Try on"
function armInterest() {
  const btn = $('tryBtn');
  const offs = [];
  const fire = (why, ev) => {
    if (shop.interest) return;
    shop.interest = { at: +now().toFixed(1), why, evTs: ev && ev.timeStamp != null ? +ev.timeStamp.toFixed(1) : null, x: ev && ev.clientX, y: ev && ev.clientY };
    for (const off of offs) off();
    backgroundPreload().catch((e) => { shop.notes.push(`preload failed: ${e && e.stack || e}`); if (shop.preload) shop.preload.error = String(e); });
  };
  const on = (target, type, fn, opts) => { target.addEventListener(type, fn, opts); offs.push(() => target.removeEventListener(type, fn, opts)); };
  on(document, 'pointermove', (e) => {
    const r = btn.getBoundingClientRect();
    if (e.clientX >= r.left - 120 && e.clientX <= r.right + 120 && e.clientY >= r.top - 120 && e.clientY <= r.bottom) fire('pointer-zone', e);
  }, { passive: true });
  on(btn, 'pointerover', (e) => fire('pointer-on-button', e));
  on(btn, 'focus', (e) => fire('focus', e));
  on(btn, 'touchstart', (e) => fire('touch', e), { passive: true });
  shop.interestArmedAt = +now().toFixed(1);
}

window.addEventListener('load', () => {
  shop.loadAt = +now().toFixed(1);
  memNow('load');
  shop.status = 'shop-loaded';
  // design check of 17:49: autoclick=MS presses "Try on" from the page itself (button.click(), no
  // mouse input) MS after the load event
  if (Q.get('autoclick')) setTimeout(() => $('tryBtn').click(), Number(Q.get('autoclick')));
  if (MODE === 'I' || MODE === 'J') { armInterest(); return; }   // r20: wait for a sign of interest
  if (MODE === 'B' || MODE === 'C' || MODE === 'W') {
    const pdelay = Number(Q.get('pdelay') || 0);   // design check of 17:45: start the background load later
    if (pdelay) { setTimeout(() => backgroundPreload().catch((e) => { shop.notes.push(`preload failed: ${e && e.stack || e}`); }), pdelay); return; }
    requestIdleCallback(() => { backgroundPreload().catch((e) => { shop.notes.push(`preload failed: ${e && e.stack || e}`); if (shop.preload) shop.preload.error = String(e); }); }, { timeout: 1000 });
  }
});
