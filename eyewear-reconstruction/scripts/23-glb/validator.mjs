// VALIDATOR (pipeline stage, research/23-glb.md 6 rule 5). Compares the built model (model space, metres) with the
// ledger (millimetres). A failed check means the model is NOT written (the writer puts the frame on the fail list).
import { MM_TO_M } from './ledger_adapter.mjs';

const TOL_MM = 0.1;

function boxMm(THREE, mesh) {
  const b = new THREE.Box3().setFromObject(mesh);
  return { x: (b.max.x - b.min.x) / MM_TO_M, y: (b.max.y - b.min.y) / MM_TO_M, z: (b.max.z - b.min.z) / MM_TO_M,
           zmin: b.min.z / MM_TO_M, zmax: b.max.z / MM_TO_M };
}

function signedVolume(geo) {                       // > 0 when the faces point outward (closed mesh)
  const p = geo.attributes.position, ix = geo.index; let v = 0;
  const n = ix ? ix.count : p.count, g = (i) => (ix ? ix.getX(i) : i);
  for (let t = 0; t < n; t += 3) {
    const a = g(t), b = g(t + 1), c = g(t + 2);
    v += (p.getX(a) * (p.getY(b) * p.getZ(c) - p.getZ(b) * p.getY(c))
        - p.getY(a) * (p.getX(b) * p.getZ(c) - p.getZ(b) * p.getX(c))
        + p.getZ(a) * (p.getX(b) * p.getY(c) - p.getY(b) * p.getX(c))) / 6;
  }
  return v;
}

function inside([x, y], poly) {
  let c = false;
  for (let i = 0, j = poly.length - 1; i < poly.length; j = i++) {
    const [xi, yi] = poly[i], [xj, yj] = poly[j];
    if ((yi > y) !== (yj > y) && x < ((xj - xi) * (y - yi)) / (yj - yi) + xi) c = !c;
  }
  return c;
}

const span = (pts, k) => Math.max(...pts.map((q) => q[k])) - Math.min(...pts.map((q) => q[k]));

export function validate(THREE, built, record) {
  const p = record.parts, checks = [];
  const add = (name, got, want, tol, unit = 'mm') => checks.push({ name, got: +(+got).toFixed(4), want: +(+want).toFixed(4), tol,
    unit, pass: Math.abs(got - want) <= tol });
  const mesh = Object.fromEntries(built.group.children.map((m) => [m.name, m]));
  const outline = p.front.outer_outline_mm.value;
  const fb = boxMm(THREE, mesh.front);
  add('front width = outline x span', fb.x, span(outline, 0), TOL_MM);
  add('front height = outline y span', fb.y, span(outline, 1), TOL_MM);
  add('front depth', fb.z, p.front.depth.value, TOL_MM);
  add('front width vs ledger front_width (pixel-count +1 px allowed)', fb.x, p.front.front_width.value, 0.15);
  built.openingsMm.forEach((h, i) => {
    checks.push({ name: `opening ${i} inside the outer outline`, pass: h.every((q) => inside(q, outline)) });
  });
  const [r, l] = built.openingsMm;
  checks.push({ name: 'openings do not overlap', pass: Math.max(...r.map((q) => q[0])) < Math.min(...l.map((q) => q[0])) });
  const A = p.lens.lens_width.value, B = p.lens.lens_height.value;
  // added 2026-12-17 (dark ledges seen under the lenses in the first views): the lens edge must stay inside the front's
  // outer outline (a lens sticking out of the frame would be a geometry error)
  for (const s of ['right', 'left']) {
    const pts = [];
    const pos = mesh[`lens_${s}`].geometry.attributes.position;
    for (let k = 0; k < pos.count; k++) pts.push([pos.getX(k) / MM_TO_M, pos.getY(k) / MM_TO_M]);
    const out = pts.filter((q) => !inside(q, outline)).length;
    checks.push({ name: `lens_${s} edge inside the front outer outline`, pass: out === 0, got: `${out} of ${pts.length} points outside` });
  }
  for (const s of ['right', 'left']) {
    const lb = boxMm(THREE, mesh[`lens_${s}`]);
    add(`lens_${s} width = A`, lb.x, A, TOL_MM); add(`lens_${s} height = B`, lb.y, B, TOL_MM);
  }
  for (const s of ['right', 'left']) {
    // the arm line actually BUILT (2026-12-17: the builder may take bend / drop from the side photo), else part 4's
    const cl = (built.report.arm_skeleton && built.report.arm_skeleton[s]) ? built.report.arm_skeleton[s].line : p.temple[s].centre_line.value;
    let L = 0; for (let i = 1; i < cl.length; i++) L += Math.hypot(cl[i][0] - cl[i - 1][0], cl[i][1] - cl[i - 1][1], cl[i][2] - cl[i - 1][2]);
    add(`temple_${s} centre line length = seller L`, L, p.temple.temple_length_L.value, TOL_MM);
    const h = p.hinge[s], root = cl[0];
    checks.push({ name: `temple_${s} starts at the hinge pivot`, pass: root[0] === h.pivot_x.value && root[1] === h.pivot_y.value && root[2] === h.pivot_z.value });
  }
  for (const m of built.group.children) {
    if (m.name.startsWith('print_') || m.name.startsWith('logo_')) continue;   // flat print panels are not closed solids
    const v = signedVolume(m.geometry);
    checks.push({ name: `${m.name} faces point outward (signed volume > 0)`, pass: v > 0, got: +v.toExponential(3) });
  }
  return { pass: checks.every((c) => c.pass), checks };
}
