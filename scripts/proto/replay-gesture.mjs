// Replay a recorded run's hand points through the take-off / put-on rules in Node (r18, version 3).
// DESIGN tool: lets a rule be tried on the hand tracks of a recorded run without Chrome. It is not
// a judged test: the judged tests are real Chrome runs on videos made after the rules were written.
//
// Usage (from the project folder):
//   node scripts\proto\replay-gesture.mjs SRC_RUN OUT_RUN [OPTIONS_JSON]
//   e.g. node scripts\proto\replay-gesture.mjs D-turn RP-turn-v3 "{\"v3\":true}"
// SRC_RUN must have been recorded with lmlog=1. OPTIONS_JSON goes to GestureMachine; its key
// "cue" (default "r_v2") picks the pinch measure from pinch.js.
// Writes results/proto/gesture-tryon/OUT_RUN/run.json and page-log.json (states and events from
// the replay; grab_pt = the tracker's pinch point while HELD), then analyze_gesture_run.py can
// count grabs, put-backs and false grabs as for a real run. Approximations: the face's grab points
// come from the video's truth (true right hinge, left hinge mirrored about the eye middle), the
// held glasses only move with the pinch point (no turn).
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import { GestureMachine, STATE } from './gesture-tryon/gesture.js';
import { pinchCues, pinchRead } from './gesture-tryon/pinch.js';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const PROJECT = path.resolve(HERE, '..', '..');
const [src, out, optText] = process.argv.slice(2);
if (!src || !out) { console.log('usage: node replay-gesture.mjs SRC_RUN OUT_RUN [OPTIONS_JSON]'); process.exit(2); }
// options: JSON, or KEY=VALUE joined by ';' (PowerShell 5.1 strips the quotes of JSON), e.g. v3=1;moveS=0.3
const opts = !optText ? {} : optText.trim().startsWith('{') ? JSON.parse(optText)
  : Object.fromEntries(optText.split(';').filter(Boolean).map((kv) => { const [k, v] = kv.split('='); return [k, v === 'true' || v === '1' ? true : v === 'false' || v === '0' ? false : Number.isNaN(Number(v)) ? v : Number(v)]; }));
const CUE = opts.cue || 'r_v2';
const R = path.join(PROJECT, 'results', 'proto', 'gesture-tryon');
const run = JSON.parse(fs.readFileSync(path.join(R, src, 'run.json'), 'utf8'));
const page = JSON.parse(fs.readFileSync(path.join(R, src, 'page-log.json'), 'utf8'));
const vdir = path.join(PROJECT, 'results', 'rig', 'videos', run.video);
const lines = fs.readFileSync(path.join(vdir, `${run.video}-truth.csv`), 'utf8').trim().split(/\r?\n/);
const head = lines[0].split(',');
const truth = lines.slice(1).map((l) => { const v = l.split(','); const o = {}; head.forEach((k, i) => { o[k] = v[i]; }); return o; });
const num = (x) => (x === '' || x == null ? NaN : Number(x));

