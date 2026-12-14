// Start a visible Chrome and drive it through the DevTools protocol. Node 22 standard
// library only (built-in fetch and WebSocket); nothing is installed.
//
//   const cdp = require('./cdp.js');
//   const chrome = await cdp.launch({ name: 'views', fakeVideo: 'path/to/file.y4m' });
//   const page = await cdp.openPage(chrome.port, 'http://127.0.0.1:8765/rig/camera.html');
//   await page.send('Page.captureScreenshot', { format: 'png' });
//   await cdp.close(chrome);
//
// Chrome's profile and its temporary folder go in work/chrome-rig/<name>/ inside the project.

'use strict';
const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');

const PROJECT = path.resolve(__dirname, '..', '..');
const RIG = 'http://127.0.0.1:8791';   // server.js
const CHROME = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function launch({ name, port = 9333, fakeVideo = null, url = 'about:blank',
  width = 1280, height = 900, extraArgs = [], freshProfile = true, keepRunning = false }) {
  const runDir = path.join(PROJECT, 'work', 'chrome-rig', name);
  const profile = path.join(runDir, 'profile');
  const tmp = path.join(runDir, 'tmp');
  if (freshProfile) fs.rmSync(profile, { recursive: true, force: true });
  fs.mkdirSync(profile, { recursive: true });
  fs.mkdirSync(tmp, { recursive: true });
  const args = [
    `--remote-debugging-port=${port}`,
    `--user-data-dir=${profile}`,
    '--no-first-run', '--no-default-browser-check',
    `--window-size=${width},${height}`, '--window-position=40,40',
    // Keep drawing at full speed when the window is behind another window.
    '--disable-background-timer-throttling', '--disable-renderer-backgrounding',
    '--disable-backgrounding-occluded-windows',
  ];
  if (fakeVideo) {
    args.push('--use-fake-device-for-media-stream', '--use-fake-ui-for-media-stream',
      `--use-file-for-fake-video-capture=${fakeVideo}`);
  }
  args.push(...extraArgs, url);
  const env = { ...process.env, TEMP: tmp, TMP: tmp };
  // keepRunning: Chrome stays open after this program ends (for step-by-step sessions).
  const proc = spawn(CHROME, args, { env, stdio: 'ignore', detached: keepRunning });
  if (keepRunning) proc.unref();
  const started = Date.now();
  for (;;) {
    try {
      const answer = await fetch(`http://127.0.0.1:${port}/json/version`);
      if (answer.ok) break;
    } catch (error) { /* not up yet */ }
    if (Date.now() - started > 20000) throw new Error('Chrome did not open its debugging port in 20 s');
    await sleep(250);
  }
  return { proc, port, runDir, args, launchedAt: started };
}

class Session {
  constructor(ws) {
    this.ws = ws; this.nextId = 1; this.pending = new Map(); this.listeners = new Map();
    ws.onmessage = (event) => {
      const message = JSON.parse(event.data);
      if (message.id && this.pending.has(message.id)) {
        const { resolve, reject, method } = this.pending.get(message.id);
        this.pending.delete(message.id);
        if (message.error) reject(new Error(`${method}: ${message.error.message}`));
        else resolve(message.result);
      } else if (message.method) {
        for (const cb of this.listeners.get(message.method) || []) cb(message.params);
      }
    };
  }
  send(method, params = {}, timeoutMs = 120000) {
    const id = this.nextId++;
    return new Promise((resolve, reject) => {
      const timer = setTimeout(() => {
        this.pending.delete(id); reject(new Error(`${method}: no answer in ${timeoutMs} ms`));
      }, timeoutMs);
      this.pending.set(id, {
        method,
        resolve: (v) => { clearTimeout(timer); resolve(v); },
        reject: (e) => { clearTimeout(timer); reject(e); },
      });
      this.ws.send(JSON.stringify({ id, method, params }));
    });
  }
  on(method, cb) {
    if (!this.listeners.has(method)) this.listeners.set(method, []);
    this.listeners.get(method).push(cb);
  }
  // Evaluate an expression in the page; awaits promises; returns the value.
  async eval(expression, timeoutMs = 120000) {
    const result = await this.send('Runtime.evaluate',
      { expression, awaitPromise: true, returnByValue: true }, timeoutMs);
    if (result.exceptionDetails) {
      const text = result.exceptionDetails.exception?.description || result.exceptionDetails.text;
      throw new Error(`page error: ${text}`);
    }
    return result.result.value;
  }
  async screenshot(file, params = {}) {
    const shot = await this.send('Page.captureScreenshot', { format: 'png', ...params });
    fs.mkdirSync(path.dirname(file), { recursive: true });
    fs.writeFileSync(file, Buffer.from(shot.data, 'base64'));
    return file;
  }
  close() { try { this.ws.close(); } catch (error) { /* already closed */ } }
}

async function connect(wsUrl) {
  const ws = new WebSocket(wsUrl);
  await new Promise((resolve, reject) => {
    ws.onopen = resolve;
    ws.onerror = (e) => reject(new Error(`WebSocket error: ${e.message || 'connect failed'}`));
  });
  return new Session(ws);
}

// Attach to the first ordinary page tab and, if url is given, open that url in it.
async function openPage(port, url = null) {
  const list = await (await fetch(`http://127.0.0.1:${port}/json/list`)).json();
  const tab = list.find((t) => t.type === 'page');
  if (!tab) throw new Error('no page tab found');
  const page = await connect(tab.webSocketDebuggerUrl);
  await page.send('Page.enable');
  await page.send('Runtime.enable');
  if (url) await navigate(page, url);
  return page;
}

async function navigate(page, url, timeoutMs = 60000) {
  const loaded = new Promise((resolve) => page.on('Page.loadEventFired', resolve));
  await page.send('Page.navigate', { url });
  await Promise.race([loaded, sleep(timeoutMs)]);
}

async function close(chrome) {
  try {
    const version = await (await fetch(`http://127.0.0.1:${chrome.port}/json/version`)).json();
    const browser = await connect(version.webSocketDebuggerUrl);
    await browser.send('Browser.close').catch(() => {});
    browser.close();
  } catch (error) { /* already gone */ }
  for (let i = 0; i < 40 && chrome.proc.exitCode === null; i++) await sleep(250);
  if (chrome.proc.exitCode === null) chrome.proc.kill();
}

module.exports = { launch, openPage, navigate, connect, close, sleep, PROJECT, RIG };
