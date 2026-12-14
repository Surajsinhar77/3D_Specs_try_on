// Stage 4 driver: one measured run of a live try-on page with the rig's fake camera.
//
// Usage (from the project folder):  node scripts\rig\measure\measure.js CONFIG.json
//
// CONFIG (JSON):
//   product, run          names; results go to results/rig/measure/<product>/<run>/,
//                         screencast frames to work/measure/<product>/<run>/frames/
//   url                   the page to open
//   video                 rig video name (results/rig/videos/<video>/<video>.y4m)
//   port, profile         Chrome debugging port and profile name (work/chrome-rig/<profile>/)
//   window [w, h]         window size passed to Chrome (default [1280, 860])
//   start                 { texts: ["I agree"], x, y, timeoutS } : the start button is found
//                         by its text in any frame (real mouse click at its centre); if not
//                         found, x, y are clicked
//   preClicks             optional [{texts|x,y, waitMs}] clicked before the start button
//   waitAfterLoadMs       wait after the load event before looking for the button
//   cpu                   CPU slowdown factor for every target (1 = none)
//   network               null or { name, latencyMs, downBps, upBps } (bytes a second)
//   recordS               seconds to record after the start click
//   reference             true: after the page's camera opened, add a small strip that shows
//                         the same camera directly (plain video element) in the bottom right
//   referenceAfterGumMs   wait this long after the page's camera opened before adding it
//   screencast            { quality, maxWidth, maxHeight }
//
// What it does: starts a visible Chrome with the fake camera; attaches to every target
// (page, frames in other processes, workers) and on each: records network traffic, applies
// the CPU slowdown and network conditions, and adds a small script that only notes when
// getUserMedia was called and answered (times); opens the page; clicks the start button;
// records the screen with Page.startScreencast (each frame with Chrome's own timestamp);
// optionally adds the reference strip; then saves run.json and closes Chrome.
'use strict';
const fs = require('fs');
const os = require('os');
const path = require('path');
const cdp = require('../cdp.js');

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const PROJECT = cdp.PROJECT;

// ---------- a flat-mode DevTools client: one socket, many sessions ----------
class Client {
  constructor(ws) {
    this.ws = ws; this.nextId = 1; this.pending = new Map(); this.handlers = [];
    ws.onmessage = (event) => {
      const m = JSON.parse(event.data);
      if (m.id && this.pending.has(m.id)) {
        const p = this.pending.get(m.id); this.pending.delete(m.id);
        if (m.error) p.reject(new Error(`${p.method}: ${m.error.message}`)); else p.resolve(m.result);
      } else if (m.method) {
        for (const h of this.handlers) { try { h(m.method, m.params, m.sessionId); } catch (e) { console.error('handler', e); } }
      }
    };
  }
  send(method, params = {}, sessionId = undefined, timeoutMs = 60000) {
    const id = this.nextId++;
    return new Promise((resolve, reject) => {
      const timer = setTimeout(() => { this.pending.delete(id); reject(new Error(`${method}: no answer in ${timeoutMs} ms`)); }, timeoutMs);
      this.pending.set(id, { method, resolve: (v) => { clearTimeout(timer); resolve(v); }, reject: (e) => { clearTimeout(timer); reject(e); } });
      const msg = { id, method, params };
      if (sessionId) msg.sessionId = sessionId;
      this.ws.send(JSON.stringify(msg));
    });
  }
  on(handler) { this.handlers.push(handler); }
}

// Notes only the times of getUserMedia calls (and the track settings); changes nothing else.
const GUM_HOOK = `(() => {
  if (window.__rigGum || !navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) return;
  window.__rigGum = [];
  const md = navigator.mediaDevices, orig = md.getUserMedia.bind(md);
  md.getUserMedia = function (c) {
    const rec = { calledAt: performance.timeOrigin + performance.now(), constraints: JSON.stringify(c), url: location.origin };
    window.__rigGum.push(rec);
    return orig(c).then((s) => {
      rec.resolvedAt = performance.timeOrigin + performance.now();
      const t = s.getVideoTracks()[0]; if (t) rec.settings = t.getSettings();
      return s;
    }, (e) => { rec.error = String(e); throw e; });
  };
})();`;

