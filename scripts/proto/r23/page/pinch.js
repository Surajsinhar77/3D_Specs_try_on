// Reading the pinch from the 21 hand points (r18, version 3). Pure: no DOM, no three.js, so the
// page (app.js) and the replay tool in Node (scripts/proto/replay-gesture.mjs) use the same code.
//
// img: 21 points [x, y, z] in picture pixels (MediaPipe's normalised points times the picture
//      width / height; z times the width), wrl: 21 points [x, y, z] of the tracker's 3D "world"
//      points (metres or millimetres: only ratios and angles are used).
//
// Why version 3 reads the pinch differently (design data, r18 write-up section 4): next to the
// face the tracker's 3D points put thumb tip and index tip apart while the pinch is closed;
// version 2's measure (3D tip distance over palm length) read 183 of 716 closed pictures next to
// the face as open. The 2D tip distance in the picture, over the hand's 2D size, read none of them
// open. One cue alone is not trusted: three cues vote.
const d3 = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]);
const d2 = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1]);
function bend(a, i, j, k) {     // how much the finger bends at joint j, degrees (0 = straight)
  const u = [a[i][0] - a[j][0], a[i][1] - a[j][1], a[i][2] - a[j][2]];
  const v = [a[k][0] - a[j][0], a[k][1] - a[j][1], a[k][2] - a[j][2]];
  const c = (u[0] * v[0] + u[1] * v[1] + u[2] * v[2]) / (Math.hypot(...u) * Math.hypot(...v) + 1e-9);
  return 180 - Math.acos(Math.max(-1, Math.min(1, c))) * 180 / Math.PI;
}

// Returns the cues (names as in scripts/proto/pinch_cues.py):
//   r_v2     version 2's measure: 3D thumb tip to index tip over wrist to middle knuckle
//   r3_min   3D: the smallest of thumb tip-index tip, thumb tip-index last joint, thumb last
//            joint-index tip, over the mean of 6 hand bones
//   r2_min   the same three pairs in the picture (2D), over the hand's 2D size (mean of 4 palm lines)
//   idxBend  index finger bend at its two middle joints, degrees (3D)
//   edgePx   distance of the hand's nearest point to the picture's edge (negative = outside)
//   pinch    the point between thumb tip and index tip, picture pixels
export function pinchCues(img, wrl, W, H) {
  const size3 = (d3(wrl[0], wrl[5]) + d3(wrl[5], wrl[17]) + d3(wrl[0], wrl[17]) + d3(wrl[0], wrl[9]) +
    d3(wrl[5], wrl[6]) + d3(wrl[9], wrl[10])) / 6;
  const size2 = (d2(img[0], img[5]) + d2(img[5], img[17]) + d2(img[0], img[17]) + d2(img[0], img[9])) / 4;
  let edge = 1e9;
  for (const p of img) edge = Math.min(edge, p[0], p[1], W - p[0], H - p[1]);
  return {
    r_v2: d3(wrl[4], wrl[8]) / Math.max(1e-9, d3(wrl[0], wrl[9])),
    r3_min: Math.min(d3(wrl[4], wrl[8]), d3(wrl[4], wrl[7]), d3(wrl[3], wrl[8])) / Math.max(1e-9, size3),
    r2_min: Math.min(d2(img[4], img[8]), d2(img[4], img[7]), d2(img[3], img[8])) / Math.max(1e-9, size2),
    idxBend: bend(wrl, 5, 6, 7) + bend(wrl, 6, 7, 8),
    edgePx: edge,
    pinch: [(img[4][0] + img[8][0]) / 2, (img[4][1] + img[8][1]) / 2],
  };
}

// Version 3 reading of one picture: 'closed', 'open' or 'unsure'. Three cues vote (2 of 3
// decide); a hand within edgeMarginPx of the picture's edge (partly out of the picture) is
// 'unsure' ("do nothing when unsure": the state machine keeps what it had). Limits chosen on the
// design data (r18 write-up section 4); each cue has a band between closed and open where it
// does not vote.
export const READ_DEFAULTS = Object.freeze({
  r2Closed: 0.33, r2Open: 0.45, r3Closed: 0.40, r3Open: 0.50, bendClosed: 55, bendOpen: 45, edgeMarginPx: 12,
});
export function pinchRead(c, o = READ_DEFAULTS) {
  if (c.edgePx < o.edgeMarginPx) return 'unsure';
  const closed = (c.r2_min < o.r2Closed) + (c.r3_min < o.r3Closed) + (c.idxBend > o.bendClosed);
  const open = (c.r2_min > o.r2Open) + (c.r3_min > o.r3Open) + (c.idxBend < o.bendOpen);
  if (closed >= 2) return 'closed';
  if (open >= 2) return 'open';
  return 'unsure';
}
