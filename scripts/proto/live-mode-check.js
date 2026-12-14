// Open the page as the owner will (normal mode, not test mode) with a rig video as Chrome's
// camera, wait, take two screenshots and print the page's numbers (r17). No real camera is used.
// Usage: node scripts\proto\live-mode-check.js [VIDEO=head-v3-pinch] [SECONDS=12]
// Screenshots: results/proto/gesture-tryon/live-check/shot_1.png, shot_2.png
'use strict';
const fs = require('fs');
const path = require('path');
const cdp = require('../rig/cdp.js');

async function main() {
  const [video = 'head-v3-pinch', secs = '12', query = ''] = process.argv.slice(2);   // query: e.g. sharp=0
  const y4m = path.join(cdp.PROJECT, 'results', 'rig', 'videos', video, `${video}.y4m`);
  const out = path.join(cdp.PROJECT, 'results', 'proto', 'gesture-tryon', 'live-check');
  fs.mkdirSync(out, { recursive: true });
  const chrome = await cdp.launch({ name: 'proto-live', port: 9340, fakeVideo: y4m, width: 1280, height: 800 });
  try {
    const page = await cdp.openPage(chrome.port);
    page.on('Runtime.exceptionThrown', (p) => console.log('EXCEPTION', p.exceptionDetails.exception?.description || p.exceptionDetails.text));
    await cdp.navigate(page, `http://127.0.0.1:8792/app/index.html${query ? `?${query}` : ''}`);
    // r18: the page's visibility and the window state every second (a hidden page or a minimized
    // window stops drawing: such a check is INVALID and is repeated)
    const { windowId } = await page.send('Browser.getWindowForTarget').catch(() => ({ windowId: null }));
    let validity = 'VALID';
    for (let k = 0; k < Number(secs); k++) {
      await cdp.sleep(1000);
      const vis = await page.eval('document.visibilityState');
      let win = null;
      if (windowId !== null) { try { win = (await page.send('Browser.getWindowBounds', { windowId })).bounds.windowState; } catch (e) { win = 'unknown'; } }
      if (vis !== 'visible' || win === 'minimized') validity = `INVALID (hidden at ${k + 1} s: ${vis}, ${win})`;
    }
    console.log('VALIDITY', validity);
    // speed from the page's own log over the last 8 s (no screenshot taken before this point)
    const sp = await page.eval(`(() => { const L = window.proto.log; if (!L.length) return JSON.stringify({ noPictures: true, status: window.proto.status, error: window.proto.error, statusText: document.getElementById('status').textContent }); const tEnd = L[L.length - 1].t; const r = L.filter((x) => x.t > tEnd - 8000);
      const med = (k) => { const v = r.map((x) => x[k]).sort((a, b) => a - b); return v[Math.floor(v.length / 2)]; };
      return JSON.stringify({ pictures_last_8s: r.length, per_s: +(r.length / 8).toFixed(2), total_ms_median: med('total_ms'), face_ms_median: med('face_ms'), hand_ms_median: med('hand_ms'), draw_ms_median: med('draw_ms') }); })()`);
    console.log('SPEED', query || '(default)', sp);
    await page.screenshot(path.join(out, `shot_${query ? query.replace(/[^a-z0-9]/gi, '_') : 'default'}.png`));
    const st = await page.eval(`JSON.stringify({ status: window.proto.status, error: window.proto.error, frames: window.proto.frames,
      loopErrors: window.proto.loopErrors || 0, startup: window.proto.startup, options: window.proto.options,
      hud: document.getElementById('hud').textContent, statusText: document.getElementById('status').textContent,
      stage: [document.getElementById('stage').style.width, document.getElementById('stage').style.height, document.getElementById('stage').style.transform],
      glSize: [document.getElementById('gl').width, document.getElementById('gl').height],
      states: Object.entries(window.proto.log.reduce((a, r) => { a[r.state] = (a[r.state] || 0) + 1; return a; }, {})) })`);
    console.log(st);
    page.close();
  } finally {
    await cdp.close(chrome);
  }
}
main().catch((e) => { console.log(`FAILED: ${e.message}`); process.exit(1); });