// (r15, 2026-12-11, on the lead's request) Notes the page's visibility at start and every
// visibilitychange with its time, in every page and frame. A hidden page (window minimized)
// gets no requestAnimationFrame calls, which would spoil the timing: such a run is INVALID.
const VIS_HOOK = `(() => {
  if (window.__rigVis) return;
  const now = () => performance.timeOrigin + performance.now();
  const v = window.__rigVis = { initial: document.visibilityState, at: now(), changes: [] };
  document.addEventListener('visibilitychange', () => v.changes.push([now(), document.visibilityState]), true);
})();`;

// The reference strip: the same camera in a plain video element, showing only the top
// frame-code strip of the picture (source x 204..444, y 0..20), at scale 1, not mirrored.
const REFERENCE = `(async () => {
  const box = document.createElement('div');
  box.id = 'rig-ref';
  box.style.cssText = 'position:fixed!important;right:6px!important;bottom:6px!important;width:240px!important;height:20px!important;overflow:hidden!important;z-index:2147483647!important;background:#000!important;pointer-events:none!important;margin:0!important;padding:0!important;border:0!important;transform:none!important';
  const v = document.createElement('video');
  v.muted = true; v.autoplay = true; v.playsInline = true;
  v.style.cssText = 'position:absolute!important;left:-204px!important;top:0!important;width:640px!important;height:480px!important;max-width:none!important;max-height:none!important;transform:none!important;object-fit:fill!important;margin:0!important;padding:0!important;border:0!important';
  box.appendChild(v); document.documentElement.appendChild(box);
  const t0 = performance.timeOrigin + performance.now();
  const s = await navigator.mediaDevices.getUserMedia({ video: { width: 640, height: 480 }, audio: false });
  v.srcObject = s; await v.play();
  const ref = window.__rigRef = { openedAt: t0, resolvedAt: performance.timeOrigin + performance.now(), samples: [] };
  const cb = (now, m) => {
    ref.samples.push([performance.timeOrigin + now, m.presentationTime, m.expectedDisplayTime, m.captureTime ?? null, m.receiveTime ?? null, m.mediaTime, m.presentedFrames]);
    if (ref.samples.length > 2000) ref.samples.shift();
    v.requestVideoFrameCallback(cb);
  };
  v.requestVideoFrameCallback(cb);
  const r = box.getBoundingClientRect();
  const t = s.getVideoTracks()[0];
  ref.rect = { x: r.x, y: r.y, w: r.width, h: r.height };
  ref.settings = t.getSettings(); ref.label = t.label; ref.timeOrigin = performance.timeOrigin;
  return { rect: ref.rect, settings: ref.settings };
})()`;

// Finds a visible element whose own text is one of TEXTS; returns the element.
const FINDER = (texts, index = 0) => `(() => {
  const found = [];
  const want = ${JSON.stringify(texts.map((t) => t.toLowerCase()))};
  const all = document.querySelectorAll('button, a, [role=button], div, span, p, label, img, input[type=button], input[type=submit], input[type=checkbox]');
  for (const el of all) {
    const text = ((el.innerText || el.value || '') + '').trim().toLowerCase();
    const names = [text, (el.getAttribute('aria-label') || '').trim().toLowerCase(), (el.getAttribute('title') || '').trim().toLowerCase(), (el.getAttribute('alt') || '').trim().toLowerCase()];
    if (!names.some((n) => n && want.includes(n))) continue;
    const r = el.getBoundingClientRect();
    if (r.width < 4 || r.height < 4) continue;
    const st = getComputedStyle(el);
    if (st.visibility === 'hidden' || st.display === 'none' || +st.opacity === 0) continue;
    found.push(el);
  }
  return found[${index}] || null;
})()`;

function cpuTimes() {
  let idle = 0, total = 0;
  for (const c of os.cpus()) { for (const k of Object.keys(c.times)) total += c.times[k]; idle += c.times.idle; }
  return { idle, total };
}

async function portAnswers(port) {
  try { const a = await fetch(`http://127.0.0.1:${port}/json/version`, { signal: AbortSignal.timeout(1500) }); return a.ok; } catch (e) { return false; }
}

