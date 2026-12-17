// EXPERIMENT (2026-12-17, owner's closed-arm review: "the text is written till BRI and half of S, T ... in our 3D the full
// BRISTOL is visible ... find the root cause first"). Hypothesis: the crossing arm covers the print too late because the
// arm's bend position and drop angle are part 4 POPULATION GUESSES (l1 88.76 mm, 29 deg), while this frame's own side
// photo (arm_profile trace) says bend at 0.7101 of the path (l1 about 98 mm) and drop about 32.8 deg.
// Test: build the model IN MEMORY (nothing written to results/models) with (a) the guesses, (b) only the side-photo angle,
// (c) the side-photo bend and angle; close the arms with the same planner; compute EXACTLY, in the closed state seen from
// the front, the first x (mm from the frame's left outer edge) where the first-folded arm covers the print's text line,
// and where the print's first letter starts. The folded shop photo pl5143_3 is the HOLD-OUT (measured by letter columns
// 2026-12-17: 'B' starts 31.9 mm, last visible letter part ends 39.5 mm; the side photo did not see it).
// Usage: node exp_bend_cut.mjs <frame name>      Output: results/23-glb/exp/bend-cut-<id>.json
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { FrameModelBuilder } from './frame_builder.mjs';

const HERE = path.dirname(fileURLToPath(import.meta.url)), ROOT = path.resolve(HERE, '../..');
const THREE = await import(pathToFileURL(path.resolve(ROOT, '../3D_Specs_try_on/node_modules/three/build/three.module.js')).href);
const J = (p) => JSON.parse(fs.readFileSync(path.join(ROOT, p), 'utf8'));
const name = process.argv[2];
const rec0 = J('results/22-final-check/final-29.json').records.find((r) => r.identity.name === name);
if (!rec0) { console.error('unknown frame'); process.exit(2); }
const choices = J('results/23-glb/render-choices.json'), prints = J('results/23-glb/prints/prints.json');
const presets = J('results/20-look/render-presets.json').metal_by_colour_word, profiles = J('results/23-glb/arm-profiles.json').frames;
// the builder takes bend / drop from a profile's 'skeleton' (added after this experiment ran, 2026-12-17): removed here so
// the experiment sets them itself (withArm) and reproduces its recorded results
for (const k of Object.keys(profiles)) delete profiles[k].skeleton;
const logos = J('results/23-glb/prints/logos.json'), pid = rec0.identity.product_id, prof = profiles[pid];

function withArm(rec, l1, deg) {                    // same root, same seller length L; bend after l1, drop at deg
  const r = structuredClone(rec), L = r.parts.temple.temple_length_L.value, l2 = L - l1, a = deg * Math.PI / 180;
  for (const s of ['right', 'left']) {
    const t = r.parts.temple[s], [x, y, z] = t.root.value, B = [x, y, z + l1], E = [x, y - l2 * Math.sin(a), z + l1 + l2 * Math.cos(a)];
    const line = [];
    for (let d = 0; d < l1; d += 5) line.push([x, y, z + d]);
    line.push(B);
    for (let d = 5; d < l2; d += 5) line.push([x, y - d * Math.sin(a), z + l1 + d * Math.cos(a)]);
    line.push(E);
    t.bend_point.value = B; t.end_point.value = E; t.centre_line.value = line;
  }
  return r;
}

