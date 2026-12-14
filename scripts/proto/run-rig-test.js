// One rig run of the hand-gesture glasses prototype (r17, 2026-12-11).
//
// Usage (from the project folder; the prototype server must run: node scripts\proto\serve.js):
//   node scripts\proto\run-rig-test.js run=NAME video=VIDEO [cpu=1] [delegate=GPU|CPU]
//        [recordS=36] [shotEveryMs=333] [smooth=1]
// What it does: starts a visible Chrome (port 9337, profile work/chrome-rig/proto-NAME/) whose
// camera is the rig video results/rig/videos/VIDEO/VIDEO.y4m; sets the CPU slowdown; opens the
// page in test mode with the reference video (a plain video of the same camera, bottom right);
// takes a screenshot every shotEveryMs (0 = none) into work/proto/NAME/shots/; reads the
// page's visibility and the window state every second (a run that was ever hidden or minimized
// is marked INVALID: a hidden page stops drawing); waits until the page has saved its own log
// (results/proto/gesture-tryon/NAME/page-log.json); writes run.json beside it; closes Chrome.
// Log: logs/proto-run-NAME.log
// r18 (version 3): also records the whole machine's processor load (Node's os.cpus(), all cores)
// for 3 s before Chrome starts and every second of the run (run.json: machineBusyBeforePct,
// machineBusy, machineBusyMedianPct, machineBusyMaxPct).
'use strict';
const fs = require('fs');
const os = require('os');
const path = require('path');
const cdp = require('../rig/cdp.js');

function cpuSample() {
  let idle = 0, total = 0;
  for (const c of os.cpus()) { const t = c.times; idle += t.idle; total += t.user + t.nice + t.sys + t.idle + t.irq; }
  return { idle, total };
}
function busyPct(a, b) { const dt = b.total - a.total; return dt > 0 ? +(100 * (1 - (b.idle - a.idle) / dt)).toFixed(1) : null; }

const args = Object.fromEntries(process.argv.slice(2).map((a) => { const i = a.indexOf('='); return [a.slice(0, i), a.slice(i + 1)]; }));
const RUN = args.run, VIDEO = args.video;
const CPU = Number(args.cpu || 1), DELEGATE = args.delegate || 'GPU', RECORD_S = Number(args.recordS || 36);
const SHOT_MS = Number(args.shotEveryMs ?? 333), SMOOTH = args.smooth !== '0';
if (!RUN || !VIDEO) { console.log('usage: node run-rig-test.js run=NAME video=VIDEO [cpu=1] [delegate=GPU|CPU] [recordS=36] [shotEveryMs=333]'); process.exit(2); }
const PROJECT = cdp.PROJECT;
const OUT = path.join(PROJECT, 'results', 'proto', 'gesture-tryon', RUN);
const SHOTS = path.join(PROJECT, 'work', 'proto', RUN, 'shots');
const LOG = path.join(PROJECT, 'logs', `proto-run-${RUN}.log`);
fs.mkdirSync(OUT, { recursive: true }); fs.mkdirSync(SHOTS, { recursive: true });
function say(line) { const text = `${new Date().toTimeString().slice(0, 8)} ${line}`; console.log(text); fs.appendFileSync(LOG, text + '\n'); }

