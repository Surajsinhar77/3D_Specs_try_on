// Run check-frames.html in a visible Chrome and print its numbers (r17).
// Usage: node scripts\proto\check-frames.js VIDEO DIR N,N,...      (DIR = preview or samples)
// Needs the prototype server (port 8792). Output: results/proto/gesture-tryon/checks/VIDEO-DIR-check.png/.json
'use strict';
const cdp = require('../rig/cdp.js');

async function main() {
  const [video, dir, frames] = process.argv.slice(2);
  if (!video || !dir || !frames) { console.log('usage: node check-frames.js VIDEO DIR N,N,...'); process.exit(2); }
  const chrome = await cdp.launch({ name: 'proto-check', port: 9338, width: 1340, height: 900 });
  try {
    const page = await cdp.openPage(chrome.port, `http://127.0.0.1:8792/app/check-frames.html?video=${video}&dir=${dir}&frames=${frames}`);
    let r = null;
    for (let i = 0; i < 120 && !r; i++) { await cdp.sleep(500); r = await page.eval('window.checkResult'); }
    if (!r) throw new Error('no result in 60 s');
    if (r.error) throw new Error(r.error);
    for (const x of r) console.log(JSON.stringify(x));
    page.close();
  } finally {
    await cdp.close(chrome);
  }
}
main().catch((e) => { console.log(`FAILED: ${e.message}`); process.exit(1); });
