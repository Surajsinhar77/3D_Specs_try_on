// r19 (2026-12-11): one run of the shop page test (shop.html): the owner's idea of loading the
// try-on in the background while the shop page is open.
//
// Usage (from the project folder; the prototype server must run: node scripts\proto\serve.js):
//   node scripts\proto\run-preload-test.js run=NAME mode=A|B|C clickAtMs=30000 [video=head-still-front]
//        [probe=1] [afterS=8] [mem=1]
// What it does: measures the machine's processor load for 3 s; starts a visible Chrome (port 9339,
// profile work/chrome-rig/proto-pre-NAME/, deleted after the run) whose camera is the rig video;
// opens the shop page; when probe=1 clicks the "Add to wishlist" button every 250 ms (each click
// waits for Chrome's answer) from 0.3 s after the page's load event until 5 s before the "Try on"
// click; when mem=1 reads the test Chrome's memory (all its processes) 4 s before the "Try on" click;
// clicks "Try on" clickAtMs after the load event (a real mouse click through the DevTools protocol);
// waits for the page to save results/proto/preload/NAME/shop-log.json; reads the window state every
// second (minimized = INVALID; the page's own visibility record is checked afterwards); writes
// run.json beside the page's record. Log: logs/proto-pre-run-NAME.log
'use strict';
const fs = require('fs');
const os = require('os');
const path = require('path');
const { execFile } = require('child_process');
const cdp = require('../rig/cdp.js');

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
// r20 (2026-12-11): modes W (B + trackers in a worker), I (B started on a sign of interest), J (I + W);
// rdir=warmup saves under results/proto/warmup; approach=1: the test shopper's pointer rests on the
// first product photo, then 900 ms before the "Try on" click moves to the button in a straight line
// in 600 ms (a move every 16 ms), rests on it 300 ms, and clicks (the same for every mode)
const RDIR = args.rdir === 'warmup' ? 'warmup' : 'preload';
const APPROACH = args.approach === '1';
if (!RUN || !/^[ABCWIJ]$/.test(MODE) || !CLICK_AT) { console.log('usage: node run-preload-test.js run=NAME mode=A|B|C|W|I|J clickAtMs=N [video=V] [probe=1] [afterS=8] [mem=1] [rdir=warmup] [approach=1] [extra=K=V;K=V]'); process.exit(2); }
const PROJECT = cdp.PROJECT;
const OUT = path.join(PROJECT, 'results', 'proto', RDIR, RUN);
const LOG = path.join(PROJECT, 'logs', `proto-pre-run-${RUN}.log`);
fs.mkdirSync(OUT, { recursive: true });
function say(line) { const text = `${new Date().toTimeString().slice(0, 8)} ${line}`; console.log(text); fs.appendFileSync(LOG, text + '\n'); }

function chromeMem(pid) {
  return new Promise((resolve) => {
    const t = Date.now();
    execFile('powershell', ['-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', path.join(__dirname, 'chrome-mem.ps1'), '-RootPid', String(pid)],
      { timeout: 20000 }, (error, stdout) => {
        if (error) { resolve({ error: String(error.message || error), ms: Date.now() - t }); return; }
        try { resolve({ ...JSON.parse(stdout.trim()), ms: Date.now() - t }); } catch (e) { resolve({ error: `parse: ${stdout.slice(0, 200)}`, ms: Date.now() - t }); }
      });
  });
}

