// r22 copy of r21's server.js: serves r21's render page (read only) and results/realframe; saves only under results/realframe.
// Usage: node server.js [port]     (default 8793; 127.0.0.1 only)
// GET  /web/...  scripts/frame3d/web/...  (render page, three.js r160 copied from NEXA-3, MIT)
//      /res/...  results/frame3d/...       (ground truth and reconstructed .glb files)
//      /dl/...   work/downloads/...        (downloaded models, e.g. SunglassesKhronos)
// POST /save?path=<path under results/frame3d>  writes the body there; anything else refused.
'use strict';
const http = require('http');
const fs = require('fs');
const path = require('path');

const PROJECT = path.resolve(__dirname, '..', '..');
const RESULTS = path.join(PROJECT, 'results', 'realframe');
const ROUTES = [
  { prefix: '/web/', dir: path.join(__dirname, '..', 'frame3d', 'web') },
  { prefix: '/utils/', dir: path.join(__dirname, '..', 'frame3d', 'web', 'utils') },
  { prefix: '/res/', dir: RESULTS },
  { prefix: '/dl/', dir: path.join(PROJECT, 'work', 'downloads') },
];
const TYPES = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8',
  '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png', '.jpg': 'image/jpeg' };
const LOG = path.join(PROJECT, 'logs', 'realframe-server.log');
function log(s) { const line = `${new Date().toISOString()} ${s}`; console.log(line); fs.appendFileSync(LOG, line + '\n'); }
function inside(parent, child) { const r = path.relative(parent, child); return r && !r.startsWith('..') && !path.isAbsolute(r); }

let saved = 0;
http.createServer((req, res) => {
  const url = new URL(req.url, 'http://127.0.0.1');
  if (req.method === 'POST' && url.pathname === '/save') {
    const target = path.resolve(RESULTS, url.searchParams.get('path') || '');
    if (!inside(RESULTS, target)) { log(`REFUSED ${url.searchParams.get('path')}`); res.writeHead(403); res.end('refused'); return; }
    const chunks = [];
    req.on('data', (c) => chunks.push(c));
    req.on('end', () => {
      fs.mkdirSync(path.dirname(target), { recursive: true });
      fs.writeFileSync(target, Buffer.concat(chunks));
      saved += 1;
      if (saved % 50 === 0) log(`saved ${saved} files`);
      res.writeHead(200); res.end('ok');
    });
    return;
  }
  if (req.method === 'POST' && url.pathname === '/log') {
    const chunks = [];
    req.on('data', (c) => chunks.push(c));
    req.on('end', () => { log(`page: ${Buffer.concat(chunks).toString().slice(0, 500)}`); res.writeHead(200); res.end('ok'); });
    return;
  }
  for (const r of ROUTES) {
    if (url.pathname.startsWith(r.prefix)) {
      const file = path.resolve(r.dir, decodeURIComponent(url.pathname.slice(r.prefix.length)));
      if (!inside(r.dir, file) || !fs.existsSync(file)) { res.writeHead(404); res.end('not found'); return; }
      res.writeHead(200, { 'Content-Type': TYPES[path.extname(file)] || 'application/octet-stream', 'Cache-Control': 'no-store' });
      fs.createReadStream(file).pipe(res);
      return;
    }
  }
  res.writeHead(404); res.end('not found');
}).listen(Number(process.argv[2] || 8793), '127.0.0.1', () => log(`realframe server on ${process.argv[2] || 8793}`));

