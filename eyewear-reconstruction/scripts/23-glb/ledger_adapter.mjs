// ADAPTER (research/23-glb.md 8): the ONE place that converts ledger space to model space.
// Ledger (final-29.json): millimetres; origin = nose-rest point; +x = wearer's left; +y = up; +z = backwards from the front face.
// Model (glTF / try-on app, glassesFactory.ts header): metres; same origin; +X = wearer's left; +Y = up; +Z = toward the camera.
// So: X = x / 1000, Y = y / 1000, Z = -z / 1000. The z flip mirrors space, so triangle winding is reversed here too,
// keeping faces pointing outward. No other module converts units or axes.

export const MM_TO_M = 0.001;

export function toModelPoint([x, y, z = 0]) {
  return [x * MM_TO_M, y * MM_TO_M, -z * MM_TO_M];
}

/** Converts a geometry built in ledger millimetres (x, y, z backwards) to model space, in place. */
export function adaptGeometry(geo) {
  const p = geo.attributes.position;
  for (let i = 0; i < p.count; i++) {
    const [X, Y, Z] = toModelPoint([p.getX(i), p.getY(i), p.getZ(i)]);
    p.setXYZ(i, X, Y, Z);
  }
  p.needsUpdate = true;
  if (geo.index) {                                   // reverse winding: (a, b, c) -> (a, c, b)
    const ix = geo.index;
    for (let t = 0; t < ix.count; t += 3) {
      const b = ix.getX(t + 1); ix.setX(t + 1, ix.getX(t + 2)); ix.setX(t + 2, b);
    }
    ix.needsUpdate = true;
  } else {
    for (let t = 0; t < p.count; t += 3) {
      const bx = p.getX(t + 1), by = p.getY(t + 1), bz = p.getZ(t + 1);
      p.setXYZ(t + 1, p.getX(t + 2), p.getY(t + 2), p.getZ(t + 2)); p.setXYZ(t + 2, bx, by, bz);
    }
  }
  geo.deleteAttribute('normal');
  geo.computeVertexNormals();
  geo.computeBoundingBox();
  return geo;
}

/** Lens outline uv (v downwards, right lens on the image left, lens part note) -> ledger mm points around a centre. */
export function uvToMm(uv, [cx, cy], w, h) {
  return uv.map(([u, v]) => [cx + (u - 0.5) * w, cy + (0.5 - v) * h]);
}