// A click that does NOT wait for the page between press and release (smoke run smk1-B, 17:35:
// waiting for each answer let a busy page delay the press itself, so the page saw a fresh click
// after its long task and the delay was hidden). The pointer is moved over the button beforehand.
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
  say(`run ${RUN}: mode ${MODE}, click ${CLICK_AT} ms after load, video ${VIDEO}, probe ${PROBE}, mem ${MEM}, after ${AFTER_S} s`);
  const c0 = cpuSample();
  await cdp.sleep(3000);
  const machineBusyBeforePct = busyPct(c0, cpuSample());
  say(`machine busy before the run (3 s, all cores): ${machineBusyBeforePct}%`);
  const chrome = await cdp.launch({ name: `proto-pre-${RUN}`, port: 9339, fakeVideo: y4m, width: 1280, height: 860, extraArgs: ['--force-device-scale-factor=1'] });
  const record = { run: RUN, mode: MODE, clickAtMs: CLICK_AT, video: VIDEO, probe: PROBE, afterS: AFTER_S, started: new Date().toISOString(),
    chromeArgs: chrome.args, windowStates: [], validity: 'VALID', notes: [], machineBusyBeforePct, machineBusy: [], probesSent: [], mem: null };
  let cpuPrev = cpuSample();
  let stopWatch = false;
  try {
    const page = await cdp.openPage(chrome.port);
    const { windowId } = await page.send('Browser.getWindowForTarget').catch(() => ({ windowId: null }));
    // every second: the window state and the machine's processor load (browser side: not held up by a busy page)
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
    // a fresh Chrome is busy with its own start for some seconds (smk5-A2, 17:41: both warm-ups took
    // 5.5 s instead of 1.8 s, machine 58 to 87% busy); a shopper's browser is usually already
    // running, so the shop page is opened only after settleS seconds (default 10)
    record.settleS = SETTLE_S;
    await cdp.sleep(SETTLE_S * 1000);
    // extra=KEY=VALUE[;KEY=VALUE]: more page options (design checks only)
    const extra = (MODE === 'C' ? '&lazyhand=1' : '') + (MODE === 'W' || MODE === 'J' ? '&trackworker=1' : '') + (RDIR === 'warmup' ? '&rdir=warmup' : '')
      + (args.extra ? '&' + args.extra.split(';').join('&') : '');
    const url = `http://127.0.0.1:8792/app/shop.html?mode=${MODE}&test=1&run=${encodeURIComponent(RUN)}&afterS=${AFTER_S}&delegate=GPU${extra}`;
    record.url = url;
    record.extra = args.extra || null;   // r20: the analysis groups runs by mode + extra
    const navAt = Date.now();
    await cdp.navigate(page, url);
    const loadAt = Date.now();
    record.loadEventMsAfterNavigate = loadAt - navAt;
    say(`opened ${url}; load event after ${loadAt - navAt} ms`);
    const boxes = await page.eval(`(() => { const r = (id) => { const b = document.getElementById(id).getBoundingClientRect(); return [Math.round(b.left + b.width / 2), Math.round(b.top + b.height / 2)]; }; const p = document.querySelector('#gallery img').getBoundingClientRect(); return { tryBtn: r('tryBtn'), wishBtn: r('wishBtn'), photo1: [Math.round(p.left + p.width / 2), Math.round(p.top + p.height / 2)], timeOrigin: performance.timeOrigin }; })()`);
    record.boxes = boxes;
    record.pageTimeOrigin = boxes.timeOrigin;   // page time (ms) = Date.now() - timeOrigin, same machine clock
    const moveTo = (xy) => page.send('Input.dispatchMouseEvent', { type: 'mouseMoved', x: xy[0], y: xy[1] });
    if (APPROACH && !PROBE) await moveTo(boxes.photo1);
    if (PROBE) {
      await moveTo(boxes.wishBtn);
      await cdp.sleep(Math.max(0, loadAt + 300 - Date.now()));
      const pending = [];
      let next = Date.now();
      while (next < loadAt + CLICK_AT - 5000) {
        await cdp.sleep(Math.max(0, next - Date.now()));
        const c = clickAt(page, boxes.wishBtn[0], boxes.wishBtn[1]);
        const item = { ms: c.sentAt - loadAt, pageMs: +(c.sentAt - boxes.timeOrigin).toFixed(1), ackMs: null };
        record.probesSent.push(item);
        pending.push(c.done.then((v) => { item.ackMs = v; }));
        next += 250;
      }
      await Promise.all(pending);
      say(`probe clicks sent: ${record.probesSent.length}`);
    }
    if (APPROACH) await moveTo(boxes.photo1); else await moveTo(boxes.tryBtn);
    if (MEM) {
      await cdp.sleep(Math.max(0, loadAt + CLICK_AT - 4000 - Date.now()));
      record.mem = await chromeMem(chrome.proc.pid);
      say(`test Chrome memory 4 s before the click: ${record.mem.count} processes, working set ${record.mem.workingSetMB} MB, private ${record.mem.privateMB} MB (read in ${record.mem.ms} ms)`);
    }
    if (APPROACH) {
      // r20: the test shopper moves to the button (not awaited per step: a busy page must not slow the hand)
      const startAt = loadAt + CLICK_AT - 900;
      await cdp.sleep(Math.max(0, startAt - Date.now()));
      const a = boxes.photo1, b = boxes.tryBtn, steps = Math.round(600 / 16);
      record.approach = { startMs: Date.now() - loadAt, startPageMs: +(Date.now() - boxes.timeOrigin).toFixed(1), from: a, to: b, steps, moves: [] };
      for (let k = 1; k <= steps; k++) {
        await cdp.sleep(Math.max(0, startAt + k * 16 - Date.now()));
        const x = Math.round(a[0] + (b[0] - a[0]) * k / steps), y = Math.round(a[1] + (b[1] - a[1]) * k / steps);
        record.approach.moves.push([+(Date.now() - boxes.timeOrigin).toFixed(1), x, y]);
        page.send('Input.dispatchMouseEvent', { type: 'mouseMoved', x, y }).catch(() => {});
      }
      record.approach.endPageMs = +(Date.now() - boxes.timeOrigin).toFixed(1);
    }
    await cdp.sleep(Math.max(0, loadAt + CLICK_AT - Date.now()));
    const c = clickAt(page, boxes.tryBtn[0], boxes.tryBtn[1]);
    const ackMs = await c.done;
    record.tryClick = { ms: c.sentAt - loadAt, pageMs: +(c.sentAt - boxes.timeOrigin).toFixed(1), ackMs };
    say(`"Try on" clicked ${c.sentAt - loadAt} ms after the load event (Chrome answered in ${ackMs} ms)`);
    let st = null;
    const tWait = Date.now();
    for (;;) {
      st = await page.eval('({ s: window.shop && window.shop.status, g: window.proto && window.proto.firstGlassesAt, p: window.proto && window.proto.status, e: window.proto && window.proto.error })').catch((e) => ({ s: 'eval-error', e: String(e) }));
      if (st.s === 'saved' || st.s === 'save-failed') break;
      if (Date.now() - tWait > 60000) { st.s = 'timeout'; break; }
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
    const pcts = record.machineBusy.slice(1).map((m) => m.pct).filter((v) => v != null).sort((a, b) => a - b);
    record.machineBusyMedianPct = pcts.length ? pcts[Math.floor(pcts.length / 2)] : null;
    record.machineBusyMaxPct = pcts.length ? pcts[pcts.length - 1] : null;
    say(`machine busy during the run (all cores): median ${record.machineBusyMedianPct}%, max ${record.machineBusyMaxPct}%; ${record.validity}`);
    fs.writeFileSync(path.join(OUT, 'run.json'), JSON.stringify(record, null, 2));
    say(`wrote ${path.relative(PROJECT, path.join(OUT, 'run.json'))}`);
    // rule 18: the run's Chrome profile is not needed after the run
    for (let i = 0; i < 10; i++) {
      try { fs.rmSync(path.join(PROJECT, 'work', 'chrome-rig', `proto-pre-${RUN}`), { recursive: true, force: true }); break; } catch (e) { await cdp.sleep(500); }
    }
  }
}
// exit at once when done: an unanswered DevTools request keeps its timer (smk3-A2: the program
// stayed 57 s after writing run.json)
main().then(() => process.exit(0)).catch((error) => { say(`FAILED: ${error.stack || error.message}`); process.exit(1); });
