// EXPERIMENT v2 (2026-12-17, after the owner's pasted review of section 15: "the test is not conclusive yet": the views
// differ, the text start numbers conflict, the bend case also changed the fold pose, one text line is only a proxy).
// Builds 8 variant models of one frame IN A SEPARATE FOLDER (results/23-glb/exp/variants/<case>/; the real models are
// not touched): bend l1 {part 4 guess, side-photo value} x drop {part 4 guess, side-photo value} x right/second arm
// closing angle {75.5, 70.0}; the first-folded arm stays at its planned angle. The fold angles are FIXED per variant
// (not re-planned), and the planner's own clash-free angle is recorded beside them. exp_text_cut.py renders them in the
// viewer with the same camera and measures every letter.   Usage: node exp_bend_variants.mjs <frame name>
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { FrameModelBuilder } from './frame_builder.mjs';
import { exportGlb } from './glb_writer.mjs';

const HERE = path.dirname(fileURLToPath(import.meta.url)), ROOT = path.resolve(HERE, '../..');
const THREE_DIR = path.resolve(ROOT, '../3D_Specs_try_on/node_modules/three');
const THREE = await import(pathToFileURL(path.join(THREE_DIR, 'build/three.module.js')).href);
const { GLTFExporter } = await import(pathToFileURL(path.join(THREE_DIR, 'examples/jsm/exporters/GLTFExporter.js')).href);
const J = (p) => JSON.parse(fs.readFileSync(path.join(ROOT, p), 'utf8'));
const name = process.argv[2];
const rec0 = J('results/22-final-check/final-29.json').records.find((r) => r.identity.name === name);
if (!rec0) { console.error('unknown frame'); process.exit(2); }
const choices = J('results/23-glb/render-choices.json'), prints = J('results/23-glb/prints/prints.json');
const presets = J('results/20-look/render-presets.json').metal_by_colour_word, profiles = J('results/23-glb/arm-profiles.json').frames;
// the builder takes bend / drop from a profile's 'skeleton' (added after this experiment ran, 2026-12-17): removed here so
// the experiment sets them itself (withArm) and reproduces its recorded results
for (const k of Object.keys(profiles)) delete profiles[k].skeleton;
const logos = J('results/23-glb/prints/logos.json'), pid = rec0.identity.product_id, seg = profiles[pid].points_px;

// same arm change as exp_bend_cut.mjs: same root and seller length; bend after l1; drop at deg
function withArm(rec, l1, deg) {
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

const d = (p, q) => Math.hypot(q[0] - p[0], q[1] - p[1]);
const frac = d(seg.front_face, seg.bend) / (d(seg.front_face, seg.bend) + d(seg.bend, seg.tip_end));
const degPhoto = (Math.atan2(seg.tip_end[1] - seg.bend[1], seg.tip_end[0] - seg.bend[0]) - Math.atan2(seg.bend[1] - seg.front_face[1], seg.bend[0] - seg.front_face[0])) * 180 / Math.PI;
const t0 = rec0.parts.temple, rootZ = t0.right.root.value[2], L = t0.temple_length_L.value;
const BEND = { guess: t0.right.length_to_bend_l1.value, photo: frac * (rootZ + L) - rootZ };
const DROP = { guess: t0.right.tip_angle.value, photo: degPhoto };
const OUT = path.join(ROOT, 'results/23-glb/exp/variants'); fs.mkdirSync(OUT, { recursive: true });
const summary = { frame: name, product_id: pid, date: '2026-12-17', bend_mm: BEND, drop_deg: DROP, variants: [] };
for (const bk of ['guess', 'photo']) for (const dk of ['guess', 'photo']) for (const second of [75.5, 70.0]) {
  const key = `bend-${bk}_drop-${dk}_second-${String(second).replace('.', 'p')}`;
  const b = new FrameModelBuilder(THREE, withArm(rec0, BEND[bk], DROP[dk]), choices).addFront().addLenses().addHinges()
    .addTemples(profiles).addHingeHousings().addArmMarks(presets).addNosePads().addPrint(prints).addLogo(logos).addFold().build();
  const fold = b.group.userData.fold, [first, sec] = fold.order;
  const planned = { [first]: fold.sides[first].angle_deg, [sec]: fold.sides[sec].angle_deg };
  fold.sides[sec].signed_deg = Math.sign(fold.sides[sec].signed_deg) * second; fold.sides[sec].angle_deg = second;   // FIXED pose
  const dir = path.join(OUT, key); fs.mkdirSync(dir, { recursive: true });
  fs.writeFileSync(path.join(dir, `${pid}.glb`), Buffer.from(await exportGlb(THREE, GLTFExporter, b.group)));
  fs.writeFileSync(path.join(dir, 'index.json'), JSON.stringify([{ product_id: pid, name, shop: rec0.identity.shop }]));
  fs.writeFileSync(path.join(dir, `${pid}-build.json`), JSON.stringify({ note: 'experiment variant (exp_bend_variants.mjs)', fold: b.report.fold }));
  const v = { key, bend_mm: +BEND[bk].toFixed(2), drop_deg: +DROP[dk].toFixed(2), first_arm: first, first_deg: fold.sides[first].angle_deg,
              second_arm: sec, second_deg: second, planner_clash_free_second_deg: planned[sec], pose_clash_free: second <= planned[sec] };
  summary.variants.push(v); console.log(JSON.stringify(v));
}
fs.writeFileSync(path.join(ROOT, 'results/23-glb/exp/variants.json'), JSON.stringify(summary, null, 1));
