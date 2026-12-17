// Part 11 (GLB) small test T2 (2026-12-17; rules fixed BEFORE the run): producer-consumer with Node worker threads.
// The producer makes 6 jobs (the T1 plate); a BOUNDED queue holds at most 2 jobs; 2 worker threads consume them, each
// building and exporting a GLB with the installed three.js (READ ONLY) and the FileReader stand-in of T1.
// PASS: 6 of 6 GLBs returned, each 5712 bytes (= T1), queue length never above 2, both workers did at least one job.
// Output: results/23-glb/exp/t2.json. Nothing is written elsewhere.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { Worker, isMainThread, parentPort, workerData } from 'node:worker_threads';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(HERE, '../..');
const THREE_DIR = path.resolve(ROOT, '../3D_Specs_try_on/node_modules/three');
const url = (p) => pathToFileURL(p).href;

if (!isMainThread) {
  // ---- consumer (worker thread) ----
  const THREE = await import(url(path.join(THREE_DIR, 'build/three.module.js')));
  const { GLTFExporter } = await import(url(path.join(THREE_DIR, 'examples/jsm/exporters/GLTFExporter.js')));
  globalThis.FileReader = class {
    readAsArrayBuffer(b) { b.arrayBuffer().then((x) => { this.result = x; this.onloadend?.(); this.onload?.(); }); }
    readAsDataURL(b) { b.arrayBuffer().then((x) => { this.result = 'data:application/octet-stream;base64,' + Buffer.from(x).toString('base64'); this.onloadend?.(); this.onload?.(); }); }
  };
  parentPort.on('message', async (job) => {
    if (job === null) { process.exit(0); }
    const s = new THREE.Shape([[-70, -22.5], [70, -22.5], [70, 22.5], [-70, 22.5]].map(([x, y]) => new THREE.Vector2(x, y)));
    for (const cx of [-30, 30]) s.holes.push(new THREE.Path([[cx - 25, -17.5], [cx - 25, 17.5], [cx + 25, 17.5], [cx + 25, -17.5]].map(([x, y]) => new THREE.Vector2(x, y))));
    const g = new THREE.ExtrudeGeometry(s, { depth: 5, bevelEnabled: false }); g.scale(0.001, 0.001, 0.001);
    const scene = new THREE.Scene(); scene.add(new THREE.Mesh(g, new THREE.MeshStandardMaterial({ color: 0x050505, roughness: 0.15 })));
    const buf = await new Promise((res, rej) => new GLTFExporter().parse(scene, res, rej, { binary: true }));
    parentPort.postMessage({ id: job.id, worker: workerData.name, bytes: buf.byteLength });
  });
} else {
  // ---- producer + bounded queue (main thread) ----
  const JOBS = 6, CAP = 2, WORKERS = 2;
  const queue = []; let produced = 0, maxQueue = 0; const results = [];
  const workers = Array.from({ length: WORKERS }, (_, i) => new Worker(fileURLToPath(import.meta.url), { workerData: { name: `w${i}` } }));
  const idle = [...workers];
  const done = new Promise((resolve) => {
    const pump = () => {
      while (produced < JOBS && queue.length < CAP) { queue.push({ id: produced++ }); maxQueue = Math.max(maxQueue, queue.length); }
      while (idle.length && queue.length) { idle.shift().postMessage(queue.shift()); }
      if (results.length === JOBS) resolve();
      else if (produced < JOBS && queue.length < CAP) setImmediate(pump);
    };
    for (const w of workers) w.on('message', (m) => { results.push(m); idle.push(w); pump(); });
    pump();
  });
  await done;
  for (const w of workers) w.postMessage(null);
  const byWorker = results.reduce((a, r) => ((a[r.worker] = (a[r.worker] || 0) + 1), a), {});
  const res = { date: '2026-12-17', jobs: JOBS, queue_cap: CAP, max_queue_seen: maxQueue, returned: results.length,
                bytes: [...new Set(results.map((r) => r.bytes))], jobs_per_worker: byWorker };
  res.pass = results.length === JOBS && res.bytes.length === 1 && res.bytes[0] === 5712 && maxQueue <= CAP
             && Object.keys(byWorker).length === WORKERS;
  const out = path.join(ROOT, 'results/23-glb/exp'); fs.mkdirSync(out, { recursive: true });
  fs.writeFileSync(path.join(out, 't2.json'), JSON.stringify(res, null, 1));
  console.log(JSON.stringify(res, null, 1));
}
