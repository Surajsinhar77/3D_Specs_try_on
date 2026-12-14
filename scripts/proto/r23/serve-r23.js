// r23 (2026-12-13): a COPY of scripts/proto/serve.js (r17 to r20), for the tests of agent r23.
// Node's standard library only. Listens on 127.0.0.1 only (a browser allows the camera there).
//
// Usage:  node scripts\proto\r23\serve-r23.js [--port=8793] [--compress]
//
// Serves (GET, read only):
//   /app/...              scripts/proto/gesture-tryon/...  the ORIGINAL page (r20's code, unchanged; reference case)
//   /r23/...              scripts/proto/r23/page/...       r23's copy with the new options (nohand, warmlate, pipe, frame)
//   /mp/...               work/downloads/mediapipe-tasks-vision-1.3.0/... (Google MediaPipe, Apache-2.0)
//   /models/face_landmarker.task  work/downloads/face-landmarker/face_landmarker.task (Apache-2.0)
//   /models/hand_landmarker.task  D:\personal project\NEXA\assets\models\hand_landmarker.task (read only)
//   /gl/vendor/...        three.js r160 files where they already are: D:\personal project\NEXA-3\web\gl\vendor (read only)
//   /gl/utils/...         D:\personal project\NEXA-3\web\gl\utils (read only; GLTFLoader.js imports ../utils/BufferGeometryUtils.js)
//   /frames/frame.glb     results/realframe/build_v8/frame.glb (r22's real frame copy, 240,900 bytes; read only)
// Compression (--compress): like a web host, each file is sent compressed when the browser's
// Accept-Encoding offers it: brotli (quality 11) if offered, else gzip (level 9); only when that
// saves at least 5%; the compressed copies are made once at start (as a build step would), never
// during a run. Without --compress every file is sent as it is (as serve.js did for r19 and r20).
// Writes (POST): /save?path=<RUN>/shop-log.json -> results/proto/r23/<RUN>/shop-log.json (any dir= is
//   ignored: every record of the r23 tests goes to results/proto/r23).
// Counts (GET): /__sent -> JSON list of every file sent since the last /__sent?reset=1 (path, encoding,
//   bytes unpacked, bytes of the body sent, the browser's Accept-Encoding, time).
// Log: logs/r23-server.log
'use strict';
const http = require('http');
const fs = require('fs');
const path = require('path');
const zlib = require('zlib');

const PROJECT = path.resolve(__dirname, '..', '..', '..');
const RESULTS = path.join(PROJECT, 'results', 'proto', 'r23');
const LOG_FILE = path.join(PROJECT, 'logs', 'r23-server.log');
const args = Object.fromEntries(process.argv.slice(2).map((a) => { const i = a.indexOf('='); return i < 0 ? [a.replace(/^--/, ''), true] : [a.slice(0, i).replace(/^--/, ''), a.slice(i + 1)]; }));
const PORT = Number(args.port || 8793);
const COMPRESS = !!args.compress;
const FILES = {
  '/models/face_landmarker.task': path.join(PROJECT, 'work', 'downloads', 'face-landmarker', 'face_landmarker.task'),
  '/models/hand_landmarker.task': 'D:\\personal project\\NEXA\\assets\\models\\hand_landmarker.task',
  '/frames/frame.glb': path.join(PROJECT, 'results', 'realframe', 'build_v8', 'frame.glb'),
};
const ROUTES = [
  { prefix: '/app/', dir: path.join(PROJECT, 'scripts', 'proto', 'gesture-tryon'), cache: false },
  { prefix: '/r23/', dir: path.join(__dirname, 'page'), cache: false },
  { prefix: '/mp/', dir: path.join(PROJECT, 'work', 'downloads', 'mediapipe-tasks-vision-1.3.0'), cache: true },
  { prefix: '/gl/vendor/', dir: 'D:\\personal project\\NEXA-3\\web\\gl\\vendor', cache: true },
  { prefix: '/gl/utils/', dir: 'D:\\personal project\\NEXA-3\\web\\gl\\utils', cache: true },
];
const TYPES = {
  '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8',
  '.mjs': 'text/javascript; charset=utf-8', '.json': 'application/json', '.css': 'text/css',
  '.wasm': 'application/wasm', '.task': 'application/octet-stream', '.png': 'image/png',
  '.txt': 'text/plain; charset=utf-8', '.map': 'application/json', '.jpg': 'image/jpeg',
  '.glb': 'model/gltf-binary',
};
const NO_COMPRESS = new Set(['.jpg', '.png']);   // already compressed pictures: hosts do not compress them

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

