// Small local web server for the hand-gesture glasses prototype (r17, 2026-12-11).
// Node's standard library only. Listens on 127.0.0.1 only (a browser allows the camera there).
//
// Usage:  node scripts\proto\serve.js [port]        (default 8792; the rig server uses 8791)
//
// Serves (GET, read only):
//   /                     -> redirect to /app/index.html
//   /app/...              scripts/proto/gesture-tryon/...           (the page)
//   /mp/...               work/downloads/mediapipe-tasks-vision-1.3.0/... (Google MediaPipe, Apache-2.0)
//   /models/face_landmarker.task  work/downloads/face-landmarker/face_landmarker.task (Apache-2.0)
//   /models/hand_landmarker.task  D:\personal project\NEXA\assets\models\hand_landmarker.task
//                         (the owner's NEXA project: read only, never changed)
//   /gl/vendor/...        three.js r160 where it already is: D:\personal project\NEXA-3\web\gl\vendor (read only)
//   /rigvideos/...        results/rig/videos/... (read only; for the still-frame check page)
// Writes (POST):
//   /save?path=<path under results/proto/gesture-tryon>   the request body to that file; any
//                         other path is refused. Used by test runs to save the page's own log.
//   /save?dir=preload&path=<path under results/proto/preload>   (r19, the shop page test)
// Log: logs/proto-server.log
'use strict';
const http = require('http');
const fs = require('fs');
const path = require('path');

const PROJECT = path.resolve(__dirname, '..', '..');
const RESULTS = path.join(PROJECT, 'results', 'proto', 'gesture-tryon');
const RESULTS_PRELOAD = path.join(PROJECT, 'results', 'proto', 'preload');   // r19
const RESULTS_WARMUP = path.join(PROJECT, 'results', 'proto', 'warmup');     // r20
const LOG_FILE = path.join(PROJECT, 'logs', 'proto-server.log');
const FILES = {
  '/models/face_landmarker.task': path.join(PROJECT, 'work', 'downloads', 'face-landmarker', 'face_landmarker.task'),
  '/models/hand_landmarker.task': 'D:\\personal project\\NEXA\\assets\\models\\hand_landmarker.task',
  // r20, way 3: parts of Google's face bundle (made by scripts/proto/make_small_face.py; nothing downloaded)
  '/models/face_detector.tflite': path.join(PROJECT, 'work', 'r20', 'face_detector.tflite'),
  '/models/face_landmarker_noblend.task': path.join(PROJECT, 'work', 'r20', 'face_landmarker_noblend.task'),
};
const ROUTES = [
  { prefix: '/app/', dir: path.join(__dirname, 'gesture-tryon'), cache: false },
  { prefix: '/mp/', dir: path.join(PROJECT, 'work', 'downloads', 'mediapipe-tasks-vision-1.3.0'), cache: true },
  { prefix: '/gl/vendor/', dir: 'D:\\personal project\\NEXA-3\\web\\gl\\vendor', cache: true },
  { prefix: '/rigvideos/', dir: path.join(PROJECT, 'results', 'rig', 'videos'), cache: false },   // read only: preview frames and truth for check-frames.html
];
const TYPES = {
  '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8',
  '.mjs': 'text/javascript; charset=utf-8', '.json': 'application/json', '.css': 'text/css',
  '.wasm': 'application/wasm', '.task': 'application/octet-stream', '.png': 'image/png',
  '.txt': 'text/plain; charset=utf-8', '.map': 'application/json', '.jpg': 'image/jpeg',
};

fs.mkdirSync(path.dirname(LOG_FILE), { recursive: true });
function log(line) {
  const d = new Date();
  const two = (n) => String(n).padStart(2, '0');
  const text = `${d.getFullYear()}-${two(d.getMonth() + 1)}-${two(d.getDate())} ` +
    `${two(d.getHours())}:${two(d.getMinutes())}:${two(d.getSeconds())} ${line}`;
  console.log(text);
  fs.appendFileSync(LOG_FILE, text + '\n');
}
function inside(parent, child) {
  const rel = path.relative(parent, child);
  return rel && !rel.startsWith('..') && !path.isAbsolute(rel);
}
function sendFile(res, file, cache) {
  fs.readFile(file, (error, data) => {
    if (error) { log(`404 ${file}`); res.writeHead(404); res.end('not found'); return; }
    res.writeHead(200, {
      'Content-Type': TYPES[path.extname(file).toLowerCase()] || 'application/octet-stream',
      'Cache-Control': cache ? 'max-age=86400' : 'no-store',
    });
    res.end(data);
  });
}

const server = http.createServer((req, res) => {
  const url = new URL(req.url, 'http://127.0.0.1');
  if (req.method === 'POST' && url.pathname === '/save') {
    // r19: dir=preload saves under results/proto/preload instead (the shop page test)
    // r20: dir=warmup saves under results/proto/warmup (the warm-up-without-freeze test)
    const dirP = url.searchParams.get('dir');
    const base = dirP === 'preload' ? RESULTS_PRELOAD : dirP === 'warmup' ? RESULTS_WARMUP : RESULTS;
    const target = path.resolve(base, url.searchParams.get('path') || '');
    if (!inside(base, target)) {
      log(`REFUSED save outside results/proto/gesture-tryon: ${url.searchParams.get('path')}`);
      res.writeHead(403); res.end('refused'); return;
    }
    const chunks = [];
    req.on('data', (c) => chunks.push(c));
    req.on('end', () => {
      try {
        fs.mkdirSync(path.dirname(target), { recursive: true });
        fs.writeFileSync(target, Buffer.concat(chunks));
        log(`saved ${path.relative(PROJECT, target)} (${Buffer.concat(chunks).length} bytes)`);
        res.writeHead(200); res.end('ok');
      } catch (error) {
        log(`ERROR saving ${target}: ${error.message}`);
        res.writeHead(500); res.end(error.message);
      }
    });
    return;
  }
  if (req.method !== 'GET' && req.method !== 'HEAD') { res.writeHead(405); res.end(); return; }
  if (url.pathname === '/' || url.pathname === '/app' || url.pathname === '/app/') {
    res.writeHead(302, { Location: '/app/index.html' }); res.end(); return;
  }
  if (FILES[url.pathname]) { sendFile(res, FILES[url.pathname], true); return; }
  const route = ROUTES.find((r) => url.pathname.startsWith(r.prefix));
  if (!route) { res.writeHead(404); res.end('not found'); return; }
  const file = path.resolve(route.dir, decodeURIComponent(url.pathname.slice(route.prefix.length)));
  if (!inside(route.dir, file)) { res.writeHead(403); res.end('refused'); return; }
  sendFile(res, file, route.cache);
});

const port = Number(process.argv[2] || 8792);
server.on('error', (error) => { log(`SERVER ERROR: ${error.message}`); process.exit(1); });
server.listen(port, '127.0.0.1', () => log(`prototype server on http://127.0.0.1:${port}/ (project ${PROJECT})`));
