// r23 (2026-12-13): the size of each try-on file of test 2 (version 1: face only, the real frame)
// unpacked, as brotli (quality 11, as serve-r23.js --compress sends it) and as gzip (level 9, what a
// host that only gzips would send). Writes results/proto/r23/sizes-t2.json and prints the totals.
// Usage: node scripts\proto\r23\sizes.js
'use strict';
const fs = require('fs');
const path = require('path');
const zlib = require('zlib');

const PROJECT = path.resolve(__dirname, '..', '..', '..');
const FILES = {
  '/mp/wasm/vision_wasm_internal.wasm': path.join(PROJECT, 'work', 'downloads', 'mediapipe-tasks-vision-1.3.0', 'wasm', 'vision_wasm_internal.wasm'),
  '/models/face_landmarker.task': path.join(PROJECT, 'work', 'downloads', 'face-landmarker', 'face_landmarker.task'),
  '/gl/vendor/three.module.min.js': 'D:\\personal project\\NEXA-3\\web\\gl\\vendor\\three.module.min.js',
  '/mp/wasm/vision_wasm_internal.js': path.join(PROJECT, 'work', 'downloads', 'mediapipe-tasks-vision-1.3.0', 'wasm', 'vision_wasm_internal.js'),
  '/mp/vision_bundle.mjs': path.join(PROJECT, 'work', 'downloads', 'mediapipe-tasks-vision-1.3.0', 'vision_bundle.mjs'),
  '/frames/frame.glb': path.join(PROJECT, 'results', 'realframe', 'build_v8', 'frame.glb'),
  '/gl/vendor/GLTFLoader.js': 'D:\\personal project\\NEXA-3\\web\\gl\\vendor\\GLTFLoader.js',
  '/gl/utils/BufferGeometryUtils.js': 'D:\\personal project\\NEXA-3\\web\\gl\\utils\\BufferGeometryUtils.js',
  '/r23/app.js': path.join(__dirname, 'page', 'app.js'),
  '/r23/gesture.js': path.join(__dirname, 'page', 'gesture.js'),
  '/r23/glasses.js': path.join(__dirname, 'page', 'glasses.js'),
  '/r23/pinch.js': path.join(__dirname, 'page', 'pinch.js'),
  '/r23/tracker-worker.js': path.join(__dirname, 'page', 'tracker-worker.js'),
};
const rows = [];
const tot = { raw: 0, br: 0, gzip: 0 };
for (const [name, file] of Object.entries(FILES)) {
  const raw = fs.readFileSync(file);
  const br = zlib.brotliCompressSync(raw, { params: { [zlib.constants.BROTLI_PARAM_QUALITY]: 11, [zlib.constants.BROTLI_PARAM_SIZE_HINT]: raw.length } }).length;
  const gz = zlib.gzipSync(raw, { level: 9 }).length;
  rows.push({ name, raw: raw.length, br, gzip: gz });
  tot.raw += raw.length; tot.br += br; tot.gzip += gz;
}
const out = { made: new Date().toISOString(), note: 'brotli 11 and gzip 9 of each file; the server sends a compressed copy only if it saves 5% or more', files: rows, total: tot };
fs.writeFileSync(path.join(PROJECT, 'results', 'proto', 'r23', 'sizes-t2.json'), JSON.stringify(out, null, 1));
for (const r of rows) console.log(`${r.name}: unpacked ${r.raw}, brotli ${r.br}, gzip ${r.gzip}`);
console.log(`TOTAL: unpacked ${tot.raw}, brotli ${tot.br}, gzip ${tot.gzip}`);
