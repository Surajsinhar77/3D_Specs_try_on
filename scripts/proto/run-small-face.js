// r20 (2026-12-11), way 3: one run of check-small-face.html in a fresh, visible Chrome.
// Usage (prototype server running): node scripts\proto\run-small-face.js run=NAME which=landmarker|noblend|detector
//        [videos=head-v1-front,head-v1-side] [delegate=GPU] [settleS=10]
// Every sample frame of each video (results/rig/videos/VIDEO/samples/frame_NNNNN.png) is used.
// The window state is read every second (minimized = INVALID) and the page's visibility at the end
// (hidden = INVALID). Writes results/proto/warmup/checks/NAME-run.json beside the page's NAME.json.
// Log: logs/proto-small-face-NAME.log. The Chrome profile is deleted after the run.
'use strict';
const fs = require('fs');
const path = require('path');
const cdp = require('../rig/cdp.js');

const args = Object.fromEntries(process.argv.slice(2).map((a) => { const i = a.indexOf('='); return [a.slice(0, i), a.slice(i + 1)]; }));
const RUN = args.run, WHICH = args.which || 'landmarker', DELEGATE = args.delegate || 'GPU', SETTLE_S = Number(args.settleS ?? 10);
const VIDEOS = (args.videos || 'head-v1-front,head-v1-side').split(',');
if (!RUN || !/^(landmarker|noblend|detector)$/.test(WHICH)) { console.log('usage: node run-small-face.js run=NAME which=landmarker|noblend|detector [videos=A,B] [delegate=GPU]'); process.exit(2); }
const PROJECT = cdp.PROJECT;
const OUT = path.join(PROJECT, 'results', 'proto', 'warmup', 'checks');
const LOG = path.join(PROJECT, 'logs', `proto-small-face-${RUN}.log`);
fs.mkdirSync(OUT, { recursive: true });
function say(line) { const text = `${new Date().toTimeString().slice(0, 8)} ${line}`; console.log(text); fs.appendFileSync(LOG, text + '\n'); }

async function main() {
  const set = VIDEOS.map((v) => {
    const frames = fs.readdirSync(path.join(PROJECT, 'results', 'rig', 'videos', v, 'samples')).filter((f) => /^frame_\d{5}\.png$/.test(f)).map((f) => Number(f.slice(6, 11)));
    return `${v}:${frames.join(',')}`;
  }).join(';');
  const rec = { run: RUN, which: WHICH, delegate: DELEGATE, set, started: new Date().toISOString(), validity: 'VALID', windowStates: [], notes: [] };
  const chrome = await cdp.launch({ name: `proto-sf-${RUN}`, port: 9340, width: 1000, height: 700, extraArgs: ['--force-device-scale-factor=1'] });
  let stop = false;
  try {
    const page = await cdp.openPage(chrome.port);
    const { windowId } = await page.send('Browser.getWindowForTarget').catch(() => ({ windowId: null }));
    const watch = (async () => {
      while (!stop) {
        let win = null;
        if (windowId !== null) { try { win = (await page.send('Browser.getWindowBounds', { windowId }, 5000)).bounds.windowState; } catch (e) { win = 'unknown'; } }
        rec.windowStates.push(win);
        if (win === 'minimized') { rec.validity = 'INVALID'; rec.notes.push('window minimized'); }
        await cdp.sleep(1000);
      }
    })();
    await cdp.sleep(SETTLE_S * 1000);
    const url = `http://127.0.0.1:8792/app/check-small-face.html?which=${WHICH}&delegate=${DELEGATE}&run=${encodeURIComponent(RUN)}&set=${encodeURIComponent(set)}`;
    await cdp.navigate(page, url);
    say(`opened ${url}`);
    const t0 = Date.now();
    let r = null;
    while (Date.now() - t0 < 90000) {
      r = await page.eval('({ saved: window.checkSaved, vis: document.visibilityState, times: window.checkResult && window.checkResult.times, error: window.checkResult && window.checkResult.error })').catch((e) => ({ error: String(e) }));
      if (r.saved !== undefined && r.saved !== null) break;
      await cdp.sleep(500);
    }
    if (r.vis !== 'visible') { rec.validity = 'INVALID'; rec.notes.push(`page ${r.vis}`); }
    rec.result = r;
    say(`${WHICH}: ${JSON.stringify(r)}`);
    stop = true; await watch;
    page.close();
  } finally {
    stop = true;
    await cdp.close(chrome);
    rec.ended = new Date().toISOString();
    fs.writeFileSync(path.join(OUT, `${RUN}-run.json`), JSON.stringify(rec, null, 1));
    say(`${rec.validity}; wrote ${path.relative(PROJECT, path.join(OUT, `${RUN}-run.json`))}`);
    for (let i = 0; i < 10; i++) {
      try { fs.rmSync(path.join(PROJECT, 'work', 'chrome-rig', `proto-sf-${RUN}`), { recursive: true, force: true }); break; } catch (e) { await cdp.sleep(500); }
    }
  }
}
main().then(() => process.exit(0)).catch((error) => { say(`FAILED: ${error.stack || error.message}`); process.exit(1); });