function measure(rec) {
  const b = new FrameModelBuilder(THREE, rec, choices).addFront().addLenses().addHinges().addTemples(profiles)
    .addHingeHousings().addArmMarks(presets).addNosePads().addPrint(prints).addLogo(logos).addFold().build();
  const fold = b.group.userData.fold, first = fold.order[0], second = fold.order[1];
  const mesh = (n) => b.group.children.find((o) => o.name === n);
  const rot = (s, v) => {                            // the viewer's turn about the vertical hinge axis (metres)
    const P = new THREE.Vector3(...fold.sides[s].axis_point_m), q = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), THREE.MathUtils.degToRad(fold.sides[s].signed_deg));
    return v.clone().sub(P).applyQuaternion(q).add(P);
  };
  const front = mesh('front').geometry; front.computeBoundingBox(); const left = front.boundingBox.min.x;
  const pr = mesh(`print_${second}`) || mesh(`print_${first}`); const pg = pr.geometry.attributes.position;
  const pv = [...Array(pg.count).keys()].map((i) => rot(pr.name.slice(6), new THREE.Vector3(pg.getX(i), pg.getY(i), pg.getZ(i))));
  const yText = pv.reduce((a, v) => a + v.y, 0) / pv.length;
  const pxs = pv.map((v) => v.x), pw = prints[pid];
  const pMin = Math.min(...pxs), pMax = Math.max(...pxs), firstLetter = pMin + (pMax - pMin) * 8 / pw.width_px;   // 8 px image margin
  // the covering arm's silhouette on the text line: every triangle of the folded first arm, cut by y = yText
  const tg = mesh(`temple_${first}`).geometry, tp = tg.attributes.position, ix = tg.index;
  const V = [...Array(tp.count).keys()].map((i) => rot(first, new THREE.Vector3(tp.getX(i), tp.getY(i), tp.getZ(i))));
  let cover = Infinity;
  for (let t = 0; t < ix.count; t += 3) {
    const tri = [V[ix.getX(t)], V[ix.getX(t + 1)], V[ix.getX(t + 2)]];
    for (let k = 0; k < 3; k++) {
      const a = tri[k], c = tri[(k + 1) % 3];
      if ((a.y - yText) * (c.y - yText) <= 0 && a.y !== c.y) cover = Math.min(cover, a.x + (yText - a.y) / (c.y - a.y) * (c.x - a.x));
    }
  }
  const mm = (x) => +((x - left) * 1000).toFixed(2);
  return { fold_deg: { [first]: fold.sides[first].angle_deg, [second]: fold.sides[second].angle_deg },
           first_letter_starts_mm: mm(firstLetter), covering_arm_reaches_text_line_mm: mm(cover) };
}

const seg = prof.points_px, d = (p, q) => Math.hypot(q[0] - p[0], q[1] - p[1]);
const frac = d(seg.front_face, seg.bend) / (d(seg.front_face, seg.bend) + d(seg.bend, seg.tip_end));
const ang = Math.atan2(seg.tip_end[1] - seg.bend[1], seg.tip_end[0] - seg.bend[0]) - Math.atan2(seg.bend[1] - seg.front_face[1], seg.bend[0] - seg.front_face[0]);
const t0 = rec0.parts.temple, L = t0.temple_length_L.value, rootZ = t0.right.root.value[2];
const l1Photo = frac * (rootZ + L) - rootZ, degPhoto = ang * 180 / Math.PI;
const cases = [['a: part 4 guesses', t0.right.length_to_bend_l1.value, t0.right.tip_angle.value],
               ['b: side-photo angle only', t0.right.length_to_bend_l1.value, degPhoto],
               ['c: side-photo bend + angle', l1Photo, degPhoto]];
const out = { frame: name, product_id: pid, date: '2026-12-17',
  hold_out_pl5143_3: { first_letter_starts_mm: 31.9, last_visible_letter_part_ends_mm: 39.5, note: 'letter columns on the folded shop photo, scaled by the seller front width (comparison scale)' },
  side_photo: { bend_fraction: +frac.toFixed(4), l1_mm: +l1Photo.toFixed(2), drop_deg: +degPhoto.toFixed(2) }, cases: [] };
for (const [label, l1, deg] of cases) {
  const m = measure(withArm(rec0, l1, deg));
  out.cases.push({ case: label, l1_mm: +l1.toFixed(2), drop_deg: +deg.toFixed(2), ...m });
  console.log(label.padEnd(30), `l1 ${l1.toFixed(2)} drop ${deg.toFixed(2)} ->`, JSON.stringify(m));
}
fs.mkdirSync(path.join(ROOT, 'results/23-glb/exp'), { recursive: true });
fs.writeFileSync(path.join(ROOT, `results/23-glb/exp/bend-cut-${pid}.json`), JSON.stringify(out, null, 1));