async function main() {
  const y4m = path.join(PROJECT, 'results', 'rig', 'videos', VIDEO, `${VIDEO}.y4m`);
  if (!fs.existsSync(y4m)) throw new Error(`no video ${y4m}`);
  say(`run ${RUN}: video ${VIDEO}, cpu ${CPU}x, delegate ${DELEGATE}, record ${RECORD_S} s, screenshot every ${SHOT_MS} ms, smooth ${SMOOTH}`);
  const c0 = cpuSample();
  await cdp.sleep(3000);
  const machineBusyBeforePct = busyPct(c0, cpuSample());
  say(`machine busy before the run (3 s, all cores): ${machineBusyBeforePct}%`);
  const chrome = await cdp.launch({ name: `proto-${RUN}`, port: 9337, fakeVideo: y4m, width: 1280, height: 860, extraArgs: ['--force-device-scale-factor=1'] });
  const record = { run: RUN, video: VIDEO, cpu: CPU, delegate: DELEGATE, recordS: RECORD_S, shotEveryMs: SHOT_MS, smooth: SMOOTH,
    started: new Date().toISOString(), chromeArgs: chrome.args, shots: [], visibility: [], validity: 'VALID', notes: [],
    machineBusyBeforePct, machineBusy: [] };
  let cpuPrev = cpuSample();
  try {
    const page = await cdp.openPage(chrome.port);
    if (CPU > 1) { await page.send('Emulation.setCPUThrottlingRate', { rate: CPU }); say(`CPU slowdown ${CPU}x set`); }
    // extra=KEY=VALUE[;KEY=VALUE]: more page options (version 2: hold=0, early=0 switch a change off)
    const extra = args.extra ? '&' + args.extra.split(';').join('&') : '';
    const url = `http://127.0.0.1:8792/app/index.html?test=1&ref=1&run=${encodeURIComponent(RUN)}&recordS=${RECORD_S}&delegate=${DELEGATE}${SMOOTH ? '' : '&smooth=0'}${extra}`;
    record.url = url;
    await cdp.navigate(page, url);
    say(`opened ${url}`);
    // wait for the page to run
    let st = null;
    for (let i = 0; i < 120; i++) {
      st = await page.eval('({ status: window.proto && window.proto.status, frames: window.proto && window.proto.frames, error: window.proto && window.proto.error, startup: window.proto && window.proto.startup })');
      if (st.status === 'running' || st.status === 'failed') break;
      await cdp.sleep(500);
    }
    say(`page status ${st.status}; startup ${JSON.stringify(st.startup)}${st.error ? `; error ${st.error}` : ''}`);
    if (st.status !== 'running') throw new Error(`page did not start: ${JSON.stringify(st)}`);
    record.startup = st.startup;
    record.viewport = await page.eval('({ w: window.innerWidth, h: window.innerHeight, dpr: window.devicePixelRatio })');
    say(`viewport ${JSON.stringify(record.viewport)}`);
    const t0 = Date.now();
    let nextShot = 0, nextVis = 0, shotNo = 0, lastNote = 0;
    const { windowId } = await page.send('Browser.getWindowForTarget').catch(() => ({ windowId: null }));
    for (;;) {
      const el = Date.now() - t0;
      if (el >= nextVis) {
        nextVis += 1000;
        const vis = await page.eval('document.visibilityState');
        let win = null;
        if (windowId !== null) { try { win = (await page.send('Browser.getWindowBounds', { windowId })).bounds.windowState; } catch (e) { win = 'unknown'; } }
        record.visibility.push({ ms: el, vis, win });
        const cpuNow = cpuSample(); record.machineBusy.push({ ms: el, pct: busyPct(cpuPrev, cpuNow) }); cpuPrev = cpuNow;
        if (vis !== 'visible' || win === 'minimized') { record.validity = 'INVALID'; record.notes.push(`hidden at ${el} ms (${vis}, ${win})`); }
      }
      if (SHOT_MS > 0 && el >= nextShot) {
        nextShot += SHOT_MS;
        const before = Date.now();
        const file = path.join(SHOTS, `shot_${String(shotNo).padStart(4, '0')}.png`);
        await page.screenshot(file);
        record.shots.push({ n: shotNo, file: path.relative(PROJECT, file), ms: el, took_ms: Date.now() - before });
        shotNo += 1;
      }
      const s = await page.eval('window.proto.status');
      if (s === 'saved' || s === 'save-failed' || s === 'failed') { record.pageStatus = s; break; }
      if (el > (RECORD_S + 60) * 1000) { record.pageStatus = 'timeout'; break; }
      if (el - lastNote > 5000) { lastNote = el; say(`  ${Math.round(el / 1000)} s: page frames ${await page.eval('window.proto.frames')}, shots ${shotNo}, ${record.validity}`); }
      await cdp.sleep(40);
    }
    record.pageError = await page.eval('window.proto.error');
    say(`page status ${record.pageStatus}${record.pageError ? ` (${record.pageError})` : ''}; ${shotNo} screenshots; ${record.validity}`);
    page.close();
  } finally {
    await cdp.close(chrome);
    record.ended = new Date().toISOString();
    const pcts = record.machineBusy.slice(1).map((m) => m.pct).filter((v) => v != null).sort((a, b) => a - b);
    record.machineBusyMedianPct = pcts.length ? pcts[Math.floor(pcts.length / 2)] : null;
    record.machineBusyMaxPct = pcts.length ? pcts[pcts.length - 1] : null;
    say(`machine busy during the run (all cores): median ${record.machineBusyMedianPct}%, max ${record.machineBusyMaxPct}%`);
    fs.writeFileSync(path.join(OUT, 'run.json'), JSON.stringify(record, null, 2));
    say(`wrote ${path.relative(PROJECT, path.join(OUT, 'run.json'))}`);
  }
}
main().catch((error) => { say(`FAILED: ${error.stack || error.message}`); process.exit(1); });