async function main() {
  const cfgFile = process.argv[2];
  if (!cfgFile) { console.log('usage: node measure.js CONFIG.json [key=value ...]'); process.exit(2); }
  const cfg = JSON.parse(fs.readFileSync(cfgFile, 'utf8'));
  // overrides: key=value (value read as JSON when it is JSON, else as text);
  // "query=a=1&b=2" is added to the url's query
  for (const arg of process.argv.slice(3)) {
    const i = arg.indexOf('=');
    if (i < 0) continue;
    const key = arg.slice(0, i), raw = arg.slice(i + 1);
    let value; try { value = JSON.parse(raw); } catch (e) { value = raw; }
    if (key === 'query') cfg.url += (cfg.url.includes('?') ? '&' : '?') + raw;
    else if (key === 'startTimeoutS') cfg.start = { ...cfg.start, timeoutS: value };
    else if (key === 'screencastMaxWidth') cfg.screencast = { ...(cfg.screencast || {}), maxWidth: value };
    else cfg[key] = value;
  }
  // resultsRoot (r15): results under results/rig/<resultsRoot>/, frames under work/<resultsRoot>/
  const root = cfg.resultsRoot || 'measure';
  const outDir = path.join(PROJECT, 'results', 'rig', root, cfg.product, cfg.run);
  const frameDir = path.join(PROJECT, 'work', root, cfg.product, cfg.run, 'frames');
  fs.rmSync(frameDir, { recursive: true, force: true });
  fs.mkdirSync(frameDir, { recursive: true });
  fs.mkdirSync(outDir, { recursive: true });
  const logFile = path.join(PROJECT, 'logs', `measure-${cfg.product}-${cfg.run}.log`);
  const note = (line) => {
    const d = new Date();
    const text = `${d.toLocaleDateString('en-CA')} ${d.toTimeString().slice(0, 8)} ${line}`;
    console.log(text); fs.appendFileSync(logFile, text + '\n');
  };
  const record = { config: cfg, startedAt: Date.now(), events: [], errors: [] };
  const ev = (what, extra = {}) => { const e = { what, at: Date.now(), ...extra }; record.events.push(e); note(`${what} ${JSON.stringify(extra).slice(0, 300)}`); };

  // free memory: wait while under 1.5 GB (never close other programs)
  for (let i = 0; ; i++) {
    const freeMb = Math.round(os.freemem() / 1048576);
    if (i === 0) record.freeMemMbAtStart = freeMb;
    if (freeMb >= 1500) { ev('free memory ok', { freeMb }); break; }
    ev('free memory low, waiting 20 s', { freeMb });
    if (i > 15) throw new Error('free memory stayed under 1.5 GB for 5 minutes');
    await sleep(20000);
  }
  // other agents' work on this laptop (r5: Chrome on 9335; r7: Chrome on 9337, heavy jobs
  // flagged by work/busy/r7-heavy.txt): any of them makes this run PROVISIONAL
  const others = async () => ({ r5Chrome9335: await portAnswers(9335), r7Chrome9337: await portAnswers(9337),
    r7Heavy: fs.existsSync(path.join(PROJECT, 'work', 'busy', 'r7-heavy.txt')) });
  record.othersAtStart = await others();
  record.otherAgentChromeAtStart = Object.values(record.othersAtStart).some(Boolean);

  const fakeVideo = path.join(PROJECT, 'results', 'rig', 'videos', cfg.video, `${cfg.video}.y4m`);
  const [width, height] = cfg.window || [1280, 860];
  const chrome = await cdp.launch({ name: cfg.profile, port: cfg.port, fakeVideo, width, height,
    extraArgs: ['--force-device-scale-factor=1', '--autoplay-policy=no-user-gesture-required'], freshProfile: true });
  ev('chrome started', { pid: chrome.proc.pid, port: cfg.port });

  // affinity (optional, e.g. "0xC00"): every process of this Chrome (browser, GPU, renderers,
  // utility) is held to these logical CPUs: a crude stand-in for a weak machine that, unlike
  // DevTools CPU throttling, also slows workers and the GPU process. New processes inherit it
  // from the browser process; it is applied again after the page opens and after the click.
  const profileDir = path.join(PROJECT, 'work', 'chrome-rig', cfg.profile);
  function applyAffinity(when) {
    if (!cfg.affinity) return;
    const mask = parseInt(cfg.affinity, 16);
    const ps = `$n=0; Get-CimInstance Win32_Process -Filter "Name='chrome.exe'" | Where-Object { $_.CommandLine -like '*${profileDir.replace(/'/g, "''")}*' } | ForEach-Object { try { (Get-Process -Id $_.ProcessId).ProcessorAffinity = ${mask}; $n++ } catch {} }; $n`;
    // asynchronous, so that the recording goes on while PowerShell starts
    return new Promise((resolve) => {
      require('child_process').execFile('powershell.exe', ['-NoProfile', '-Command', ps], { encoding: 'utf8', timeout: 30000 }, (e, out) => {
        if (e) record.errors.push(`affinity: ${e.message}`);
        else ev('affinity applied', { when, mask: cfg.affinity, processes: Number(String(out).trim()) });
        resolve();
      });
    });
  }
  await applyAffinity('after launch');
  const version = await (await fetch(`http://127.0.0.1:${cfg.port}/json/version`)).json();
  record.browserVersion = version.Browser;
  const ws = new WebSocket(version.webSocketDebuggerUrl);
  await new Promise((resolve, reject) => { ws.onopen = resolve; ws.onerror = () => reject(new Error('websocket')); });
  const client = new Client(ws);

  // ---------- per-session bookkeeping ----------
  const sessions = new Map();   // sessionId -> { targetInfo, parent, contexts: Map(frameId -> contextId) }
  const requests = new Map();   // sessionId|requestId -> record
  const wallOffsets = [];       // wallTime - monotonic timestamp
  const wsFrames = { count: 0, bytes: 0 };
  let screencastCount = 0;
  const framesLog = fs.createWriteStream(path.join(frameDir, '..', 'frames.jsonl'));
  let pageSession = null;
  let explicitTargetId = null;

  // Network presets by name: the figures of Chrome DevTools' throttling presets as I know
  // them (Fast 4G, Slow 4G, 3G); the values used are saved in run.json either way.
  const PRESETS = {
    fast4g: { name: 'Fast 4G', latencyMs: 165, downBps: 1012500, upBps: 168750 },
    slow4g: { name: 'Slow 4G', latencyMs: 562.5, downBps: 180000, upBps: 84375 },
    '3g': { name: '3G', latencyMs: 2000, downBps: 50000, upBps: 50000 },
  };
  if (typeof cfg.network === 'string') {
    if (!PRESETS[cfg.network]) throw new Error(`unknown network preset ${cfg.network}`);
    cfg.network = PRESETS[cfg.network];
  }
  const netConditions = cfg.network ? { offline: false, latency: cfg.network.latencyMs,
    downloadThroughput: cfg.network.downBps, uploadThroughput: cfg.network.upBps } : null;

  async function setup(sessionId, info) {
    const s = { targetInfo: info, contexts: new Map() };
    sessions.set(sessionId, s);
    const type = info.type;
    const tries = [];
    const t = (method, params) => client.send(method, params, sessionId).then(
      () => tries.push(`${method} ok`), (e) => tries.push(`${method} FAILED ${e.message}`));
    if (type === 'page' || type === 'iframe') {
      await t('Page.enable');
      await t('Page.addScriptToEvaluateOnNewDocument', { source: GUM_HOOK, runImmediately: true });
      await t('Page.addScriptToEvaluateOnNewDocument', { source: VIS_HOOK, runImmediately: true });
      await t('Runtime.enable');
      await t('DOM.enable');
    }
    await t('Network.enable', { maxTotalBufferSize: 1e6, maxResourceBufferSize: 1e5 });
    await t('Network.setCacheDisabled', { cacheDisabled: false });
    if (netConditions) await t('Network.emulateNetworkConditions', netConditions);
    if (cfg.cpu && cfg.cpu !== 1) await t('Emulation.setCPUThrottlingRate', { rate: cfg.cpu });
    await t('Target.setAutoAttach', { autoAttach: true, waitForDebuggerOnStart: true, flatten: true });
    await client.send('Runtime.runIfWaitingForDebugger', {}, sessionId).catch(() => {});
    ev('attached', { type, url: (info.url || '').replace(/apiKey=[^&]*/gi, 'apiKey=(removed)').slice(0, 160), steps: tries.filter((x) => x.includes('FAILED')) });
    s.setup = tries;
  }

  client.on((method, p, sessionId) => {
    if (method === 'Target.attachedToTarget') {
      // the event for our own Target.attachToTarget of the tab comes on the browser session: skip it
      if (sessions.has(p.sessionId) || (!sessionId && p.targetInfo.targetId === explicitTargetId)) return;
      setup(p.sessionId, p.targetInfo).catch((e) => record.errors.push(`setup: ${e.message}`));
      const s = sessions.get(p.sessionId); if (s) s.parent = sessionId;
      return;
    }
    if (method === 'Target.detachedFromTarget') { const s = sessions.get(p.sessionId); if (s) s.detachedAt = Date.now(); return; }
    if (method === 'Runtime.executionContextCreated') {
      const s = sessions.get(sessionId); const ctx = p.context;
      if (s && ctx.auxData && ctx.auxData.isDefault) s.contexts.set(ctx.auxData.frameId, ctx.id);
      return;
    }
    if (method === 'Runtime.executionContextsCleared') { const s = sessions.get(sessionId); if (s) s.contexts.clear(); return; }
    if (method === 'Network.requestWillBeSent') {
      if (p.wallTime) wallOffsets.push(p.wallTime - p.timestamp);
      const key = `${sessionId}|${p.requestId}`;
      const old = requests.get(key);
      requests.set(key, { url: p.request.url, type: p.type, start: p.timestamp, bytes: old ? old.bytes : 0, chunks: old ? old.chunks : 0, end: null, status: null, fromCache: false, failed: null });
      return;
    }
    if (method === 'Network.responseReceived') {
      const r = requests.get(`${sessionId}|${p.requestId}`);
      if (r) { r.status = p.response.status; r.mime = p.response.mimeType; r.fromCache = !!(p.response.fromDiskCache || p.response.fromServiceWorker || p.response.fromPrefetchCache); }
      return;
    }
    if (method === 'Network.dataReceived') {
      const r = requests.get(`${sessionId}|${p.requestId}`);
      if (r) { r.chunks += p.encodedDataLength || 0; r.lastData = p.timestamp; }
      return;
    }
    if (method === 'Network.loadingFinished') {
      const r = requests.get(`${sessionId}|${p.requestId}`);
      if (r) { r.bytes = p.encodedDataLength; r.end = p.timestamp; }
      return;
    }
    if (method === 'Network.loadingFailed') {
      const r = requests.get(`${sessionId}|${p.requestId}`);
      if (r) { r.failed = p.errorText; r.end = p.timestamp; }
      return;
    }
    if (method === 'Network.webSocketFrameReceived') { wsFrames.count += 1; wsFrames.bytes += (p.response.payloadData || '').length; return; }
    if (method === 'Page.screencastFrame' && sessionId === pageSession) {
      const i = screencastCount++;
      const file = `f_${String(i).padStart(5, '0')}.jpg`;
      client.send('Page.screencastFrameAck', { sessionId: p.sessionId }, pageSession).catch(() => {});
      fs.writeFile(path.join(frameDir, file), Buffer.from(p.data, 'base64'), () => {});
      const m = p.metadata;
      framesLog.write(JSON.stringify({ i, file, ts: m.timestamp, recvAt: Date.now(), dw: m.deviceWidth, dh: m.deviceHeight, offsetTop: m.offsetTop, psf: m.pageScaleFactor, sx: m.scrollOffsetX, sy: m.scrollOffsetY }) + '\n');
    }
  });

  // attach to the existing tab
  const targets = await client.send('Target.getTargets');
  const tab = targets.targetInfos.find((x) => x.type === 'page');
  explicitTargetId = tab.targetId;
  const attached = await client.send('Target.attachToTarget', { targetId: tab.targetId, flatten: true });
  pageSession = attached.sessionId;
  await setup(pageSession, tab);
  await client.send('Target.setDiscoverTargets', { discover: true }).catch(() => {});

  // CPU use of the whole machine, every second
  const cpuSamples = [];
  let lastCpu = cpuTimes();
  const cpuTimer = setInterval(() => {
    const now = cpuTimes();
    const busy = 1 - (now.idle - lastCpu.idle) / Math.max(1, now.total - lastCpu.total);
    cpuSamples.push([Date.now(), +(busy * 100).toFixed(1)]); lastCpu = now;
  }, 1000);
  // (r15) the window's state every second (normal, minimized, maximized, fullscreen); every
  // change is kept with its time, and the count of samples per state
  const windowState = { samples: 0, counts: {}, changes: [], errors: 0 };
  let lastState = null;
  const winTimer = setInterval(async () => {
    try {
      const w = await client.send('Browser.getWindowForTarget', { targetId: tab.targetId }, undefined, 2000);
      const st = (w.bounds && w.bounds.windowState) || 'unknown';
      windowState.samples += 1; windowState.counts[st] = (windowState.counts[st] || 0) + 1;
      if (st !== lastState) { windowState.changes.push([Date.now(), st]); lastState = st; }
    } catch (e) { windowState.errors += 1; }
  }, 1000);

  // ---------- open the page ----------
  const loaded = new Promise((resolve) => client.on((m, p, s) => { if (m === 'Page.loadEventFired' && s === pageSession) resolve(Date.now()); }));
  record.navAt = Date.now();
  ev('navigate', { url: cfg.url });
  await client.send('Page.navigate', { url: cfg.url }, pageSession);
  record.loadAt = await Promise.race([loaded, sleep(90000).then(() => null)]);
  ev('load event', { ms: record.loadAt ? record.loadAt - record.navAt : null });
  await applyAffinity('after load');

  // screencast from before the click, so that start-up is seen
  const sc = cfg.screencast || {};
  await client.send('Page.startScreencast', { format: 'jpeg', quality: sc.quality || 80, maxWidth: sc.maxWidth || 1280, maxHeight: sc.maxHeight || 1280, everyNthFrame: 1 }, pageSession);
  ev('screencast started');
  await sleep(cfg.waitAfterLoadMs || 3000);

  // ---------- find and click ----------
  async function absoluteBox(sessionId, objectId) {
    const box = await client.send('DOM.getBoxModel', { objectId }, sessionId);
    const q = box.model.content;
    let x = (q[0] + q[2] + q[4] + q[6]) / 4, y = (q[1] + q[3] + q[5] + q[7]) / 4;
    // a frame in another process: add where its owner element sits in the parent
    let s = sessionId;
    while (sessions.get(s) && sessions.get(s).parent && sessions.get(s).targetInfo.type === 'iframe') {
      const parent = sessions.get(s).parent;
      await client.send('DOM.getDocument', { depth: 0 }, parent).catch(() => {});
      const owner = await client.send('DOM.getFrameOwner', { frameId: sessions.get(s).targetInfo.targetId }, parent);
      const ob = await client.send('DOM.getBoxModel', { backendNodeId: owner.backendNodeId }, parent);
      x += ob.model.content[0]; y += ob.model.content[1];
      s = parent;
    }
    return { x, y };
  }
  async function findAndClick(spec, label) {
    const deadline = Date.now() + (spec.timeoutS || 60) * 1000;
    let where = null;
    if (spec.texts || spec.selector) {
      const expression = spec.selector
        ? `(() => [...document.querySelectorAll(${JSON.stringify(spec.selector)})].find((e) => { const r = e.getBoundingClientRect(); return r.width > 2 && r.height > 2; }) || null)()`
        : FINDER(spec.texts, spec.index || 0);
      while (!where && Date.now() < deadline) {
        for (const [sid, s] of sessions) {
          if (s.detachedAt) continue;
          for (const [frameId, contextId] of s.contexts) {
            try {
              const r = await client.send('Runtime.evaluate', { expression, contextId, returnByValue: false }, sid, 5000);
              if (r.result && r.result.objectId) {
                // bring it into view first (a button below the fold cannot be clicked); r15,
                // 12:38: only when it is not already fully in view, because scrolling Fittingbox's
                // visible "I agree" to the centre pushed its try-on picture 300 px up (eyes off screen)
                await client.send('Runtime.callFunctionOn', { objectId: r.result.objectId,
                  functionDeclaration: 'function () { const b = this.getBoundingClientRect(); if (b.top < 0 || b.left < 0 || b.bottom > innerHeight || b.right > innerWidth) this.scrollIntoView({ block: "center", inline: "center" }); }' }, sid).catch(() => {});
                await sleep(400);
                await client.send('DOM.getDocument', { depth: 0 }, sid).catch(() => {});
                where = await absoluteBox(sid, r.result.objectId);
                where.frame = frameId; where.target = s.targetInfo.type;
                break;
              }
            } catch (e) { /* context gone */ }
          }
          if (where) break;
        }
        if (!where) await sleep(500);
      }
    }
    if (!where && spec.x !== undefined) where = { x: spec.x, y: spec.y, fallback: true };
    if (!where) throw new Error(`${label}: button not found`);
    await client.send('Input.dispatchMouseEvent', { type: 'mouseMoved', x: where.x, y: where.y }, pageSession);
    const at = Date.now();
    await client.send('Input.dispatchMouseEvent', { type: 'mousePressed', x: where.x, y: where.y, button: 'left', clickCount: 1 }, pageSession);
    await client.send('Input.dispatchMouseEvent', { type: 'mouseReleased', x: where.x, y: where.y, button: 'left', clickCount: 1 }, pageSession);
    ev(`${label} clicked`, { x: Math.round(where.x), y: Math.round(where.y), target: where.target || 'coordinates', fallback: !!where.fallback });
    return { at, where };
  }

  for (const pre of cfg.preClicks || []) {
    try {
      await findAndClick(pre, 'pre-click');
    } catch (e) {
      if (!pre.optional) throw e;
      ev('optional pre-click not found', { texts: pre.texts });
    }
    await sleep(pre.waitMs || 1500);
  }
  const shotBefore = await client.send('Page.captureScreenshot', { format: 'png' }, pageSession);
  fs.writeFileSync(path.join(outDir, 'before_click.png'), Buffer.from(shotBefore.data, 'base64'));
  // startOnLoad: the page opens the camera by itself (no start button): times count from
  // the navigation instead of a click
  const click = cfg.startOnLoad ? { at: record.navAt, where: { onLoad: true } } : await findAndClick(cfg.start, 'start');
  if (cfg.startOnLoad) ev('no start button: times count from the navigation');
  // postClicks: clicks a user makes after the start before glasses can show (e.g. picking a
  // frame); times still count from the start click
  for (const post of cfg.postClicks || []) {
    try { await sleep(post.waitMs || 1000); await findAndClick(post, 'post-click'); } catch (e) { record.errors.push(`post-click: ${e.message}`); ev('post-click failed', { error: e.message }); }
  }
  record.clickAt = click.at; record.clickWhere = click.where;
  if (cfg.affinity) setTimeout(() => applyAffinity('5 s after click'), 5000);

  // ---------- wait for the page's camera, then add the reference strip ----------
  async function collectGum() {
    const out = [];
    for (const [sid, s] of sessions) {
      if (s.detachedAt) continue;
      for (const [frameId, contextId] of s.contexts) {
        try {
          const r = await client.send('Runtime.evaluate', { expression: 'window.__rigGum || null', contextId, returnByValue: true }, sid, 3000);
          if (r.result && r.result.value) for (const g of r.result.value) out.push({ ...g, target: s.targetInfo.type });
        } catch (e) { /* ignore */ }
      }
    }
    return out;
  }
  const endAt = click.at + (cfg.recordS || 40) * 1000;
  let refAdded = false;
  while (Date.now() < endAt) {
    if (cfg.reference && !refAdded) {
      const gum = await collectGum();
      const first = gum.filter((g) => g.resolvedAt).sort((a, b) => a.resolvedAt - b.resolvedAt)[0];
      if (first && Date.now() > first.resolvedAt + (cfg.referenceAfterGumMs || 3000)) {
        try {
          const r = await client.send('Runtime.evaluate', { expression: REFERENCE, awaitPromise: true, returnByValue: true }, pageSession, 15000);
          record.reference = r.result.value; refAdded = true; ev('reference strip added', r.result.value || {});
        } catch (e) { record.errors.push(`reference: ${e.message}`); refAdded = true; }
      }
    }
    await sleep(500);
  }

  // ---------- collect and close ----------
  await client.send('Page.stopScreencast', {}, pageSession).catch(() => {});
  ev('screencast stopped', { frames: screencastCount });
  const shotEnd = await client.send('Page.captureScreenshot', { format: 'png' }, pageSession).catch(() => null);
  if (shotEnd) fs.writeFileSync(path.join(outDir, 'end.png'), Buffer.from(shotEnd.data, 'base64'));
  record.gum = await collectGum();
  // the reference strip's samples and the control page's own log, from every frame
  record.pageLogs = [];
  for (const [sid, s] of sessions) {
    for (const [frameId, contextId] of s.contexts) {
      try {
        const r = await client.send('Runtime.evaluate', { expression: '({ simLog: window.simLog || null, rigRef: window.__rigRef || null, url: location.href })', contextId, returnByValue: true }, sid, 5000);
        const v = r.result.value;
        if (v && (v.simLog || v.rigRef)) record.pageLogs.push({ target: s.targetInfo.type, url: v.url.replace(/apiKey=[^&]*/gi, 'apiKey=(removed)'), simLog: v.simLog, rigRef: v.rigRef });
      } catch (e) { /* ignore */ }
    }
  }
  clearInterval(cpuTimer);
  clearInterval(winTimer);
  record.cpuSamples = cpuSamples;
  // (r15) visibility of every page and frame, and the window's state: any "hidden" or
  // "minimized" makes the run INVALID
  record.visibility = [];
  for (const [sid, s] of sessions) {
    for (const [frameId, contextId] of s.contexts) {
      try {
        const r = await client.send('Runtime.evaluate', { expression: '({ vis: window.__rigVis || null, now: document.visibilityState, url: location.href })', contextId, returnByValue: true }, sid, 5000);
        const v = r.result.value;
        if (v) record.visibility.push({ target: s.targetInfo.type, url: (v.url || '').replace(/apiKey=[^&]*/gi, 'apiKey=(removed)').slice(0, 160), initial: v.vis ? v.vis.initial : null, at: v.vis ? v.vis.at : null, changes: v.vis ? v.vis.changes : null, atEnd: v.now });
      } catch (e) { /* ignore */ }
    }
  }
  record.windowState = windowState;
  const everHidden = record.visibility.some((v) => v.initial === 'hidden' || v.atEnd === 'hidden' || (v.changes || []).some((c) => c[1] === 'hidden'));
  const everMinimized = Object.keys(windowState.counts).some((k) => k === 'minimized');
  record.validity = { everHidden, everMinimized, windowSamples: windowState.samples, valid: !everHidden && !everMinimized && windowState.samples > 0 };
  ev('validity', record.validity);
  record.othersAtEnd = await others();
  record.otherAgentChromeAtEnd = Object.values(record.othersAtEnd).some(Boolean);
  const offs = wallOffsets.slice().sort((a, b) => a - b);
  record.wallOffset = offs.length ? offs[Math.floor(offs.length / 2)] : null;
  record.requests = [...requests.values()].map((r) => ({ ...r, url: r.url.replace(/apiKey=[^&]*/gi, 'apiKey=(removed)').slice(0, 300),
    startEpochMs: record.wallOffset !== null ? Math.round((r.start + record.wallOffset) * 1000) : null,
    endEpochMs: record.wallOffset !== null && r.end ? Math.round((r.end + record.wallOffset) * 1000) : null }));
  record.wsFrames = wsFrames;
  record.sessions = [...sessions.values()].map((s) => ({ type: s.targetInfo.type, url: (s.targetInfo.url || '').replace(/apiKey=[^&]*/gi, 'apiKey=(removed)').slice(0, 200), setup: s.setup }));
  record.screencastFrames = screencastCount;
  record.frameDir = path.relative(PROJECT, frameDir);
  record.endedAt = Date.now();
  framesLog.end();
  await sleep(500);
  fs.writeFileSync(path.join(outDir, 'run.json'), JSON.stringify(record, null, 1));
  ev('saved', { file: path.relative(PROJECT, path.join(outDir, 'run.json')) });
  ws.close();
  await cdp.close(chrome);
  ev('chrome closed');
  process.exit(0);
}

main().catch((error) => { console.error('FAILED:', error.stack || error.message); process.exit(1); });
