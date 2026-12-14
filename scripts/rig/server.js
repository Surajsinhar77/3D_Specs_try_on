// Local web server for the try-on test rig. Node's standard library only.
//
// Usage:  node server.js [port]        (default port 8791; listens on 127.0.0.1 only)
//         (8765 is taken on this PC by another program, watchdog-agent.exe)
//
// What it serves (all GET):
//   /rig/...    the rig's own pages:            scripts/rig/web/...
//   /model/...  the head scan files:            work/downloads/leeperrysmith/...
//   /hand/...   the hand model (r15):           work/downloads/webxr-generic-hand/...
//   /gl/...     three.js r160, used where it already is on this PC, read only:
//               D:\personal project\NEXA-3\web\gl\vendor\... and \utils\... (nothing else there)
//   /results/.. rendered output:                results/rig/...
// What it writes (POST):
//   /save?path=<path under results/rig>   writes the request body to that file. A path
//               that leaves results/rig is refused. Nothing is written anywhere else.
//   /stream/start?path=<x.y4m under results/rig>&w=640&h=480&fps=30
//               starts ffmpeg (used where it is, in windows-retail-app) reading raw RGBA
//               frames and writing x.y4m plus a preview x.mp4 beside it;
//   /stream/frame   body = one raw RGBA frame (w*h*4 bytes), piped to ffmpeg;
//   /stream/end     closes ffmpeg's input, waits for it, answers with its exit code.
//               ffmpeg's messages go to logs/ffmpeg-<name>.log.
// It prints one line per 100 files saved and every error, and keeps a log in
// logs/rig-server.log.

'use strict';
const http = require('http');
const fs = require('fs');
const path = require('path');

const PROJECT = path.resolve(__dirname, '..', '..');
const RESULTS = path.join(PROJECT, 'results', 'rig');
const LOG_FILE = path.join(PROJECT, 'logs', 'rig-server.log');
const ROUTES = [
  { prefix: '/rig/', dir: path.join(__dirname, 'web') },
  { prefix: '/model/', dir: path.join(PROJECT, 'work', 'downloads', 'leeperrysmith') },
  { prefix: '/hand/', dir: path.join(PROJECT, 'work', 'downloads', 'webxr-generic-hand') },   // r15
  { prefix: '/gl/vendor/', dir: 'D:\\personal project\\NEXA-3\\web\\gl\\vendor' },
  { prefix: '/gl/utils/', dir: 'D:\\personal project\\NEXA-3\\web\\gl\\utils' },
  { prefix: '/results/', dir: RESULTS },
];
const TYPES = {
  '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8',
  '.json': 'application/json', '.csv': 'text/csv', '.txt': 'text/plain; charset=utf-8',
  '.glb': 'model/gltf-binary', '.jpg': 'image/jpeg', '.png': 'image/png',
  '.y4m': 'application/octet-stream', '.mp4': 'video/mp4', '.webm': 'video/webm',
};

fs.mkdirSync(path.dirname(LOG_FILE), { recursive: true });
function log(line) {
  const d = new Date();
  const two = (n) => String(n).padStart(2, '0');
  const stamp = `${d.getFullYear()}-${two(d.getMonth() + 1)}-${two(d.getDate())} ` +
    `${two(d.getHours())}:${two(d.getMinutes())}:${two(d.getSeconds())}`;   // local time
  const text = `${stamp} ${line}`;
  console.log(text);
  fs.appendFileSync(LOG_FILE, text + '\n');
}

function inside(parent, child) {
  const rel = path.relative(parent, child);
  return rel && !rel.startsWith('..') && !path.isAbsolute(rel);
}

const FFMPEG = 'C:\\Users\\Lenovo\\Documents\\windows-retail-app\\builds\\x64\\release\\src\\ffmpeg.exe';
const { spawn } = require('child_process');
let stream = null;   // { proc, frames, frameBytes, path, logFile, done }

function readBody(req) {
  return new Promise((resolve, reject) => {
    const chunks = [];
    req.on('data', (c) => chunks.push(c));
    req.on('end', () => resolve(Buffer.concat(chunks)));
    req.on('error', reject);
  });
}

