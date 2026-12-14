// Render the r17 pinch test videos in a visible Chrome window, one after another.
// New file (r17, 2026-12-11), made from make-videos.js.
//
// Usage: node scripts\rig\make-pinch-videos.js NAME:MOTION[:PREVIEW] [...]
//   MOTION = pinch | pinch-turn | touch; PREVIEW = frame numbers joined by commas (only those
//   frames, to results/rig/videos/NAME/preview/, no video)
//   e.g. node scripts\rig\make-pinch-videos.js head-v3-pinch:pinch head-v3-touch:touch head-v3-pinch-turn:pinch-turn
// Needs the rig server (server.js, port 8791). Output: results/rig/videos/NAME/ (see web/render-pinch.html).
// Progress every 5 s, also written to logs/make-pinch-videos-<time>.log.
'use strict';
const fs = require('fs');
const path = require('path');
const cdp = require('./cdp.js');

const now = new Date();
const two = (n) => String(n).padStart(2, '0');
const stamp = `${now.getFullYear()}${two(now.getMonth() + 1)}${two(now.getDate())}-${two(now.getHours())}${two(now.getMinutes())}${two(now.getSeconds())}`;
const logFile = path.join(cdp.PROJECT, 'logs', `make-pinch-videos-${stamp}.log`);
function say(line) {
  const text = `${new Date().toTimeString().slice(0, 8)} ${line}`;
  console.log(text);
  fs.appendFileSync(logFile, text + '\n');
}

async function main() {
  // NAME:MOTION[:PREVIEW[:EXTRA]]; EXTRA = more address options, e.g. palm=1,0,-0.3&fingers=0,1,0.2
  const jobs = process.argv.slice(2).map((a) => { const [name, motion, preview, extra] = a.split(':'); return { name, motion, preview, extra }; });
  if (!jobs.length) { console.log('usage: node make-pinch-videos.js NAME:MOTION[:PREVIEW] ...'); process.exit(2); }
  say(`log: ${logFile}`);
  const chrome = await cdp.launch({ name: 'render-pinch', port: 9336, width: 700, height: 620 });
  let failed = 0;
  try {
    const page = await cdp.openPage(chrome.port);
    for (const job of jobs) {
      const url = `${cdp.RIG}/rig/render-pinch.html?video=${job.name}&motion=${job.motion}` + (job.preview ? `&preview=${job.preview}` : '') + (job.extra ? `&${job.extra}` : '');
      say(`start ${job.name} (motion ${job.motion}${job.preview ? `, preview ${job.preview}` : ''})`);
      await cdp.navigate(page, url);
      let status = null;
      for (;;) {
        await cdp.sleep(5000);
        status = await page.eval('window.rigStatus');
        if (!status) continue;
        if (status.state === 'done' || status.state === 'failed') break;
        say(`  ${job.name}: ${status.state}, frame ${status.frame} of ${status.total}`);
      }
      if (status.state === 'failed') { failed += 1; say(`FAILED ${job.name}: ${status.error}`); }
      else say(`done ${job.name}: ${status.frame} frames in ${status.seconds} s; ffmpeg ${JSON.stringify(status.ffmpeg)}`);
    }
    page.close();
  } finally {
    await cdp.close(chrome);
  }
  say(failed ? `finished with ${failed} failed` : 'finished, all done');
  process.exit(failed ? 1 : 0);
}
main().catch((error) => { say(`FAILED: ${error.message}`); process.exit(1); });
