// Stage 2: start a visible Chrome whose camera is a rendered .y4m, open the camera check
// page, and take screenshots at fixed moments through the DevTools protocol.
//
// Usage: node fake-camera-check.js VIDEO_NAME [SHOTS] [GAP_MS]
//   VIDEO_NAME: a folder in results/rig/videos/ (its NAME.y4m is played by the fake camera)
//   SHOTS (default 12) screenshots, GAP_MS (default 500) apart.
// Needs server.js running (port 8791). Output: results/rig/fake-camera/VIDEO_NAME/
//   shot_NN.png and shots.json (time of each shot since the page was opened, and the
//   page's camera status at that moment: settings, frames seen, rate, element positions).
'use strict';
const fs = require('fs');
const path = require('path');
const cdp = require('./cdp.js');

async function main() {
  const [name, shotsArg, gapArg] = process.argv.slice(2);
  if (!name) { console.log('usage: node fake-camera-check.js VIDEO_NAME [SHOTS] [GAP_MS]'); process.exit(2); }
  const shots = Number(shotsArg || 12), gap = Number(gapArg || 500);
  const y4m = path.join(cdp.PROJECT, 'results', 'rig', 'videos', name, `${name}.y4m`);
  if (!fs.existsSync(y4m)) throw new Error(`no such file: ${y4m}`);
  const outDir = path.join(cdp.PROJECT, 'results', 'rig', 'fake-camera', name);
  fs.mkdirSync(outDir, { recursive: true });
  const chrome = await cdp.launch({ name: 'fake-camera', fakeVideo: y4m, width: 1340, height: 760,
    extraArgs: ['--force-device-scale-factor=1'] });
  const record = { video: name, y4m, chromeArgs: chrome.args, shots: [] };
  try {
    const page = await cdp.openPage(chrome.port);
    const opened = Date.now();
    await cdp.navigate(page, `${cdp.RIG}/rig/camera.html`);
    let status = null;
    for (let i = 0; i < 60; i++) {
      status = await page.eval('window.camStatus');
      if (status && (status.state === 'failed' || (status.state === 'running' && status.framesSeen > 0))) break;
      await cdp.sleep(250);
    }
    console.log(`camera status after ${Date.now() - opened} ms: ${JSON.stringify(status)}`);
    if (!status || status.state !== 'running') throw new Error('camera did not start');
    record.firstStatus = status;
    for (let k = 0; k < shots; k++) {
      const file = path.join(outDir, `shot_${String(k).padStart(2, '0')}.png`);
      const before = Date.now() - opened;
      await page.screenshot(file);
      const after = Date.now() - opened;
      const st = await page.eval('window.camStatus');
      record.shots.push({ file: path.basename(file), ms_before: before, ms_after: after, status: st });
      console.log(`shot ${k}: ${before}-${after} ms; frames seen ${st.framesSeen}, rate ${st.fps}`);
      await cdp.sleep(gap);
    }
    page.close();
  } finally {
    fs.writeFileSync(path.join(outDir, 'shots.json'), JSON.stringify(record, null, 2));
    await cdp.close(chrome);
  }
}
main().catch((error) => { console.error('FAILED:', error.message); process.exit(1); });
