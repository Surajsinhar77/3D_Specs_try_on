// Helper commands for the r5 hands-on survey, beside session.js (same Chrome: RIG_PORT/RIG_NAME).
//
// Usage: node survey.js COMMAND [ARGS]
//   launch VIDEO [WxH] [phone]    start Chrome with the fake camera; "phone" = iPhone user agent
//                                 (no other emulation; say so when used)
//   burst DIR N MS [X Y]          optional click at X,Y, then N screenshots MS apart (JPEG) to
//                                 results/rig/survey/DIR/; names carry ms since the start/click
//   find TEXT                     buttons/links whose text or label contains TEXT, in the top
//                                 page and in every iframe target; prints centre points
//   clicktext TEXT [N]            click the Nth (default 0) match of find: a real mouse click
//                                 for the top page; element.click() inside an iframe target
//   text [URLPART]                visible text of the top page (or of the iframe target whose
//                                 address contains URLPART), first 3000 characters
//   frames                        iframe elements of the top page: address and rectangle
//   evalin URLPART EXPR           evaluate EXPR in the iframe target whose address has URLPART
//   scroll DY [X Y]               mouse wheel by DY pixels at X,Y (default the middle)
//   key KEY                       press a key (Escape, Enter, ...)
// Addresses printed or logged have api keys and tokens replaced by "(removed)".
'use strict';
const fs = require('fs');
const path = require('path');
const cdp = require('../cdp.js');

const PORT = Number(process.env.RIG_PORT || 9335);
const NAME = process.env.RIG_NAME || 'survey';
const LOG = path.join(cdp.PROJECT, 'logs', `${NAME}.log`);
const OUT = path.join(cdp.PROJECT, 'results', 'rig', 'survey');
const PHONE_UA = 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 '
  + '(KHTML, like Gecko) Version/17.5 Mobile/15E148 Safari/604.1';

