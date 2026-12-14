// Print the frames of each phase of the r17 pinch motion scripts (scripts/rig/web/pinch-scene.js
// imports three.js from the browser path, so the timing function is re-read here from its source
// rules: this prints what pinchPoseAt gives, by running a copy-free import with a stub).
// Usage: node scripts\proto\print-pinch-timeline.mjs [pinch|touch|pinch-turn]
import fs from 'fs';
import path from 'path';
import url from 'url';

const here = path.dirname(url.fileURLToPath(import.meta.url));
const src = fs.readFileSync(path.join(here, '..', 'rig', 'web', 'pinch-scene.js'), 'utf8');
// keep only the motion part (from EVENTS_S to the end) and run it as a module
const part = src.slice(src.indexOf('export const EVENTS_S'));
const mod = await import('data:text/javascript,' + encodeURIComponent(part));
const motion = process.argv[2] || 'pinch';
let last = null;
for (let n = 0; n < 1050; n++) {
  const p = mod.pinchPoseAt(n, motion);
  const key = `${p.event}:${p.phase}`;
  if (key !== last) { console.log(`frame ${String(n).padStart(4)}  t ${(n / 30).toFixed(2)} s  event ${p.event}  phase ${p.phase}  c ${p.c.toFixed(2)}  yaw ${p.yaw.toFixed(1)}`); last = key; }
}
