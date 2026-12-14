// r22 copy of r21's render.js: needs server_rf.js on port 8796; Chrome profile in work/chrome-rig/realframe/.
// Usage: node render.js JOBS.json [--visible]
//   JOBS.json: [ {glb, outDir, views:[...], kinds:[...], bg, light}, ... ]  (see web/render.html)
// Chrome runs headless (new mode) unless --visible; its profile and TEMP are in work/chrome-rig/frame3d/.
'use strict';
const fs = require('fs');
const cdp = require('../rig/cdp.js');

async function main() {
  const file = process.argv[2];
  if (!file) { console.log('usage: node render.js JOBS.json [--visible]'); process.exit(2); }
  const jobs = JSON.parse(fs.readFileSync(file, 'utf8'));
  const extra = process.argv.includes('--visible') ? [] : ['--headless=new'];
  const chrome = await cdp.launch({ name: 'realframe', port: 9346, width: 1400, height: 1100, extraArgs: extra });
  try {
    const page = await cdp.openPage(chrome.port, 'http://127.0.0.1:8796/web/render.html');
    for (let i = 0; i < 60 && !(await page.eval('window.frameReady === true')); i++) await cdp.sleep(500);
    if (!(await page.eval('window.frameReady === true'))) throw new Error('render page not ready in 30 s');
    const gl = await page.eval(`(() => { const c = document.createElement('canvas'); const g = c.getContext('webgl2');
      if (!g) return 'no webgl2'; const d = g.getExtension('WEBGL_debug_renderer_info');
      return d ? g.getParameter(d.UNMASKED_RENDERER_WEBGL) : 'webgl2 (renderer hidden)'; })()`);
    console.log(`WebGL: ${gl}`);
    for (const job of jobs) {
      const t = Date.now();
      const r = await page.eval(`window.renderJob(${JSON.stringify(job)})`, 600000);
      console.log(`${new Date().toTimeString().slice(0, 8)} ${job.outDir} <- ${job.glb}: ${r.images} images in ${r.ms} ms (wall ${Date.now() - t} ms)`);
    }
    page.close();
  } finally {
    await cdp.close(chrome);
  }
}
main().catch((e) => { console.error('FAILED:', e.message); process.exit(1); });

