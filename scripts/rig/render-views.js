// Render fixed orthographic views of the head scan in a visible Chrome window.
//
// Usage: node render-views.js JOB.json
//   JOB.json: { "outDir": "landmarks/views-1", "views": [ {name, dir, target, half, size,
//               markers}, ... ] }   (see web/views.html for the fields)
// Needs server.js running (port 8791). Saves under results/rig/<outDir>/.
'use strict';
const fs = require('fs');
const cdp = require('./cdp.js');

async function main() {
  const jobFile = process.argv[2];
  if (!jobFile) { console.log('usage: node render-views.js JOB.json'); process.exit(2); }
  const job = JSON.parse(fs.readFileSync(jobFile, 'utf8'));
  const chrome = await cdp.launch({ name: 'views', width: 1100, height: 1150 });
  try {
    const page = await cdp.openPage(chrome.port, `${cdp.RIG}/rig/views.html`);
    for (let i = 0; i < 60 && !(await page.eval('window.rigReady === true')); i++) await cdp.sleep(500);
    if (!(await page.eval('window.rigReady === true'))) throw new Error('views page not ready in 30 s');
    for (const view of job.views) {
      const meta = await page.eval(`window.renderView(${JSON.stringify({ ...view, outDir: job.outDir })})`);
      console.log(`saved ${job.outDir}/${meta.name}.png  right ${meta.right}  up ${meta.up}`);
    }
    page.close();
  } finally {
    await cdp.close(chrome);
  }
}
main().catch((error) => { console.error('FAILED:', error.message); process.exit(1); });
