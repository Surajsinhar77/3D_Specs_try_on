// Step-by-step control of one visible Chrome (debugging port 9334), for exploring a
// product's try-on by hand: each call does one step and ends; Chrome stays open between.
//
// Usage: node session.js COMMAND [ARGS]
//   launch [VIDEO_NAME] [WxH]   start Chrome (fresh profile in work/chrome-rig/session/);
//                               with VIDEO_NAME its camera is results/rig/videos/NAME/NAME.y4m
//   nav URL                     open URL in the first tab; prints ms to the load event
//   shot PATH                   screenshot of the tab to results/rig/PATH (.png)
//   click X Y                   mouse click at CSS pixel X, Y of the tab (works inside iframes)
//   eval EXPRESSION             evaluate in the top page; prints the JSON result
//   targets                     list pages and iframes Chrome knows
//   close                       close Chrome
// Every command appends a line to logs/session.log.
'use strict';
const fs = require('fs');
const path = require('path');
const cdp = require('./cdp.js');

// RIG_PORT and RIG_NAME let two sessions run side by side (each its own Chrome, profile and log).
const PORT = Number(process.env.RIG_PORT || 9334);
const NAME = process.env.RIG_NAME || 'session';
const LOG = path.join(cdp.PROJECT, 'logs', `${NAME}.log`);
function note(line) {
  const d = new Date();
  const text = `${d.toLocaleDateString('en-CA')} ${d.toTimeString().slice(0, 8)} ${line}`;
  console.log(text);
  fs.appendFileSync(LOG, text + '\n');
}

async function main() {
  const [command, ...rest] = process.argv.slice(2);
  if (command === 'launch') {
    const [video, size] = rest;
    const [width, height] = (size || '1280x860').split('x').map(Number);
    const fakeVideo = video ? path.join(cdp.PROJECT, 'results', 'rig', 'videos', video, `${video}.y4m`) : null;
    if (fakeVideo && !fs.existsSync(fakeVideo)) throw new Error(`no such file: ${fakeVideo}`);
    const chrome = await cdp.launch({ name: NAME, port: PORT, fakeVideo, width, height,
      keepRunning: true, extraArgs: ['--force-device-scale-factor=1'] });
    note(`launch: Chrome pid ${chrome.proc.pid}, camera ${video || 'none'}, window ${width}x${height}`);
    return;
  }
  if (command === 'close') {
    await cdp.close({ port: PORT, proc: { exitCode: 0 } });
    note('close');
    return;
  }
  if (command === 'targets') {
    const list = await (await fetch(`http://127.0.0.1:${PORT}/json/list`)).json();
    for (const t of list) console.log(`${t.type}\t${t.url}`);
    return;
  }
  const page = await cdp.openPage(PORT);
  try {
    if (command === 'nav') {
      const start = Date.now();
      await cdp.navigate(page, rest[0]);
      note(`nav ${rest[0]}: load event after ${Date.now() - start} ms`);
    } else if (command === 'shot') {
      const file = path.join(cdp.PROJECT, 'results', 'rig', rest[0]);
      await page.screenshot(file);
      note(`shot ${rest[0]}`);
    } else if (command === 'click') {
      const x = Number(rest[0]), y = Number(rest[1]);
      for (const type of ['mouseMoved', 'mousePressed', 'mouseReleased']) {
        await page.send('Input.dispatchMouseEvent', { type, x, y, button: 'left', clickCount: 1 });
      }
      note(`click ${x} ${y}`);
    } else if (command === 'eval') {
      const value = await page.eval(rest.join(' '));
      console.log(JSON.stringify(value, null, 1));
    } else {
      console.log('commands: launch [VIDEO] [WxH] | nav URL | shot PATH | click X Y | eval EXPR | targets | close');
    }
  } finally {
    page.close();
  }
}
main().catch((error) => { note(`FAILED: ${error.message}`); process.exit(1); });
