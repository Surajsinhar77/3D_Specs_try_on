// r23 (2026-12-13): one run of the shop page test. A COPY of scripts/proto/run-preload-test.js (r19,
// r20) with these changes only:
//   page=app|r23     which page: /app/ = the ORIGINAL r20 page (reference), /r23/ = r23's copy (default)
//   server port 8793 (scripts/proto/r23/serve-r23.js); every record saved under results/proto/r23/RUN/
//   net=none|slow4g|fast4g   Chrome's network throttling through the DevTools protocol
//                    (Network.emulateNetworkConditions on the page, set before the page is opened), with
//                    the numbers of Chrome DevTools' own presets (source: front_end/core/sdk/NetworkManager.ts,
//                    saved in work/pages/raw.githubusercontent.com/devtools-networkmanager-ts.txt)
//   clickFrom=load|nav   the "Try on" click clickAtMs after the page's load event (r20's way; test 1) or
//                    after the page was opened (its navigation start = performance.timeOrigin; test 2)
//   the server's own count of bytes sent is read at the end (GET /__sent) and kept in run.json
//
// Usage (from the project folder; the r23 server must run):
//   node scripts\proto\r23\run-r23-test.js run=NAME mode=A|B|W clickAtMs=30000 [page=r23] [net=none]
//        [clickFrom=load] [video=head-still-front] [probe=1] [afterS=8] [mem=1] [approach=1] [extra=K=V;K=V]
// Log: logs/r23-run-NAME.log
'use strict';
const fs = require('fs');
const os = require('os');
const path = require('path');
const { execFile } = require('child_process');
const cdp = require('../../rig/cdp.js');

function cpuSample() {
  let idle = 0, total = 0;
  for (const c of os.cpus()) { const t = c.times; idle += t.idle; total += t.user + t.nice + t.sys + t.idle + t.irq; }
  return { idle, total };
}
function busyPct(a, b) { const dt = b.total - a.total; return dt > 0 ? +(100 * (1 - (b.idle - a.idle) / dt)).toFixed(1) : null; }

const args = Object.fromEntries(process.argv.slice(2).map((a) => { const i = a.indexOf('='); return [a.slice(0, i), a.slice(i + 1)]; }));
const RUN = args.run, MODE = (args.mode || '').toUpperCase(), CLICK_AT = Number(args.clickAtMs || 0);
const VIDEO = args.video || 'head-still-front', PROBE = args.probe === '1', AFTER_S = Number(args.afterS || 8), MEM = args.mem === '1';
const SETTLE_S = Number(args.settleS ?? 10);
const APPROACH = args.approach === '1';
const PAGE = args.page === 'app' ? 'app' : 'r23';
const NET = args.net || 'none';
const CLICK_FROM = args.clickFrom === 'nav' ? 'nav' : 'load';
const PORT = 8793;
// Chrome DevTools' presets (SOURCE: NetworkManager.ts, opened 2026-12-13 01:53):
//   Slow 4G: download 1.6*1000*1000/8*.9, upload 750*1000/8*.9, latency 150*3.75
//   Fast 4G: download 9*1000*1000/8*.9,  upload 1.5*1000*1000/8*.9, latency 60*2.75
const PRESETS = {
  slow4g: { name: 'Slow 4G', latency: 150 * 3.75, downloadThroughput: 1.6 * 1000 * 1000 / 8 * 0.9, uploadThroughput: 750 * 1000 / 8 * 0.9 },
  fast4g: { name: 'Fast 4G', latency: 60 * 2.75, downloadThroughput: 9 * 1000 * 1000 / 8 * 0.9, uploadThroughput: 1.5 * 1000 * 1000 / 8 * 0.9 },
};
if (!RUN || !/^[ABCWIJ]$/.test(MODE) || !CLICK_AT || (NET !== 'none' && !PRESETS[NET])) {
  console.log('usage: node run-r23-test.js run=NAME mode=A|B|W|I|J clickAtMs=N [page=app|r23] [net=none|slow4g|fast4g] [clickFrom=load|nav] [probe=1] [mem=1] [approach=1] [afterS=8] [extra=K=V;K=V]');
  process.exit(2);
}
const PROJECT = cdp.PROJECT;
const OUT = path.join(PROJECT, 'results', 'proto', 'r23', RUN);
const LOG = path.join(PROJECT, 'logs', `r23-run-${RUN}.log`);
fs.mkdirSync(OUT, { recursive: true });
function say(line) { const text = `${new Date().toTimeString().slice(0, 8)} ${line}`; console.log(text); fs.appendFileSync(LOG, text + '\n'); }