// the compressed copies, made once at start (only with --compress)
const PACKED = new Map();   // file -> { raw, br, gzip }
function pack(file) {
  // made again when the file changed on disk (02:40 fix: a page file edited after the server's start
  // was still sent in its old form from this cache)
  const mtime = fs.statSync(file).mtimeMs;
  if (PACKED.has(file) && PACKED.get(file).mtime === mtime) return PACKED.get(file);
  const raw = fs.readFileSync(file);
  const ext = path.extname(file).toLowerCase();
  const entry = { raw, br: null, gzip: null, mtime };
  if (!NO_COMPRESS.has(ext)) {
    const br = zlib.brotliCompressSync(raw, { params: { [zlib.constants.BROTLI_PARAM_QUALITY]: 11, [zlib.constants.BROTLI_PARAM_SIZE_HINT]: raw.length } });
    const gz = zlib.gzipSync(raw, { level: 9 });
    if (br.length <= 0.95 * raw.length) entry.br = br;
    if (gz.length <= 0.95 * raw.length) entry.gzip = gz;
  }
  PACKED.set(file, entry);
  return entry;
}
function allFiles() {
  const out = Object.values(FILES);
  const walk = (dir) => { for (const n of fs.readdirSync(dir)) { const f = path.join(dir, n); if (fs.statSync(f).isDirectory()) walk(f); else out.push(f); } };
  for (const r of ROUTES) walk(r.dir);
  return out;
}

let SENT = [];
function sendFile(req, res, file, cache, urlPath) {
  let entry;
  try { entry = COMPRESS ? pack(file) : { raw: fs.readFileSync(file) }; } catch (error) { log(`404 ${file}`); res.writeHead(404); res.end('not found'); return; }
  const ae = String(req.headers['accept-encoding'] || '');
  let enc = null, body = entry.raw;
  if (COMPRESS && entry.br && /\bbr\b/.test(ae)) { enc = 'br'; body = entry.br; }
  else if (COMPRESS && entry.gzip && /\bgzip\b/.test(ae)) { enc = 'gzip'; body = entry.gzip; }
  const headers = {
    'Content-Type': TYPES[path.extname(file).toLowerCase()] || 'application/octet-stream',
    'Cache-Control': cache ? 'max-age=86400' : 'no-store',
    'Content-Length': body.length,
  };
  if (COMPRESS) headers.Vary = 'Accept-Encoding';
  if (enc) headers['Content-Encoding'] = enc;
  res.writeHead(200, headers);
  res.end(req.method === 'HEAD' ? undefined : body);
  SENT.push({ path: urlPath, enc, raw: entry.raw.length, sent: req.method === 'HEAD' ? 0 : body.length, ae, at: Date.now() });
}

const server = http.createServer((req, res) => {
  const url = new URL(req.url, 'http://127.0.0.1');
  if (req.method === 'POST' && url.pathname === '/save') {
    const target = path.resolve(RESULTS, url.searchParams.get('path') || '');
    if (!inside(RESULTS, target)) {
      log(`REFUSED save outside results/proto/r23: ${url.searchParams.get('path')}`);
      res.writeHead(403); res.end('refused'); return;
    }
    const chunks = [];
    req.on('data', (c) => chunks.push(c));
    req.on('end', () => {
      try {
        fs.mkdirSync(path.dirname(target), { recursive: true });
        const buf = Buffer.concat(chunks);
        fs.writeFileSync(target, buf);
        log(`saved ${path.relative(PROJECT, target)} (${buf.length} bytes)`);
        res.writeHead(200); res.end('ok');
      } catch (error) {
        log(`ERROR saving ${target}: ${error.message}`);
        res.writeHead(500); res.end(error.message);
      }
    });
    return;
  }
  if (req.method === 'GET' && url.pathname === '/__sent') {
    const body = JSON.stringify({ compress: COMPRESS, sent: SENT });
    if (url.searchParams.get('reset') === '1') SENT = [];
    res.writeHead(200, { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' }); res.end(body); return;
  }
  if (req.method !== 'GET' && req.method !== 'HEAD') { res.writeHead(405); res.end(); return; }
  if (FILES[url.pathname]) { sendFile(req, res, FILES[url.pathname], true, url.pathname); return; }
  const route = ROUTES.find((r) => url.pathname.startsWith(r.prefix));
  if (!route) { res.writeHead(404); res.end('not found'); return; }
  const file = path.resolve(route.dir, decodeURIComponent(url.pathname.slice(route.prefix.length)));
  if (!inside(route.dir, file)) { res.writeHead(403); res.end('refused'); return; }
  sendFile(req, res, file, route.cache, url.pathname);
});

server.on('error', (error) => { log(`SERVER ERROR: ${error.message}`); process.exit(1); });
if (COMPRESS) {
  const t0 = Date.now();
  let raw = 0, br = 0, gz = 0;
  for (const f of allFiles()) {
    if (!/\.(js|mjs|wasm|task|glb|html|json)$/i.test(f)) continue;
    const e = pack(f); raw += e.raw.length; br += (e.br || e.raw).length; gz += (e.gzip || e.raw).length;
  }
  log(`compressed copies made in ${Date.now() - t0} ms: ${PACKED.size} files, ${raw} bytes unpacked, ${br} brotli, ${gz} gzip`);
}
server.listen(PORT, '127.0.0.1', () => log(`r23 server on http://127.0.0.1:${PORT}/ (compress ${COMPRESS}; project ${PROJECT})`));
