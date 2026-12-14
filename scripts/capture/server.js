// Frame-capture tool: local web server. Node standard library only; listens on 127.0.0.1 only.
// Usage: node server.js [port]        (default 8795)
// GET  /                     the capture page (scripts/capture/web/index.html)
// GET  /web/...              files of the page
// GET  /res/<session>/<file> a saved photo, read back from the disk (the page shows these, so what
//                            you see on the right is what was really written)
// POST /save?session=S&name=N   writes the JPEG body to results/frame-capture/S/N
// POST /note?session=S          appends one JSON line to results/frame-capture/S/manifest.jsonl
// POST /discard?session=S&name=N moves a photo into results/frame-capture/S/discarded/ (retake)
// Everything is written inside results/frame-capture/ of this project; any other path is refused.
'use strict';
const http = require('http');
const fs = require('fs');
const path = require('path');

const PROJECT = path.resolve(__dirname, '..', '..');
const OUT = path.join(PROJECT, 'results', 'frame-capture');
const WEB = path.join(__dirname, 'web');
const LOG = path.join(PROJECT, 'logs', 'capture-server.log');
const PORT = Number(process.argv[2] || 8795);
const SESSION_RE = /^\d{8}-\d{6}$/;
const NAME_RE = /^\d{3}_[a-z0-9-]+\.jpg$/;
const TYPES = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8',
  '.css': 'text/css; charset=utf-8', '.jpg': 'image/jpeg', '.json': 'application/json' };

fs.mkdirSync(OUT, { recursive: true });
fs.mkdirSync(path.dirname(LOG), { recursive: true });
function log(s) { const line = `${new Date().toISOString()} ${s}`; console.log(line); fs.appendFileSync(LOG, line + '\n'); }
function inside(parent, child) { const r = path.relative(parent, child); return r && !r.startsWith('..') && !path.isAbsolute(r); }
function body(req, cb) { const c = []; req.on('data', (d) => c.push(d)); req.on('end', () => cb(Buffer.concat(c))); }
function send(res, code, text) { res.writeHead(code, { 'Content-Type': 'text/plain; charset=utf-8' }); res.end(text); }

let saved = 0;
http.createServer((req, res) => {
  const url = new URL(req.url, `http://127.0.0.1:${PORT}`);
  const session = url.searchParams.get('session') || '';
  const name = url.searchParams.get('name') || '';

  if (req.method === 'POST' && ['/save', '/note', '/discard'].includes(url.pathname)) {
    if (!SESSION_RE.test(session)) { log(`REFUSED bad session "${session}"`); send(res, 403, 'refused'); return; }
    const dir = path.join(OUT, session);
    if (!inside(OUT, dir)) { send(res, 403, 'refused'); return; }
    fs.mkdirSync(dir, { recursive: true });

    if (url.pathname === '/save') {
      if (!NAME_RE.test(name)) { log(`REFUSED bad name "${name}"`); send(res, 403, 'refused'); return; }
      body(req, (buf) => {
        if (buf.length < 1000 || buf[0] !== 0xff || buf[1] !== 0xd8) { log(`REFUSED not a JPEG (${buf.length} bytes)`); send(res, 400, 'not a jpeg'); return; }
        fs.writeFileSync(path.join(dir, name), buf);
        saved += 1;
        log(`saved ${session}/${name} ${buf.length} bytes (total this run ${saved})`);
        send(res, 200, 'ok');
      });
      return;
    }
    if (url.pathname === '/note') {
      body(req, (buf) => {
        let obj;
        try { obj = JSON.parse(buf.toString('utf8')); } catch (e) { send(res, 400, 'bad json'); return; }
        fs.appendFileSync(path.join(dir, 'manifest.jsonl'), JSON.stringify(obj) + '\n');
        send(res, 200, 'ok');
      });
      return;
    }
    if (url.pathname === '/discard') {
      if (!NAME_RE.test(name) || !fs.existsSync(path.join(dir, name))) { send(res, 404, 'not found'); return; }
      fs.mkdirSync(path.join(dir, 'discarded'), { recursive: true });
      fs.renameSync(path.join(dir, name), path.join(dir, 'discarded', name));
      fs.appendFileSync(path.join(dir, 'manifest.jsonl'), JSON.stringify({ time: new Date().toISOString(), discarded: name }) + '\n');
      log(`discarded ${session}/${name}`);
      send(res, 200, 'ok');
      return;
    }
  }

  if (req.method === 'GET') {
    let file = null;
    if (url.pathname === '/' || url.pathname === '/index.html') file = path.join(WEB, 'index.html');
    else if (url.pathname.startsWith('/web/')) file = path.resolve(WEB, decodeURIComponent(url.pathname.slice(5)));
    else if (url.pathname.startsWith('/res/')) file = path.resolve(OUT, decodeURIComponent(url.pathname.slice(5)));
    if (file && (file === path.join(WEB, 'index.html') || inside(WEB, file) || inside(OUT, file)) && fs.existsSync(file) && fs.statSync(file).isFile()) {
      res.writeHead(200, { 'Content-Type': TYPES[path.extname(file)] || 'application/octet-stream', 'Cache-Control': 'no-store' });
      fs.createReadStream(file).pipe(res);
      return;
    }
  }
  send(res, 404, 'not found');
}).listen(PORT, '127.0.0.1', () => log(`capture server on http://127.0.0.1:${PORT}/  saving into ${OUT}`));
