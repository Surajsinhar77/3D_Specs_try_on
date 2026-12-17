// FOLD PLANNER (2026-12-17, owner: "you need to add one more thing to close the specs as you can see in the original";
// shop photo pl5143_3 = front-top view with both arms folded). Pure functions in MODEL millimetres (x across, y up,
// z toward the camera; the front spans z in [-depth, 0], arms run to -z).
// Each arm turns about a VERTICAL axis at its INNER face, at the front's back face (the inner hinge side, where the
// hinge housings are): with the axis there the arm's thickness ends up BEHIND the front when closed (an axis on the
// outer face would swing the arm's thickness into the front: worked out before writing this, research/23-glb.md 13).
// The angle of each arm = the largest angle from 90 degrees down (step) at which no sampled point of the arm is inside
// the front slab, a nose pad (ellipsoid), the other hinge block, or the arm already closed (and none of that arm's
// points is inside this one). Hinge housings are left out of the front check only: real hinge hardware sits in a
// recess of the end piece (not modelled).

const rotY = ([x, y, z], [ax, az], t) => {                  // about the vertical line x = ax, z = az
  const c = Math.cos(t), s = Math.sin(t), dx = x - ax, dz = z - az;
  return [ax + dx * c + dz * s, y, az - dx * s + dz * c];
};

/** convex cells between consecutive arm stations (4 corners each) -> faces with outward normals */
function cells(corners) {
  const out = [];
  for (let i = 0; i + 1 < corners.length; i++) {
    const P = [...corners[i], ...corners[i + 1]];
    const cen = P.reduce((a, p) => a.map((v, k) => v + p[k] / 8), [0, 0, 0]);
    const quads = [[0, 1, 2, 3], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]];
    const faces = quads.map(([a, b, c]) => {
      const u = P[b].map((v, k) => v - P[a][k]), w = P[c].map((v, k) => v - P[a][k]);
      let n = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]];
      const toC = cen.map((v, k) => v - P[a][k]);
      if (n[0] * toC[0] + n[1] * toC[1] + n[2] * toC[2] > 0) n = n.map((v) => -v);   // outward
      return { o: P[a], n };
    }).filter((f) => Math.hypot(...f.n) > 1e-9);
    const lo = [0, 1, 2].map((k) => Math.min(...P.map((p) => p[k]))), hi = [0, 1, 2].map((k) => Math.max(...P.map((p) => p[k])));
    out.push({ faces, lo, hi });
  }
  return out;
}

const inCell = (p, c) => p.every((v, k) => v >= c.lo[k] && v <= c.hi[k]) &&
  c.faces.every((f) => (p[0] - f.o[0]) * f.n[0] + (p[1] - f.o[1]) * f.n[1] + (p[2] - f.o[2]) * f.n[2] < -1e-6);

/** sample points of an arm: its corners, face centres and edge midpoints of every cell, plus its attached parts */
function samples(corners, attached) {
  const pts = corners.flat().map((p) => p.slice());
  for (let i = 0; i + 1 < corners.length; i++) {
    for (let k = 0; k < 4; k++) {
      const a = corners[i][k], b = corners[i][(k + 1) % 4], c = corners[i + 1][(k + 1) % 4], d = corners[i + 1][k];
      for (const [wa, wb, wc, wd] of [[.25, .25, .25, .25], [.5, 0, 0, .5], [0, .5, .5, 0], [.5, .5, 0, 0], [.375, .125, .125, .375], [.125, .375, .375, .125]])
        pts.push([0, 1, 2].map((j) => wa * a[j] + wb * b[j] + wc * c[j] + wd * d[j]));
    }
  }
  return { body: pts, attached };
}

/**
 * arms[s] = { corners: [[4 x [x,y,z]] per station], attached: [[x,y,z]] (marks, print), housing: [[x,y,z]],
 *             axis: [x, z], sign: +1 / -1 (turning direction that brings the arm inward) }
 * obstacles = { frontBackZ, pads: [{ c: [x,y,z], h: [ax,ay,az] }], blocks: { right: {lo, hi}, left: {lo, hi} } }
 */
export function planFold(arms, obstacles, { order, minDeg, stepDeg }) {
  const placed = [], result = {};
  for (const s of order) {
    const A = arms[s], S = samples(A.corners, A.attached), other = s === 'right' ? 'left' : 'right';
    let chosen = null, reason = '';
    for (let deg = 90; deg >= minDeg - 1e-9; deg -= stepDeg) {
      const t = A.sign * deg * Math.PI / 180, R = (p) => rotY(p, A.axis, t);
      const body = S.body.map(R), att = S.attached.map(R), hous = A.housing.map(R);
      const all = [...body, ...att, ...hous], corners = A.corners.map((q) => q.map(R)), myCells = cells(corners);
      const hit =
        ([...body, ...att].some((p) => p[2] > obstacles.frontBackZ + 1e-6) && 'front') ||
        (all.some((p) => obstacles.pads.some(({ c, h }) => ((p[0] - c[0]) / h[0]) ** 2 + ((p[1] - c[1]) / h[1]) ** 2 + ((p[2] - c[2]) / h[2]) ** 2 < 1)) && 'nose pad') ||
        (all.some((p) => { const b = obstacles.blocks[other]; return p.every((v, k) => v > b.lo[k] && v < b.hi[k]); }) && 'other hinge') ||
        (placed.some((q) => all.some((p) => q.cells.some((c) => inCell(p, c))) || q.points.some((p) => myCells.some((c) => inCell(p, c)))) && 'other arm');
      if (!hit) { chosen = { deg, points: all, cells: myCells }; break; }
      reason = hit;
    }
    if (!chosen) return { ok: false, failed_side: s, last_blocker: reason, sides: result };
    placed.push(chosen);
    result[s] = { angle_deg: chosen.deg, signed_deg: A.sign * chosen.deg, axis_point_mm: [A.axis[0], 0, A.axis[1]],
                  blocked_above_by: chosen.deg < 90 ? reason : 'nothing (90 degrees)' };
  }
  return { ok: true, sides: result };
}
