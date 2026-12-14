// Render the rig's test videos in a visible Chrome window, one after another.
//
// Usage: node make-videos.js NAME:VARIANT[:FRAMES[:MOTION[:PREVIEW]]] [...]
//   e.g. node make-videos.js head-v1-front:front head-v1-dim:dim
//        node make-videos.js head-v2-hand-front:front::hand-front          (r15)
//        node make-videos.js head-v2-hand-front:front::hand-front:250,262   (preview frames only)
//   VARIANT is front, dim, side or back; FRAMES (optional) renders only the first N frames.
// Needs server.js running (port 8791). Output: results/rig/videos/NAME/ (see web/render.html).
// Prints progress every 5 s and writes the same lines to logs/make-videos-<time>.log.
'use strict';
const fs = require('fs');
const path = require('path');
const cdp = require('./cdp.js');

const now = new Date();
const two = (n) => String(n).padStart(2, '0');
const stamp = `${now.getFullYear()}${two(now.getMonth() + 1)}${two(now.getDate())}-` +
  `${two(now.getHours())}${two(now.getMinutes())}${two(now.getSeconds())}`;   // local time
const logFile = path.join(cdp.PROJECT, 'logs', `make-videos-${stamp}.log`);
function say(line) {
  const d = new Date();
  const text = `${d.toTimeString().slice(0, 8)} ${line}`;
  console.log(text);
  fs.appendFileSync(logFile, text + '\n');
}

async function main() {
  // r15: NAME:VARIANT[:FRAMES[:MOTION[:PREVIEW]]], MOTION = v1 (default), hand-front or
  // hand-turn; PREVIEW = frame numbers joined by commas (renders only those, to preview/)
  const jobs = process.argv.slice(2).map((a) => {
    const [name, variant, frames, motion, preview] = a.split(':');
    return { name, variant, frames, motion, preview };
  });
  if (!jobs.length) { console.log('usage: node make-videos.js NAME:VARIANT[:FRAMES] ...'); process.exit(2); }
  say(`log: ${logFile}`);
  const chrome = await cdp.launch({ name: 'render', width: 700, height: 620 });
  let failed = 0;
  try {
    const page = await cdp.openPage(chrome.port);
    for (const job of jobs) {
      const url = `${cdp.RIG}/rig/render.html?video=${job.name}&variant=${job.variant}` +
        (job.frames ? `&frames=${job.frames}` : '') + (job.motion ? `&motion=${job.motion}` : '') +
        (job.preview ? `&preview=${job.preview}` : '');
      say(`start ${job.name} (${job.variant}${job.frames ? `, ${job.frames} frames` : ''}${job.motion ? `, motion ${job.motion}` : ''}${job.preview ? `, preview ${job.preview}` : ''})`);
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
