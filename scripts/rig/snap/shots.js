// Takes a series of screenshots of the open tab of a running rig Chrome, through one
// DevTools connection, so the pictures come quickly one after another.
// Usage: node shots.js PORT OUT_DIR COUNT INTERVAL_MS [PREFIX]
//   OUT_DIR is under results/rig/ (e.g. platforms/perfectcorp/run1)
// Prints and appends to OUT_DIR/shots.txt: file name, clock time, ms since the first shot.
'use strict';
const fs = require('fs');
const path = require('path');
const cdp = require('../cdp.js');

async function main() {
  const [portText, outDir, countText, intervalText, prefixArg] = process.argv.slice(2);
  if (!outDir) throw new Error('usage: node shots.js PORT OUT_DIR COUNT INTERVAL_MS [PREFIX]');
  const port = Number(portText);
  const count = Number(countText || 10);
  const interval = Number(intervalText || 1000);
  const prefix = prefixArg || 's';
  const dir = path.join(cdp.PROJECT, 'results', 'rig', outDir);
  fs.mkdirSync(dir, { recursive: true });
  const log = path.join(dir, 'shots.txt');
  const page = await cdp.openPage(port);
  const start = Date.now();
  for (let i = 0; i < count; i++) {
    const due = start + i * interval;
    const wait = due - Date.now();
    if (wait > 0) await cdp.sleep(wait);
    const taken = Date.now();
    const result = await page.send('Page.captureScreenshot', { format: 'jpeg', quality: 85 });
    const name = `${prefix}${String(i).padStart(2, '0')}.jpg`;
    fs.writeFileSync(path.join(dir, name), Buffer.from(result.data, 'base64'));
    const clock = new Date(taken).toTimeString().slice(0, 8);
    const line = `${name}\t${clock}\t${taken - start}`;
    console.log(line);
    fs.appendFileSync(log, line + '\n');
  }
  process.exit(0);
}
main().catch((e) => { console.error('FAILED:', e.message); process.exit(1); });