function chromeMem(pid) {
  return new Promise((resolve) => {
    const t = Date.now();
    execFile('powershell', ['-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', path.join(PROJECT, 'scripts', 'proto', 'chrome-mem.ps1'), '-RootPid', String(pid)],
      { timeout: 20000 }, (error, stdout) => {
        if (error) { resolve({ error: String(error.message || error), ms: Date.now() - t }); return; }
        try { resolve({ ...JSON.parse(stdout.trim()), ms: Date.now() - t }); } catch (e) { resolve({ error: `parse: ${stdout.slice(0, 200)}`, ms: Date.now() - t }); }
      });
  });
}

// a click that does NOT wait for the page between press and release (r19, smk1-B)
function clickAt(page, x, y) {
  const t0 = Date.now();
  const a = page.send('Input.dispatchMouseEvent', { type: 'mousePressed', x, y, button: 'left', clickCount: 1 });
  const b = page.send('Input.dispatchMouseEvent', { type: 'mouseReleased', x, y, button: 'left', clickCount: 1 });
  const done = Promise.all([a, b]).then(() => Date.now() - t0, (e) => `error ${e.message}`);
  return { sentAt: t0, done };
}

async function main() {
  const y4m = path.join(PROJECT, 'results', 'rig', 'videos', VIDEO, `${VIDEO}.y4m`);
  if (!fs.existsSync(y4m)) throw new Error(`no video ${y4m}`);
  say(`run ${RUN}: page /${PAGE}/, mode ${MODE}, click ${CLICK_AT} ms after ${CLICK_FROM === 'nav' ? 'the page was opened' : 'the load event'}, net ${NET}, extra ${args.extra || '-'}, probe ${PROBE}, mem ${MEM}, after ${AFTER_S} s`);
  // the server's count starts fresh for this run
  await fetch(`http://127.0.0.1:${PORT}/__sent?reset=1`).then((r) => r.text()).catch((e) => say(`server count reset failed: ${e.message}`));
  const c0 = cpuSample();
  await cdp.sleep(3000);
  const machineBusyBeforePct = busyPct(c0, cpuSample());
  say(`machine busy before the run (3 s, all cores): ${machineBusyBeforePct}%`);
  const chrome = await cdp.launch({ name: `r23-${RUN}`, port: 9339, fakeVideo: y4m, width: 1280, height: 860, extraArgs: ['--force-device-scale-factor=1'] });
  const record = { run: RUN, page: PAGE, mode: MODE, clickAtMs: CLICK_AT, clickFrom: CLICK_FROM, net: NET, netConditions: PRESETS[NET] || null, video: VIDEO, probe: PROBE, afterS: AFTER_S,
    started: new Date().toISOString(), chromeArgs: chrome.args, windowStates: [], validity: 'VALID', notes: [], machineBusyBeforePct, machineBusy: [], probesSent: [], mem: null };
  let cpuPrev = cpuSample();
  let stopWatch = false;
  try {
    const page = await cdp.openPage(chrome.port);
    const { windowId } = await page.send('Browser.getWindowForTarget').catch(() => ({ windowId: null }));
    const watch = (async () => {
      const t0 = Date.now();
      while (!stopWatch) {
        let win = null;
        if (windowId !== null) { try { win = (await page.send('Browser.getWindowBounds', { windowId }, 5000)).bounds.windowState; } catch (e) { win = 'unknown'; } }
        const cpuNow = cpuSample(); record.machineBusy.push({ ms: Date.now() - t0, pct: busyPct(cpuPrev, cpuNow) }); cpuPrev = cpuNow;
        record.windowStates.push({ ms: Date.now() - t0, win });
        if (win === 'minimized') { record.validity = 'INVALID'; record.notes.push(`window minimized at ${Date.now() - t0} ms`); }
        await cdp.sleep(1000);
      }
    })();
    record.settleS = SETTLE_S;
    await cdp.sleep(SETTLE_S * 1000);
    if (PRESETS[NET]) {
      const p = PRESETS[NET];
      await page.send('Network.enable', { maxTotalBufferSize: 1000000, maxResourceBufferSize: 100000 });
      await page.send('Network.emulateNetworkConditions', { offline: false, latency: p.latency, downloadThroughput: p.downloadThroughput, uploadThroughput: p.uploadThroughput });
      record.netSetAt = new Date().toISOString();
      say(`network throttling set: ${p.name}, latency ${p.latency} ms, down ${p.downloadThroughput} B/s, up ${p.uploadThroughput} B/s`);
    }
    const extra = (MODE === 'C' ? '&lazyhand=1' : '') + (MODE === 'W' || MODE === 'J' ? '&trackworker=1' : '') + '&rdir=warmup'
      + (args.extra ? '&' + args.extra.split(';').join('&') : '');
    const url = `http://127.0.0.1:${PORT}/${PAGE}/shop.html?mode=${MODE}&test=1&run=${encodeURIComponent(RUN)}&afterS=${AFTER_S}&delegate=GPU${extra}`;
    record.url = url;
    record.extra = args.extra || null;
    const loaded = new Promise((resolve) => page.on('Page.loadEventFired', () => resolve(Date.now())));
    const navAt = Date.now();
    await page.send('Page.navigate', { url });
    let loadAt = null, timeOrigin = null;
    if (CLICK_FROM === 'load') {
      loadAt = await Promise.race([loaded, cdp.sleep(60000).then(() => null)]);
      if (loadAt == null) throw new Error('no load event in 60 s');
      record.loadEventMsAfterNavigate = loadAt - navAt;
      say(`opened ${url}; load event after ${loadAt - navAt} ms`);
    } else {
      loaded.then((t) => { record.loadEventMsAfterNavigate = t - navAt; say(`load event ${t - navAt} ms after the navigate command`); });
      say(`opened ${url} (click timed from the page's opening)`);
    }
    // wait until the shop page's script runs (its buttons and window.shop exist)
    let boxes = null;
    for (let k = 0; k < 600 && !boxes; k++) {
      boxes = await page.eval(`(() => { if (!window.shop || !document.getElementById('tryBtn')) return null; const r = (id) => { const b = document.getElementById(id).getBoundingClientRect(); return [Math.round(b.left + b.width / 2), Math.round(b.top + b.height / 2)]; }; const p = document.querySelector('#gallery img').getBoundingClientRect(); return { tryBtn: r('tryBtn'), wishBtn: r('wishBtn'), photo1: [Math.round(p.left + p.width / 2), Math.round(p.top + p.height / 2)], timeOrigin: performance.timeOrigin, pageNow: performance.now() }; })()`).catch(() => null);
      if (!boxes) await cdp.sleep(100);
    }
    if (!boxes) throw new Error('the shop page did not get ready in 60 s');
    record.boxes = boxes;
    record.pageTimeOrigin = boxes.timeOrigin;   // page time (ms) = Date.now() - timeOrigin, same machine clock
    timeOrigin = boxes.timeOrigin;
    record.shopReadyPageMs = +(Date.now() - timeOrigin).toFixed(1);
    // the moment the click is timed from (machine clock)
    const base = CLICK_FROM === 'load' ? loadAt : timeOrigin;
    const clickTime = base + CLICK_AT;
    const moveTo = (xy) => page.send('Input.dispatchMouseEvent', { type: 'mouseMoved', x: xy[0], y: xy[1] });
    if (APPROACH && !PROBE) await moveTo(boxes.photo1);
    if (PROBE) {
      await moveTo(boxes.wishBtn);
      await cdp.sleep(Math.max(0, base + 300 - Date.now()));
      const pending = [];
      let next = Date.now();
      while (next < clickTime - 5000) {
        await cdp.sleep(Math.max(0, next - Date.now()));
        const c = clickAt(page, boxes.wishBtn[0], boxes.wishBtn[1]);
        const item = { ms: c.sentAt - base, pageMs: +(c.sentAt - timeOrigin).toFixed(1), ackMs: null };
        record.probesSent.push(item);
        pending.push(c.done.then((v) => { item.ackMs = v; }));
        next += 250;
      }
      await Promise.all(pending);
      say(`probe clicks sent: ${record.probesSent.length}`);
    }
    if (APPROACH) await moveTo(boxes.photo1); else await moveTo(boxes.tryBtn);
    if (MEM) {
      await cdp.sleep(Math.max(0, clickTime - 4000 - Date.now()));
      record.mem = await chromeMem(chrome.proc.pid);
      say(`test Chrome memory 4 s before the click: ${record.mem.count} processes, working set ${record.mem.workingSetMB} MB, private ${record.mem.privateMB} MB (read in ${record.mem.ms} ms)`);
    }
    if (APPROACH) {
      const startAt = clickTime - 900;
      if (Date.now() > startAt) record.notes.push(`approach started ${Date.now() - startAt} ms late (page ready late)`);
      await cdp.sleep(Math.max(0, startAt - Date.now()));
      const a = boxes.photo1, b = boxes.tryBtn, steps = Math.round(600 / 16);
      const t0 = Math.max(startAt, Date.now());
      record.approach = { startMs: Date.now() - base, startPageMs: +(Date.now() - timeOrigin).toFixed(1), from: a, to: b, steps, moves: [] };
      for (let k = 1; k <= steps; k++) {
        await cdp.sleep(Math.max(0, t0 + k * 16 - Date.now()));
        const x = Math.round(a[0] + (b[0] - a[0]) * k / steps), y = Math.round(a[1] + (b[1] - a[1]) * k / steps);
        record.approach.moves.push([+(Date.now() - timeOrigin).toFixed(1), x, y]);
        page.send('Input.dispatchMouseEvent', { type: 'mouseMoved', x, y }).catch(() => {});
      }
      record.approach.endPageMs = +(Date.now() - timeOrigin).toFixed(1);
    }
    if (Date.now() > clickTime + 50) record.notes.push(`click sent ${Date.now() - clickTime} ms late`);
    await cdp.sleep(Math.max(0, clickTime - Date.now()));
    const c = clickAt(page, boxes.tryBtn[0], boxes.tryBtn[1]);
    const ackMs = await c.done;
    record.tryClick = { ms: c.sentAt - base, pageMs: +(c.sentAt - timeOrigin).toFixed(1), ackMs };
    say(`"Try on" clicked ${c.sentAt - base} ms after ${CLICK_FROM === 'nav' ? 'the page was opened' : 'the load event'} (page time ${record.tryClick.pageMs} ms; Chrome answered in ${ackMs} ms)`);
    let st = null, shot = args.shot === '1';
    const tWait = Date.now();
    for (;;) {
      st = await page.eval('({ s: window.shop && window.shop.status, g: window.proto && window.proto.firstGlassesAt, p: window.proto && window.proto.status, e: window.proto && window.proto.error })').catch((e) => ({ s: 'eval-error', e: String(e) }));
      if (shot && st.g != null) {   // shot=1 (driver checks only): one screenshot 1.5 s after the first glasses
        shot = false; await cdp.sleep(1500);
        await page.screenshot(path.join(OUT, 'shot.png')).then(() => say('screenshot saved'), (e) => say(`screenshot failed: ${e.message}`));
      }
      if (st.s === 'saved' || st.s === 'save-failed') break;
      if (Date.now() - tWait > 180000) { st.s = 'timeout'; break; }
      await cdp.sleep(500);
    }
    record.pageStatus = st.s; record.pageError = st.e || null;
    say(`page ${st.s}; try-on status ${st.p}${st.e ? `; error ${st.e}` : ''}`);
    record.mediaTracksAtEnd = await page.eval('(document.getElementById("cam").srcObject ? document.getElementById("cam").srcObject.getVideoTracks().map((t) => t.readyState) : [])').catch(() => null);
    stopWatch = true; await watch;
    page.close();
  } finally {
    stopWatch = true;
    await cdp.close(chrome);
    record.ended = new Date().toISOString();
    try { record.serverSent = await (await fetch(`http://127.0.0.1:${PORT}/__sent`)).json(); } catch (e) { record.notes.push(`server count not read: ${e.message}`); }
    const pcts = record.machineBusy.slice(1).map((m) => m.pct).filter((v) => v != null).sort((a, b) => a - b);
    record.machineBusyMedianPct = pcts.length ? pcts[Math.floor(pcts.length / 2)] : null;
    record.machineBusyMaxPct = pcts.length ? pcts[pcts.length - 1] : null;
    say(`machine busy during the run (all cores): median ${record.machineBusyMedianPct}%, max ${record.machineBusyMaxPct}%; ${record.validity}`);
    fs.writeFileSync(path.join(OUT, 'run.json'), JSON.stringify(record, null, 2));
    say(`wrote ${path.relative(PROJECT, path.join(OUT, 'run.json'))}`);
    for (let i = 0; i < 10; i++) {
      try { fs.rmSync(path.join(PROJECT, 'work', 'chrome-rig', `r23-${RUN}`), { recursive: true, force: true }); break; } catch (e) { await cdp.sleep(500); }
    }
  }
}
main().then(() => process.exit(0)).catch((error) => { say(`FAILED: ${error.stack || error.message}`); process.exit(1); });
