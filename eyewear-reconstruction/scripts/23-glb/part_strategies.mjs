// STRATEGIES (research/23-glb.md 8): how each part's shape is made. Pure functions in LEDGER millimetres
// (x across, y up, z backwards); the adapter converts afterwards. A better method later replaces one strategy only.
// Each returns a THREE.BufferGeometry.

/** Front: the outer outline extruded by the front depth, with the lens openings as holes. Front face at z = 0. */
export function frontExtrude(THREE, outline, holes, depth) {
  const shape = new THREE.Shape(outline.map(([x, y]) => new THREE.Vector2(x, y)));
  for (const h of holes) shape.holes.push(new THREE.Path(h.map(([x, y]) => new THREE.Vector2(x, y))));
  return new THREE.ExtrudeGeometry(shape, { depth, bevelEnabled: false, curveSegments: 1 });
}

/** Lens: a plate of the lens outline, `thickness` thick, centred at depth zCentre. */
export function lensPlate(THREE, outline, thickness, zCentre) {
  const shape = new THREE.Shape(outline.map(([x, y]) => new THREE.Vector2(x, y)));
  const g = new THREE.ExtrudeGeometry(shape, { depth: thickness, bevelEnabled: false, curveSegments: 1 });
  g.translate(0, 0, zCentre - thickness / 2);
  return g;
}

/** Hinge: a block centred on the pivot (size is a render choice). */
export function hingeBlock(THREE, [px, py, pz], { width_x, height_y, depth_z }) {
  const g = new THREE.BoxGeometry(width_x, height_y, depth_z);
  g.translate(px, py, pz);
  return g;
}

/** A point at arc length s along a polyline (ledger mm), and the unit tangent there. */
export function pointAt(THREE, line, s) {
  let acc = 0;
  for (let i = 1; i < line.length; i++) {
    const a = new THREE.Vector3(...line[i - 1]), b = new THREE.Vector3(...line[i]), d = a.distanceTo(b);
    if (acc + d >= s || i === line.length - 1) {
      const t = Math.min(1, Math.max(0, (s - acc) / d));
      return { p: a.clone().lerp(b, t), tan: b.clone().sub(a).normalize() };
    }
    acc += d;
  }
  return { p: new THREE.Vector3(...line[0]), tan: new THREE.Vector3(0, 0, 1) };
}

/** A box with sizes along x, y and the arm direction, centred at c (used for the hinge housing on the arm's inner side). */
export function armBox(THREE, c, [sx, sy, sz]) {
  const g = new THREE.BoxGeometry(sx, sy, sz); g.translate(c.x, c.y, c.z); return g;
}

/** A round relief mark (dot) facing +x or -x, centred at c. */
export function dotMark(THREE, c, diameter, relief, facing) {
  const g = new THREE.CylinderGeometry(diameter / 2, diameter / 2, relief, 20); g.rotateZ(Math.PI / 2);
  g.translate(c.x + facing * relief / 2, c.y, c.z); return g;
}

/** A five-point star relief mark facing +x or -x, centred at c. */
export function starMark(THREE, c, diameter, relief, facing) {
  const pts = [];
  for (let k = 0; k < 10; k++) {
    const r = (k % 2 ? 0.4 : 1) * diameter / 2, a = Math.PI / 2 + (k * Math.PI) / 5;
    pts.push(new THREE.Vector2(r * Math.cos(a), r * Math.sin(a)));
  }
  const g = new THREE.ExtrudeGeometry(new THREE.Shape(pts), { depth: relief, bevelEnabled: false });
  g.rotateY(Math.PI / 2);                                   // the star's face now looks along +x
  if (facing < 0) g.rotateY(Math.PI);
  g.translate(c.x, c.y, c.z);                               // base on the arm face, relief outward
  return g;
}

/** A nose pad: a flattened ellipsoid with half axes [ax, ay, az] at c. */
export function padEllipsoid(THREE, c, [ax, ay, az]) {
  const g = new THREE.SphereGeometry(1, 16, 12); g.scale(ax, ay, az); g.translate(c.x, c.y, c.z); return g;
}

/** A flat print panel (two triangles, UV 0..1) in the plane x = c.x, facing `facing` (+1 / -1), text running along +z
 *  (from the front backwards), centred at c. Not a closed solid (excluded from the outward-face check). */