async function handleStream(url, req, res) {
  const action = url.pathname.slice('/stream/'.length);
  if (action === 'start') {
    if (stream) { res.writeHead(409); res.end('a stream is already open'); return; }
    const target = path.resolve(RESULTS, url.searchParams.get('path') || '');
    if (!inside(RESULTS, target) || !target.endsWith('.y4m')) {
      log(`REFUSED stream target: ${url.searchParams.get('path')}`);
      res.writeHead(403); res.end('refused'); return;
    }
    const w = Number(url.searchParams.get('w')); const h = Number(url.searchParams.get('h'));
    const fps = Number(url.searchParams.get('fps') || 30);
    fs.mkdirSync(path.dirname(target), { recursive: true });
    const name = path.basename(target, '.y4m');
    const logFile = path.join(PROJECT, 'logs', `ffmpeg-${name}.log`);
    const tmp = path.join(PROJECT, 'work', 'chrome-rig', 'ffmpeg-tmp');
    fs.mkdirSync(tmp, { recursive: true });
    const args = ['-hide_banner', '-loglevel', 'warning', '-y',
      '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', `${w}x${h}`, '-r', String(fps), '-i', '-',
      '-pix_fmt', 'yuv420p', '-f', 'yuv4mpegpipe', target,
      '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p',
      target.replace(/\.y4m$/, '.mp4')];
    const proc = spawn(FFMPEG, args, { env: { ...process.env, TEMP: tmp, TMP: tmp } });
    const logStream = fs.createWriteStream(logFile);
    logStream.write(`ffmpeg ${args.join(' ')}\n`);
    proc.stderr.pipe(logStream);
    const done = new Promise((resolve) => proc.on('close', (code) => resolve(code)));
    stream = { proc, frames: 0, frameBytes: w * h * 4, path: target, logFile, done };
    log(`stream start: ${path.relative(PROJECT, target)} (${w}x${h} at ${fps} fps)`);
    res.writeHead(200); res.end('ok'); return;
  }
  if (!stream) { res.writeHead(409); res.end('no stream open'); return; }
  if (action === 'frame') {
    const body = await readBody(req);
    if (body.length !== stream.frameBytes) {
      res.writeHead(400); res.end(`frame has ${body.length} bytes, expected ${stream.frameBytes}`); return;
    }
    stream.proc.stdin.write(body, () => {
      stream.frames += 1;
      if (stream.frames % 150 === 0) log(`stream ${path.basename(stream.path)}: ${stream.frames} frames`);
      res.writeHead(200); res.end(String(stream.frames));
    });
    return;
  }
  if (action === 'end') {
    const current = stream;
    current.proc.stdin.end();
    const code = await current.done;
    stream = null;
    const size = fs.existsSync(current.path) ? fs.statSync(current.path).size : 0;
    log(`stream end: ${path.basename(current.path)}: ${current.frames} frames, ffmpeg exit ${code}, ${size} bytes`);
    res.writeHead(200, { 'Content-Type': 'application/json' });
    res.end(JSON.stringify({ frames: current.frames, exitCode: code, bytes: size }));
    return;
  }
  res.writeHead(404); res.end('unknown stream action');
}

let saved = 0;
const server = http.createServer((req, res) => {
  const url = new URL(req.url, 'http://127.0.0.1');
  if (req.method === 'POST' && url.pathname.startsWith('/stream/')) {
    handleStream(url, req, res).catch((error) => {
      log(`ERROR stream: ${error.message}`);
      res.writeHead(500); res.end(error.message);
    });
    return;
  }
  if (req.method === 'POST' && url.pathname === '/save') {
    const target = path.resolve(RESULTS, url.searchParams.get('path') || '');
    if (!inside(RESULTS, target)) {
      log(`REFUSED save outside results/rig: ${url.searchParams.get('path')}`);
      res.writeHead(403); res.end('refused'); return;
    }
    const chunks = [];
    req.on('data', (c) => chunks.push(c));
    req.on('end', () => {
      try {
        fs.mkdirSync(path.dirname(target), { recursive: true });
        fs.writeFileSync(target, Buffer.concat(chunks));
        saved += 1;
        if (saved % 100 === 0 || !target.endsWith('.png')) {
          log(`saved ${saved} files; last: ${path.relative(PROJECT, target)}`);
        }
        res.writeHead(200, { 'Content-Type': 'text/plain' }); res.end('ok');
      } catch (error) {
        log(`ERROR saving ${target}: ${error.message}`);
        res.writeHead(500); res.end(error.message);
      }
    });
    return;
  }
  if (req.method !== 'GET') { res.writeHead(405); res.end(); return; }
  const route = ROUTES.find((r) => url.pathname.startsWith(r.prefix));
  if (!route) { res.writeHead(404); res.end('not found'); return; }
  const file = path.resolve(route.dir, decodeURIComponent(url.pathname.slice(route.prefix.length)));
  if (!inside(route.dir, file)) { res.writeHead(403); res.end('refused'); return; }
  fs.readFile(file, (error, data) => {
    if (error) {
      log(`404 ${url.pathname}`);
      res.writeHead(404); res.end('not found'); return;
    }
    res.writeHead(200, {
      'Content-Type': TYPES[path.extname(file).toLowerCase()] || 'application/octet-stream',
      'Cache-Control': 'no-store',
    });
    res.end(data);
  });
});

const port = Number(process.argv[2] || 8791);
server.on('error', (error) => { log(`SERVER ERROR: ${error.message}`); process.exit(1); });
server.listen(port, '127.0.0.1', () => log(`rig server on http://127.0.0.1:${port}/ (project ${PROJECT})`));
