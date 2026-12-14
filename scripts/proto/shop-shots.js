// r19 (2026-12-11): look at the shop page test: two screenshots of one mode-B page, one 6 s after
// the load event (before the click) and one 3 s after the "Try on" click. Not a measurement.
// Usage (prototype server running): node scripts\proto\shop-shots.js
// Writes results/proto/preload/shots/shop-before-click.png and shop-after-click.png
'use strict';
const path = require('path');
const cdp = require('../rig/cdp.js');

async function main() {
  const out = path.join(cdp.PROJECT, 'results', 'proto', 'preload', 'shots');
  const y4m = path.join(cdp.PROJECT, 'results', 'rig', 'videos', 'head-still-front', 'head-still-front.y4m');
  const chrome = await cdp.launch({ name: 'proto-pre-shots', port: 9339, fakeVideo: y4m, width: 1280, height: 860, extraArgs: ['--force-device-scale-factor=1'] });
  try {
    const page = await cdp.openPage(chrome.port);
    await cdp.navigate(page, 'http://127.0.0.1:8792/app/shop.html?mode=B&test=1&run=shots&afterS=30&delegate=GPU');
    await cdp.sleep(6000);
    await page.screenshot(path.join(out, 'shop-before-click.png'));
    const b = await page.eval(`(() => { const r = document.getElementById('tryBtn').getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; })()`);
    await page.send('Input.dispatchMouseEvent', { type: 'mouseMoved', x: b[0], y: b[1] });
    await page.send('Input.dispatchMouseEvent', { type: 'mousePressed', x: b[0], y: b[1], button: 'left', clickCount: 1 });
    await page.send('Input.dispatchMouseEvent', { type: 'mouseReleased', x: b[0], y: b[1], button: 'left', clickCount: 1 });
    await cdp.sleep(3000);
    await page.screenshot(path.join(out, 'shop-after-click.png'));
    console.log('glasses at', await page.eval('window.proto && window.proto.firstGlassesAt'));
    page.close();
  } finally {
    await cdp.close(chrome);
    require('fs').rmSync(path.join(cdp.PROJECT, 'work', 'chrome-rig', 'proto-pre-shots'), { recursive: true, force: true });
  }
}
main().then(() => process.exit(0)).catch((e) => { console.log('FAILED', e.message); process.exit(1); });