export function printPanel(THREE, c, width, height, facing) {
  const z0 = c.z - width / 2, z1 = c.z + width / 2, y0 = c.y - height / 2, y1 = c.y + height / 2;
  const pos = [c.x, y0, z0, c.x, y0, z1, c.x, y1, z1, c.x, y1, z0];
  // Seen from inside the frame: a panel facing -x (left arm) has the frame's front on the viewer's RIGHT, a panel facing
  // +x (right arm) has it on the LEFT; u runs left-to-right for the viewer so the text is not mirrored (worked out on
  // paper before the run, 2026-12-17). Winding: the panel's normal points to `facing` (the adapter keeps the x sign).
  // AMENDED 2026-12-17 after the first panel rendered mirrored: glTF puts v = 0 at the TOP of the image (the paper
  // reasoning above missed it); u = 0 at the front end for a panel facing +x, at the back end for one facing -x.
  const uv = facing < 0 ? [1, 1, 0, 1, 0, 0, 1, 0] : [0, 1, 1, 1, 1, 0, 0, 0];
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
  g.setIndex(facing < 0 ? [0, 1, 2, 0, 2, 3] : [0, 2, 1, 0, 3, 2]);
  return g;
}

/** Temple: a rectangle (height up-down, thickness side-to-side) swept along the centre line; flat end caps. */
/** Arm with a SIDE PROFILE (2026-12-17, owner's review: the real arm is curved, the model was straight). pts = stations
 *  along the arm's reference line (mm); ups / downs = distance of the top / bottom edge from that line at each station,
 *  across the arm in its side plane; thickness = side to side. Same corner order and winding as templeSweep. */
export function templeSweepProfile(THREE, pts, ups, downs, thickness) {
  const P = pts.map(([x, y, z]) => new THREE.Vector3(x, y, z));
  const side = new THREE.Vector3(1, 0, 0), verts = [], idx = [];
  for (let i = 0; i < P.length; i++) {
    const t = new THREE.Vector3();
    if (i > 0) t.add(new THREE.Vector3().subVectors(P[i], P[i - 1]).normalize());
    if (i < P.length - 1) t.add(new THREE.Vector3().subVectors(P[i + 1], P[i]).normalize());
    t.normalize();
    const up = new THREE.Vector3().crossVectors(t, side).normalize(), b = side.clone().multiplyScalar(thickness / 2);
    for (const [su, ss] of [[1, 1], [1, -1], [-1, -1], [-1, 1]]) {
      const v = P[i].clone().addScaledVector(up, su > 0 ? ups[i] : -downs[i]).addScaledVector(b, ss); verts.push(v.x, v.y, v.z);
    }
  }
  for (let i = 0; i < P.length - 1; i++) {
    for (let k = 0; k < 4; k++) {
      const a0 = 4 * i + k, a1 = 4 * i + ((k + 1) % 4), b0 = a0 + 4, b1 = a1 + 4;
      idx.push(a0, a1, b0, a1, b1, b0);
    }
  }
  const last = 4 * (P.length - 1);
  idx.push(0, 2, 1, 0, 3, 2);
  idx.push(last, last + 1, last + 2, last, last + 2, last + 3);
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(verts, 3));
  g.setIndex(idx);
  return g;
}

export function templeSweep(THREE, centreLine, height, thickness) {
  const P = centreLine.map(([x, y, z]) => new THREE.Vector3(x, y, z));
  const side = new THREE.Vector3(1, 0, 0);                 // spread 0 (GUESS): the side direction stays across
  const verts = [], idx = [];
  for (let i = 0; i < P.length; i++) {
    const t = new THREE.Vector3();                           // tangent: average of the neighbouring segments
    if (i > 0) t.add(new THREE.Vector3().subVectors(P[i], P[i - 1]).normalize());
    if (i < P.length - 1) t.add(new THREE.Vector3().subVectors(P[i + 1], P[i]).normalize());
    t.normalize();
    const up = new THREE.Vector3().crossVectors(t, side).normalize();   // perpendicular to the path, in the side plane
    const a = up.clone().multiplyScalar(height / 2), b = side.clone().multiplyScalar(thickness / 2);
    for (const [su, ss] of [[1, 1], [1, -1], [-1, -1], [-1, 1]]) {
      const v = P[i].clone().addScaledVector(a, su).addScaledVector(b, ss); verts.push(v.x, v.y, v.z);
    }
  }
  for (let i = 0; i < P.length - 1; i++) {
    for (let k = 0; k < 4; k++) {
      const a0 = 4 * i + k, a1 = 4 * i + ((k + 1) % 4), b0 = a0 + 4, b1 = a1 + 4;
      idx.push(a0, a1, b0, a1, b1, b0);   // order fixed 2026-12-17: the validator found the first order inward (signed volume < 0)
    }
  }
  const last = 4 * (P.length - 1);
  idx.push(0, 2, 1, 0, 3, 2);                                // start cap
  idx.push(last, last + 1, last + 2, last, last + 2, last + 3);   // end cap (flat: render choice)
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(verts, 3));
  g.setIndex(idx);
  return g;
}
