// PRODUCER + BOUNDED QUEUE + WORKERS + WRITER (research/23-glb.md 8; producer-consumer tested in T2).
// Usage: node scripts/23-glb/run_build.mjs [--frames NAME,NAME,...] [--workers N]
//   Without --frames: every frame of the ledger. The same code runs for 1 frame and for many.
// Data layer: reads ONLY results/22-final-check/final-29.json and results/23-glb/render-choices.json.
// Output: results/23-glb/models/<product_id>.glb and <product_id>-build.json (sizes used, labels, render choices,
// validation, read-back); results/23-glb/models/build-summary.json (no clock times: a re-run gives the same bytes).
// A frame whose validation fails is NOT written as a model; it is listed with its failed checks.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { Worker } from 'node:worker_threads';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(HERE, '../..');
const arg = (k, d) => { const i = process.argv.indexOf(k); return i > 0 ? process.argv[i + 1] : d; };
const ledger = JSON.parse(fs.readFileSync(path.join(ROOT, 'results/22-final-check/final-29.json'), 'utf8')).records;
const choices = JSON.parse(fs.readFileSync(path.join(ROOT, 'results/23-glb/render-choices.json'), 'utf8'));
// added 2026-12-17 (owner's Bristol comparison): print images' sizes (make_prints.py) and the look part's metal presets
const prints = JSON.parse(fs.readFileSync(path.join(ROOT, 'results/23-glb/prints/prints.json'), 'utf8'));
const presets = JSON.parse(fs.readFileSync(path.join(ROOT, 'results/20-look/render-presets.json'), 'utf8')).metal_by_colour_word;
// added 2026-12-17 (owner's second review): arm side profiles from the side photos (arm_profile.py); none = straight arm
const PROF = path.join(ROOT, 'results/23-glb/arm-profiles.json');
const profiles = fs.existsSync(PROF) ? JSON.parse(fs.readFileSync(PROF, 'utf8')).frames : {};
// added 2026-12-17 (closed-arm comparison): brand words drawn from part 9 plain-word records (make_prints.py)
const LOGOS = path.join(ROOT, 'results/23-glb/prints/logos.json');
const logos = fs.existsSync(LOGOS) ? JSON.parse(fs.readFileSync(LOGOS, 'utf8')) : {};
// added 2026-12-17: per-frame values fitted on the folded photo (fold-photo-fit.json), e.g. the arm's length to bend
const FITS = path.join(ROOT, 'results/23-glb/fold-photo-fit.json');
const fits = fs.existsSync(FITS) ? JSON.parse(fs.readFileSync(FITS, 'utf8')).frames : {};
const wanted = arg('--frames', null);
const records = wanted ? ledger.filter((r) => wanted.split(',').includes(r.identity.name)) : ledger;
if (wanted && records.length !== wanted.split(',').length) { console.error('unknown frame name in --frames'); process.exit(2); }
const OUT = path.join(ROOT, 'results/23-glb/models'); fs.mkdirSync(OUT, { recursive: true });
const CAP = 2, WORKERS = Math.max(1, Math.min(Number(arg('--workers', 2)), records.length));

// writer (consumer of results): the only code that writes model files
const summary = { built: [], failed: [] };
function write(res) {
  if (!res.ok) { summary.failed.push({ product_id: res.product_id, error: res.error.split('\n')[0] }); return; }
  const rep = { ...res.report, validation: res.validation, readback: res.readback, glb_bytes: res.bytes.byteLength };
  if (!res.validation.pass) {
    summary.failed.push({ product_id: res.product_id, failed_checks: res.validation.checks.filter((c) => !c.pass).map((c) => c.name) });
    fs.writeFileSync(path.join(OUT, `${res.product_id}-build.json`), JSON.stringify(rep, null, 1));
    return;
  }
  fs.writeFileSync(path.join(OUT, `${res.product_id}.glb`), Buffer.from(res.bytes));
  fs.writeFileSync(path.join(OUT, `${res.product_id}-build.json`), JSON.stringify(rep, null, 1));
  summary.built.push({ product_id: res.product_id, name: res.report.identity.name, glb_bytes: res.bytes.byteLength, triangles: res.readback.triangles });
}

// producer + bounded queue + workers
const queue = []; let next = 0, received = 0, maxQueue = 0;
const workers = Array.from({ length: WORKERS }, () => new Worker(path.join(HERE, 'worker.mjs')));
const idle = [...workers];
await new Promise((resolve) => {
  const pump = () => {
    while (next < records.length && queue.length < CAP) { queue.push({ record: records[next++], choices, prints, presets, profiles, logos, fits }); maxQueue = Math.max(maxQueue, queue.length); }
    while (idle.length && queue.length) idle.shift().postMessage(queue.shift());
    if (received === records.length) resolve();
  };
  for (const w of workers) w.on('message', (m) => { write(m); received++; idle.push(w); pump(); });
  pump();
});
for (const w of workers) w.postMessage(null);
summary.built.sort((a, b) => a.product_id.localeCompare(b.product_id));
summary.failed.sort((a, b) => a.product_id.localeCompare(b.product_id));
const out = { frames: records.length, built: summary.built.length, failed: summary.failed.length, queue_cap: CAP, workers: WORKERS,
              max_queue_seen: maxQueue, models: summary.built, failures: summary.failed };
fs.writeFileSync(path.join(OUT, wanted ? `build-summary-${records.map((r) => r.identity.product_id).join('-')}.json` : 'build-summary.json'), JSON.stringify(out, null, 1));
// index of every model in the folder whose report passed validation (the viewer's list; no id in the viewer's code)
const index = fs.readdirSync(OUT).filter((f) => f.endsWith('-build.json')).map((f) => JSON.parse(fs.readFileSync(path.join(OUT, f), 'utf8')))
  .filter((r) => r.validation.pass && fs.existsSync(path.join(OUT, `${r.identity.product_id}.glb`)))
  .map((r) => ({ product_id: r.identity.product_id, name: r.identity.name, shop: r.identity.shop }))
  .sort((a, b) => a.product_id.localeCompare(b.product_id));
fs.writeFileSync(path.join(OUT, 'index.json'), JSON.stringify(index, null, 1));
console.log(JSON.stringify(out, null, 1));