const m = new GestureMachine(opts);
let glasses = null;        // { anchor, grab: { hinge_r, hinge_l, bridge } } where the glasses are drawn
let heldOff = null;        // grab point -> anchor and other grab points, fixed at the grab
const outLog = [];
let counts = { pictures: 0, withHand: 0 };
for (const rec of page.log) {
  const t = rec.code >= 0 && rec.code < truth.length ? truth[rec.code] : null;
  let face = null;
  if (t && rec.S) {
    const mid = [(num(t.eye_r_px) + num(t.eye_l_px)) / 2, (num(t.eye_r_py) + num(t.eye_l_py)) / 2];
    const hr = [num(t.hinge_r_px), num(t.hinge_r_py)];
    const hl = [2 * mid[0] - hr[0], hr[1] + (num(t.eye_l_py) - num(t.eye_r_py))];
    face = { S: rec.S, anchor: mid, grabPoints: [{ name: 'hinge_r', p: hr }, { name: 'hinge_l', p: hl }] };
  }
  let hand = null;
  if (rec.hl && rec.hw) {
    const tri = (a) => Array.from({ length: 21 }, (_, i) => [a[3 * i], a[3 * i + 1], a[3 * i + 2]]);
    const c = pinchCues(tri(rec.hl), tri(rec.hw), 640, 480);
    const im = tri(rec.hl), d2 = (a, b) => Math.hypot(im[a][0] - im[b][0], im[a][1] - im[b][1]);
    hand = { r: c[CUE], p: c.pinch, edgePx: c.edgePx, cues: c, read: opts.v3 ? pinchRead(c) : undefined, size: d2(0, 5) + d2(5, 17) + d2(0, 17) };   // size: 2D palm triangle (version 3.1)
    counts.withHand += 1;
  }
  const freeGrabPoints = glasses ? Object.entries(glasses.grab).map(([name, p]) => ({ name, p })) : null;
  const before = m.state;
  const o = m.update({ t: rec.t, face, freeGrabPoints, heldAnchor: glasses ? glasses.anchor : null, hand });
  // simulated glasses
  const st = m.state;
  if (o.event === 'grab' && glasses && hand) {
    const g = glasses.grab[o.grabbed];
    heldOff = { anchor: [glasses.anchor[0] - g[0], glasses.anchor[1] - g[1]],
      grab: Object.fromEntries(Object.entries(glasses.grab).map(([n, p]) => [n, [p[0] - g[0], p[1] - g[1]]])) };
  }
  if (st === STATE.HELD && heldOff && hand) {
    const p = hand.p;
    glasses = { anchor: [p[0] + heldOff.anchor[0], p[1] + heldOff.anchor[1]],
      grab: Object.fromEntries(Object.entries(heldOff.grab).map(([n, d]) => [n, [p[0] + d[0], p[1] + d[1]]])) };
  } else if ((st === STATE.ON_FACE || st === STATE.RETURNING || st === STATE.GRIP || ((st === STATE.ARMED || st === STATE.CLOSING) && m.home === STATE.ON_FACE)) && face) {
    const hr = face.grabPoints[0].p, hl2 = face.grabPoints[1].p;
    glasses = { anchor: face.anchor, grab: { hinge_r: hr, hinge_l: hl2, bridge: [face.anchor[0], face.anchor[1] - 0.15 * face.S] } };
  } else if (st === STATE.NO_FACE) glasses = null;
  counts.pictures += 1;
  outLog.push({ ...rec, state: st, ev: o.event, from: before, grab_pt: st === STATE.HELD && hand ? hand.p : null,
    anchor: glasses ? glasses.anchor : null, r: hand ? +hand.r.toFixed(3) : null, hl: undefined, hw: undefined,
    read: hand ? hand.read || null : null, cues: hand ? [+hand.cues.r2_min.toFixed(3), +hand.cues.r3_min.toFixed(3), +hand.cues.idxBend.toFixed(1), +hand.cues.edgePx.toFixed(1)] : null });
}
const outDir = path.join(R, out);
fs.mkdirSync(outDir, { recursive: true });
fs.writeFileSync(path.join(outDir, 'run.json'), JSON.stringify({ ...run, run: out, shots: [], replayOf: src, replayOptions: opts,
  notes: [...(run.notes || []), `REPLAY of ${src} in Node (design tool, not a judged run)`] }, null, 1));
fs.writeFileSync(path.join(outDir, 'page-log.json'), JSON.stringify({ ...page, log: outLog, replay: { of: src, options: opts, cue: CUE } }));
const ev = outLog.filter((r) => r.ev).map((r) => `${r.code}:${r.ev}`);
console.log(`replay ${src} -> ${out}: ${counts.pictures} pictures, ${counts.withHand} with a hand; cue ${CUE}; events ${ev.length}`);
console.log(ev.join(' '));