function clean(text) {
  return String(text).replace(/((?:api[_-]?key|apikey|key|token|secret|auth|_bt)[=:]\s*)[^&\s"']+/gi, '$1(removed)');
}
function note(line) {
  const d = new Date();
  const text = `${d.toLocaleDateString('en-CA')} ${d.toTimeString().slice(0, 8)} ${clean(line)}`;
  console.log(text);
  fs.appendFileSync(LOG, text + '\n');
}
const clock = () => new Date().toTimeString().slice(0, 8);

async function targets() {
  return (await fetch(`http://127.0.0.1:${PORT}/json/list`)).json();
}
async function attach(target) {
  const s = await cdp.connect(target.webSocketDebuggerUrl);
  await s.send('Runtime.enable');
  return s;
}

const FIND_JS = (needle) => `(() => {
  const needle = ${JSON.stringify(needle.toLowerCase())};
  const out = [];
  const all = document.querySelectorAll('button, a, [role=button], input[type=button], input[type=submit], label, span, div, p, li, img');
  for (const el of all) {
    const own = [el.innerText || '', el.getAttribute('aria-label') || '', el.getAttribute('title') || '', el.value || '', el.alt || ''].join(' ').toLowerCase();
    if (!own.includes(needle)) continue;
    // keep the innermost match only
    let inner = false;
    for (const c of el.querySelectorAll('*')) {
      const t = [c.innerText || '', c.getAttribute('aria-label') || ''].join(' ').toLowerCase();
      if (t.includes(needle)) { inner = true; break; }
    }
    if (inner) continue;
    const r = el.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) continue;
    const st = getComputedStyle(el);
    if (st.visibility === 'hidden' || st.display === 'none') continue;
    out.push({ tag: el.tagName, text: (el.innerText || el.getAttribute('aria-label') || el.alt || '').trim().slice(0, 60),
      x: Math.round(r.x + r.width / 2), y: Math.round(r.y + r.height / 2), w: Math.round(r.width), h: Math.round(r.height) });
  }
  return out.slice(0, 15);
})()`;

const FRAMES_JS = `Array.from(document.querySelectorAll('iframe')).map(f => { const r = f.getBoundingClientRect();
  return { src: f.src, x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height) }; })`;

// Send a command to a flattened child session (an out-of-process iframe) over the page's socket.
function sendTo(s, sessionId, method, params = {}, timeoutMs = 15000) {
  const id = s.nextId++;
  return new Promise((resolve, reject) => {
    const timer = setTimeout(() => { s.pending.delete(id); reject(new Error(`${method}: no answer`)); }, timeoutMs);
    s.pending.set(id, { method, resolve: (v) => { clearTimeout(timer); resolve(v); },
      reject: (e) => { clearTimeout(timer); reject(e); } });
    s.ws.send(JSON.stringify({ id, method, params, sessionId }));
  });
}
async function evalIn(s, sessionId, expression, timeoutMs = 15000, contextId = undefined) {
  const params = { expression, returnByValue: true, awaitPromise: true };
  if (contextId !== undefined) params.contextId = contextId;
  const r = sessionId ? await sendTo(s, sessionId, 'Runtime.evaluate', params, timeoutMs)
    : await s.send('Runtime.evaluate', params, timeoutMs);
  if (r.exceptionDetails) throw new Error(r.exceptionDetails.text);
  return r.result.value;
}
// Same-process child frames of one session: each gets an isolated world to evaluate in.
async function childFrames(s, sessionId, frames) {
  const call = (m, p) => (sessionId ? sendTo(s, sessionId, m, p) : s.send(m, p));
  try {
    const { frameTree } = await call('Page.getFrameTree', {});
    const walk = async (node, depth) => {
      if (depth > 0) {
        try {
          const w = await call('Page.createIsolatedWorld', { frameId: node.frame.id, worldName: 'survey' });
          frames.push({ sessionId, contextId: w.executionContextId, url: node.frame.url, type: 'frame' });
        } catch (error) { /* frame lives in another process */ }
      }
      for (const c of node.childFrames || []) await walk(c, depth + 1);
    };
    await walk(frameTree, 0);
  } catch (error) { /* no Page domain */ }
}
// The top page, its same-process frames, and every out-of-process iframe (nested ones too).
async function allFrames(s) {
  const frames = [{ sessionId: null, url: 'top page', type: 'page' }];
  const seen = new Set();
  const attached = [];
  s.on('Target.attachedToTarget', (p) => {
    if (seen.has(p.sessionId)) return;
    seen.add(p.sessionId);
    attached.push(p.sessionId);
    frames.push({ sessionId: p.sessionId, url: p.targetInfo.url, type: p.targetInfo.type });
    sendTo(s, p.sessionId, 'Target.setAutoAttach', { autoAttach: true, waitForDebuggerOnStart: false, flatten: true }).catch(() => {});
  });
  await s.send('Target.setAutoAttach', { autoAttach: true, waitForDebuggerOnStart: false, flatten: true });
  await cdp.sleep(1500);
  await childFrames(s, null, frames);
  for (const id of attached) await childFrames(s, id, frames);
  return frames;
}
async function findAll(needle, s) {
  const frames = await allFrames(s);
  const found = [];
  for (const f of frames) {
    try {
      const hits = await evalIn(s, f.sessionId, FIND_JS(needle), 15000, f.contextId);
      for (const h of hits || []) found.push({ where: f.type, url: f.url, sessionId: f.sessionId, contextId: f.contextId, ...h });
    } catch (error) {
      console.log(`(could not search ${f.type} ${clean(f.url).slice(0, 80)}: ${error.message.slice(0, 80)})`);
    }
  }
  return found;
}

async function main() {
  const [command, ...rest] = process.argv.slice(2);
  if (command === 'launch') {
    const [video, size, mode] = rest;
    const [width, height] = (size || '1280x860').split('x').map(Number);
    const fakeVideo = path.join(cdp.PROJECT, 'results', 'rig', 'videos', video, `${video}.y4m`);
    if (!fs.existsSync(fakeVideo)) throw new Error(`no such file: ${fakeVideo}`);
    const extraArgs = ['--force-device-scale-factor=1'];
    if (mode === 'phone') extraArgs.push(`--user-agent=${PHONE_UA}`);
    const chrome = await cdp.launch({ name: NAME, port: PORT, fakeVideo, width, height,
      keepRunning: true, extraArgs });
    note(`launch: Chrome pid ${chrome.proc.pid}, camera ${video}, window ${width}x${height}${mode === 'phone' ? ', iPhone user agent' : ''}`);
    return;
  }
  const page = await cdp.openPage(PORT);
  try {
    if (command === 'nav') {
      const start = Date.now();
      await cdp.navigate(page, rest[0]);
      note(`nav ${rest[0]}: load event after ${Date.now() - start} ms`);
    } else if (command === 'find' || command === 'clicktext') {
      const needle = rest[0];
      const found = await findAll(needle, page);
      if (command === 'find') {
        found.forEach((f, i) => console.log(`${i}\t${f.where}\t${f.tag}\t"${f.text.replace(/\s+/g, ' ')}"\t(${f.x}, ${f.y}) ${f.w}x${f.h}\t${clean(f.url).slice(0, 70)}`));
        if (!found.length) console.log('nothing found');
        return;
      }
      const f = found[Number(rest[1] || 0)];
      if (!f) { note(`clicktext "${needle}": nothing found`); return; }
      if (f.where === 'page') {
        for (const type of ['mouseMoved', 'mousePressed', 'mouseReleased']) {
          await page.send('Input.dispatchMouseEvent', { type, x: f.x, y: f.y, button: 'left', clickCount: 1 });
        }
        note(`clicktext "${needle}": mouse click at ${f.x} ${f.y} (${f.tag} "${f.text}")`);
      } else {
        const js = `(() => { const el = document.elementFromPoint(${f.x}, ${f.y}); el.click(); return el.tagName; })()`;
        const tag = await evalIn(page, f.sessionId, js, 15000, f.contextId);
        note(`clicktext "${needle}": element.click() on ${tag} inside iframe ${clean(f.url).slice(0, 80)}`);
      }
    } else if (command === 'waitclick') {
      // waitclick TEXT TIMEOUT_MS: poll the top page and its frames; real mouse click on the
      // first visible match as soon as it shows (only for matches in the top page)
      const needle = rest[0];
      const limit = Number(rest[1] || 40000);
      const start = Date.now();
      let hit = null;
      while (!hit && Date.now() - start < limit) {
        const hits = await evalIn(page, null, FIND_JS(needle));
        if (hits && hits.length) hit = hits[0];
        else await cdp.sleep(150);
      }
      if (!hit) { note(`waitclick "${needle}": not seen in ${limit} ms`); return; }
      for (const type of ['mouseMoved', 'mousePressed', 'mouseReleased']) {
        await page.send('Input.dispatchMouseEvent', { type, x: hit.x, y: hit.y, button: 'left', clickCount: 1 });
      }
      note(`waitclick "${needle}": seen after ${Date.now() - start} ms, mouse click at ${hit.x} ${hit.y}`);
    } else if (command === 'text' || command === 'evalin') {
      const part = rest[0];
      const frames = await allFrames(page);
      const f = (command === 'text' && !part) ? frames[0] : frames.find((x) => x.url.includes(part));
      if (!f) { console.log('no such frame; frames: ' + frames.map((x) => clean(x.url).slice(0, 60)).join(' | ')); return; }
      const expr = command === 'text' ? '(document.body ? document.body.innerText : "").slice(0, 3000)' : rest.slice(1).join(' ');
      const value = await evalIn(page, f.sessionId, expr, 30000, f.contextId);
      console.log(clean(typeof value === 'string' ? value : JSON.stringify(value, null, 1)));
    } else if (command === 'allframes') {
      const frames = await allFrames(page);
      for (const f of frames) console.log(`${f.type}\t${clean(f.url).slice(0, 160)}`);
    } else if (command === 'frames') {
      const value = await page.eval(FRAMES_JS);
      for (const f of value) console.log(`(${f.x}, ${f.y}) ${f.w}x${f.h}\t${clean(f.src)}`);
      if (!value.length) console.log('no iframes');
    } else if (command === 'burst' || command === 'navburst' || command === 'burstclick') {
      // navburst URL DIR N MS: start loading URL, then shoot at once (times from the navigation)
      // burstclick TEXT IDX DIR N MS: click the IDX-th match of TEXT (scrolled into view; a
      //   real mouse click in the top page, element.click() inside a frame), then shoot
      let url = null, target = null;
      if (command === 'navburst') url = rest.shift();
      if (command === 'burstclick') {
        const needle = rest.shift();
        const idx = Number(rest.shift());
        const found = await findAll(needle, page);
        target = found[idx];
        if (!target) { note(`burstclick "${needle}" ${idx}: nothing found`); return; }
        if (target.where === 'page') {
          // scroll the match into view, then read its centre again
          const js = `(() => { const hits = []; const needle = ${JSON.stringify(needle.toLowerCase())};
            for (const el of document.querySelectorAll('button, a, [role=button], input[type=button], input[type=submit], label, span, div, p, li, img')) {
              const own = [el.innerText || '', el.getAttribute('aria-label') || '', el.getAttribute('title') || '', el.value || '', el.alt || ''].join(' ').toLowerCase();
              if (!own.includes(needle)) continue;
              let inner = false;
              for (const c of el.querySelectorAll('*')) { const t = [c.innerText || '', c.getAttribute('aria-label') || ''].join(' ').toLowerCase(); if (t.includes(needle)) { inner = true; break; } }
              if (inner) continue;
              const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) continue;
              const st = getComputedStyle(el); if (st.visibility === 'hidden' || st.display === 'none') continue;
              hits.push(el); }
            const el = hits[${idx}]; el.scrollIntoView({ block: 'center', behavior: 'instant' });
            return new Promise((done) => setTimeout(() => { const r = el.getBoundingClientRect();
              done([Math.round(r.x + r.width / 2), Math.round(r.y + r.height / 2)]); }, 700)); })()`;
          const xy = await evalIn(page, null, js);
          target.x = xy[0]; target.y = xy[1];
        }
      }
      const [dir, nText, msText, xText, yText] = rest;
      const n = Number(nText), every = Number(msText);
      const folder = path.join(OUT, dir);
      fs.mkdirSync(folder, { recursive: true });
      const record = { started: clock(), shots: [] };
      const start = Date.now();
      if (url) {
        await page.send('Page.navigate', { url });
        record.navigated = clean(url);
      }
      if (target) {
        if (target.where === 'page') {
          for (const type of ['mouseMoved', 'mousePressed', 'mouseReleased']) {
            await page.send('Input.dispatchMouseEvent', { type, x: target.x, y: target.y, button: 'left', clickCount: 1 });
          }
          record.click = [target.x, target.y];
        } else {
          await evalIn(page, target.sessionId, `(() => { const el = document.elementFromPoint(${target.x}, ${target.y}); el.click(); return 1; })()`, 15000, target.contextId);
          record.click = `element.click() in frame at ${target.x},${target.y}`;
        }
      }
      if (xText !== undefined) {
        for (const type of ['mouseMoved', 'mousePressed', 'mouseReleased']) {
          await page.send('Input.dispatchMouseEvent', { type, x: Number(xText), y: Number(yText), button: 'left', clickCount: 1 });
        }
        record.click = [Number(xText), Number(yText)];
      }
      for (let i = 0; i < n; i++) {
        const due = start + i * every;
        const wait = due - Date.now();
        if (wait > 0) await cdp.sleep(wait);
        const before = Date.now() - start;
        let shot = null;
        for (let k = 0; k < 25 && !shot; k++) {   // during a navigation the page can be between documents
          try { shot = await page.send('Page.captureScreenshot', { format: 'jpeg', quality: 70 }); }
          catch (error) { if (k === 24) throw error; await cdp.sleep(200); }
        }
        const after = Date.now() - start;
        // named by the time Chrome FINISHED the picture (correction of 03:03)
        const file = `b${String(i).padStart(2, '0')}_t${String(after).padStart(6, '0')}.jpg`;
        fs.writeFileSync(path.join(folder, file), Buffer.from(shot.data, 'base64'));
        record.shots.push({ file, ms_before: before, ms_after: after, clock: clock() });
      }
      fs.writeFileSync(path.join(folder, `burst-${record.started.replace(/:/g, '')}.json`), JSON.stringify(record, null, 1));
      note(`burst ${dir}: ${n} shots every ${every} ms${record.click ? ` after click ${record.click}` : ''}, last at ${record.shots[n - 1].ms_before} ms`);
    } else if (command === 'scroll') {
      const dy = Number(rest[0]);
      const x = Number(rest[1] || 640), y = Number(rest[2] || 430);
      await page.send('Input.dispatchMouseEvent', { type: 'mouseWheel', x, y, deltaX: 0, deltaY: dy });
      note(`scroll ${dy} at ${x} ${y}`);
    } else if (command === 'key') {
      const key = rest[0];
      await page.send('Input.dispatchKeyEvent', { type: 'keyDown', key, code: key, windowsVirtualKeyCode: key === 'Escape' ? 27 : key === 'Enter' ? 13 : 0 });
      await page.send('Input.dispatchKeyEvent', { type: 'keyUp', key, code: key, windowsVirtualKeyCode: key === 'Escape' ? 27 : key === 'Enter' ? 13 : 0 });
      note(`key ${key}`);
    } else {
      console.log('commands: launch VIDEO [WxH] [phone] | burst DIR N MS [X Y] | find TEXT | clicktext TEXT [N] | text [URLPART] | frames | evalin URLPART EXPR | scroll DY [X Y] | key KEY');
    }
  } finally {
    page.close();
  }
}
// Exit at once: cdp.navigate leaves a 60 s timer running, which otherwise keeps Node alive.
main().then(() => process.exit(0)).catch((error) => { note(`FAILED: ${error.message}`); process.exit(1); });
