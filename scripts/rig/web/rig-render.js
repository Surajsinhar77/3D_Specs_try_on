// Renders one test video of the head scan with its ground truth (see render.html).
import { THREE, loadHead, createRenderer, postFile, canvasToPng } from './head-scene.js';

export const W = 640, H = 480, FPS = 30, VFOV = 50;
export const FOCAL = (H / 2) / Math.tan((VFOV / 2) * Math.PI / 180);   // pixels
export const EYE_TARGET_PX = [320, 200];       // where the eye mid-point sits at rest
export const EYE_DIST_PX_AT_REST = 70;         // eye-centre distance in pixels at rest
export const PIVOT = [-0.088, 0.9, 0.2];       // neck joint, head-scan units
export const NECK_BLEND = [-1.7, -0.5];        // below: shoulders (still); above: head (turns)
export const CELL = 8;                         // frame-code cell size, pixels

// ---- motion script v1: 35 s, 1050 frames -------------------------------------------
export const MOTION_V1 = [
  { name: 'still', from: 0, to: 3 },
  { name: 'turn', from: 3, to: 11 },      // yaw 45 sin(2 pi t / 8): left to 45, right to 45
  { name: 'nod', from: 11, to: 17 },      // pitch 25 sin(2 pi t / 6): up 25, down 25
  { name: 'tilt', from: 17, to: 23 },     // roll 20 sin(2 pi t / 6)
  { name: 'nearfar', from: 23, to: 29 },  // nearer to 0.7x, then farther to 1.4x the distance
  { name: 'shake', from: 29, to: 33 },    // yaw 30 sin(2 pi 2 t): 2 shakes a second
  { name: 'still2', from: 33, to: 35 },
];
export const TOTAL_FRAMES_V1 = 35 * FPS;

export function poseAt(frame) {
  const t = frame / FPS;
  const seg = MOTION_V1.find((s) => t >= s.from && t < s.to) || MOTION_V1[MOTION_V1.length - 1];
  const u = t - seg.from;
  const p = { segment: seg.name, yaw: 0, pitch: 0, roll: 0, scale: 1 };
  const s = (period) => Math.sin(2 * Math.PI * u / period);
  if (seg.name === 'turn') p.yaw = 45 * s(8);
  if (seg.name === 'nod') p.pitch = 25 * s(6);
  if (seg.name === 'tilt') p.roll = 20 * s(6);
  if (seg.name === 'nearfar') { const v = s(6); p.scale = v > 0 ? 1 - 0.3 * v : 1 - 0.4 * v; }
  if (seg.name === 'shake') p.yaw = 30 * Math.sin(2 * Math.PI * 2 * u);
  return p;
}

// ---- motion scripts with a hand over the eyes (r15, 2026-12-11): 35 s, 1050 frames --------
// Three hand events. Each: the hand rises from below the picture (RISE s), stays over both
// eyes and the nose bridge (HOLD s), goes back down (LOWER s). The head is still for the
// first 8 s (time for a product to start) and between events.
//   hand-front: the head faces the camera all the time.
//   hand-turn:  the head turns slowly to 15 degrees while the hand is up (event 1 and 3 to
//               the subject's left, event 2 to his right), stays turned 2 s after the hand
//               has gone, then turns back to the front (from T+4 s to T+6 s).
export const HAND_EVENTS_S = [8, 16, 24];
export const HAND_RISE_S = 0.5, HAND_HOLD_S = 0.8, HAND_LOWER_S = 0.5;
export const HAND_TURN_DEG = 15;
export const MOTIONS = ['v1', 'hand-front', 'hand-turn'];
const smooth = (u) => { const v = Math.min(1, Math.max(0, u)); return v * v * (3 - 2 * v); };

export function handPoseAt(frame, motion) {
  const t = frame / FPS;
  const p = { segment: 'still', yaw: 0, pitch: 0, roll: 0, scale: 1, event: 0, handPhase: 'none', handUp: 0 };
  HAND_EVENTS_S.forEach((T, i) => {
    const u = t - T;
    if (u >= 0 && u < HAND_RISE_S) { p.event = i + 1; p.handPhase = 'rise'; p.handUp = smooth(u / HAND_RISE_S); }
    else if (u >= HAND_RISE_S && u < HAND_RISE_S + HAND_HOLD_S) { p.event = i + 1; p.handPhase = 'cover'; p.handUp = 1; }
    else if (u >= HAND_RISE_S + HAND_HOLD_S && u < HAND_RISE_S + HAND_HOLD_S + HAND_LOWER_S) {
      p.event = i + 1; p.handPhase = 'lower'; p.handUp = 1 - smooth((u - HAND_RISE_S - HAND_HOLD_S) / HAND_LOWER_S);
    }
    if (motion === 'hand-turn' && u >= 0 && u < 6) {
      const sign = i === 1 ? -1 : 1;
      // up to 15 degrees between T+0.25 and T+1.75 s, held to T+4 s, back by T+6 s
      const amount = u < 4 ? smooth((u - 0.25) / 1.5) : 1 - smooth((u - 4) / 2);
      p.yaw = sign * HAND_TURN_DEG * amount;
    }
  });
  if (p.handPhase !== 'none') p.segment = p.handPhase;
  else if (Math.abs(p.yaw) > 1e-6) p.segment = 'turn';
  return p;
}

// ---- lighting variants ---------------------------------------------------------------
// Directions are in camera space: +x image right, +y up, +z toward the camera. In a
// camera's (not mirrored) picture the subject's right side is on the image left (-x).
export const VARIANTS = {
  front: { note: 'even front light', ambient: 2.4, lights: [{ dir: [0.15, 0.45, 1], intensity: 2.2 }],
    bg: { gain: 1.0 }, noise: 2.0 },
  dim: { note: 'dim room: the front light at 30%, darker background, more sensor noise',
    ambient: 0.72, lights: [{ dir: [0.15, 0.45, 1], intensity: 0.66 }], bg: { gain: 0.32 }, noise: 7.0 },
  side: { note: "strong light from the subject's right (image left), little fill",
    ambient: 0.25, lights: [{ dir: [-1, 0.25, 0.2], intensity: 6.0 }], bg: { gain: 0.8, sideFrom: 1.15, sideTo: 0.45 },
    noise: 2.5 },
  back: { note: 'bright window behind the head; face lit mostly by weak fill and rim light',
    ambient: 0.9, lights: [{ dir: [0.3, 0.5, -1], intensity: 4.0 }, { dir: [-0.3, 0.5, -1], intensity: 4.0 },
      { dir: [0, 0.3, 1], intensity: 0.35 }], bg: { gain: 1.0, window: true }, noise: 3.0 },
};

// ---- seeded random numbers --------------------------------------------------------------
export function mulberry32(seed) {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6D2B79F5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

// ---- background: a plain room wall, the same in every frame ------------------------------
export function makeBackground(variant) {
  const canvas = document.createElement('canvas');
  canvas.width = W; canvas.height = H;
  const g = canvas.getContext('2d');
  const wall = g.createLinearGradient(0, 0, 0, H);
  wall.addColorStop(0, '#bdb4a7'); wall.addColorStop(1, '#9f968a');
  g.fillStyle = wall; g.fillRect(0, 0, W, H);
  const rnd = mulberry32(20261211);
  for (let i = 0; i < 40; i++) {           // soft blotches so the wall is not flat
    g.fillStyle = `rgba(${90 + rnd() * 60},${80 + rnd() * 50},${70 + rnd() * 40},0.05)`;
    g.beginPath(); g.arc(rnd() * W, rnd() * H, 20 + rnd() * 70, 0, 2 * Math.PI); g.fill();
  }
  // door on the left
  g.fillStyle = '#6f553d'; g.fillRect(28, 58, 128, H - 58);
  g.fillStyle = '#8a6c50'; g.fillRect(38, 68, 108, H - 68);
  g.strokeStyle = '#5c4632'; g.lineWidth = 3;
  g.strokeRect(50, 84, 84, 150); g.strokeRect(50, 256, 84, 210);
  g.fillStyle = '#d8c690'; g.fillRect(128, 270, 10, 26);          // handle
  // light switch
  g.fillStyle = '#e8e4dc'; g.fillRect(176, 236, 18, 28);
  g.fillStyle = '#b9b4aa'; g.fillRect(182, 244, 6, 12);
  // picture on the right
  g.fillStyle = '#3b3530'; g.fillRect(470, 66, 136, 104);
  g.fillStyle = '#d9d2c0'; g.fillRect(478, 74, 120, 88);
  g.fillStyle = '#5f7f9a'; g.fillRect(478, 120, 120, 42);
  g.fillStyle = '#c96f4a'; g.beginPath(); g.arc(560, 102, 15, 0, 2 * Math.PI); g.fill();
  g.fillStyle = '#4c6b3a'; g.beginPath(); g.moveTo(482, 140); g.lineTo(520, 100); g.lineTo(556, 142); g.fill();
  // shelf with books, lower right
  g.fillStyle = '#5a4634'; g.fillRect(440, 330, 200, 10);
  const colours = ['#7a2e2e', '#2e4f7a', '#c9a227', '#3d6b47', '#6b3d6b', '#b85c38', '#2f2f2f', '#8f8f6e'];
  let x = 450;
  for (let i = 0; i < 12; i++) {
    const w = 9 + Math.floor(rnd() * 9), h = 46 + Math.floor(rnd() * 26);
    g.fillStyle = colours[i % colours.length]; g.fillRect(x, 330 - h, w, h);
    x += w + 2;
  }
  g.fillStyle = '#5a4634'; g.fillRect(440, 420, 200, 10);
  g.fillStyle = '#c8bfae'; g.fillRect(470, 380, 40, 40);            // a box on the lower shelf
  g.fillStyle = '#9e8f78'; g.fillRect(530, 392, 60, 28);
  const bg = VARIANTS[variant].bg;
  if (bg.window) {                         // a bright window behind the head
    g.fillStyle = '#f6f7f8'; g.fillRect(196, 30, 248, 330);
    g.fillStyle = '#d9dcdf'; g.fillRect(316, 30, 8, 330); g.fillRect(196, 190, 248, 8);
    g.strokeStyle = '#cfd3d6'; g.lineWidth = 6; g.strokeRect(196, 30, 248, 330);
  }
  const data = g.getImageData(0, 0, W, H);
  const d = data.data;
  for (let y = 0; y < H; y++) {
    for (let x2 = 0; x2 < W; x2++) {
      let gain = bg.gain;
      if (bg.sideFrom !== undefined) gain *= bg.sideFrom + (bg.sideTo - bg.sideFrom) * (x2 / (W - 1));
      const i = (y * W + x2) * 4;
      d[i] = Math.min(255, d[i] * gain); d[i + 1] = Math.min(255, d[i + 1] * gain);
      d[i + 2] = Math.min(255, d[i + 2] * gain);
    }
  }
  g.putImageData(data, 0, 0);
  return canvas;
}

// ---- frame-number code ---------------------------------------------------------------------
// 11 bits of frame number (most significant first) + 1 even-parity bit = 12 bits b.
// Cells (1 = white, 0 = black): [1,0, b..., reversed b..., 0,1] = 28 cells, the same read
// from either end, so a mirrored picture reads the same. Three copies: a strip at the top
// centre, and a column at the middle of each side edge (columns read top to bottom).
export function codeCells(frame) {
  const bits = [];
  for (let i = 10; i >= 0; i--) bits.push((frame >> i) & 1);
  bits.push(bits.reduce((a, b) => a ^ b, 0));
  return [1, 0, ...bits, ...bits.slice().reverse(), 0, 1];
}
export const CODE_LAYOUT = {
  cells: 28, cell: CELL,
  top: { x: (W - 28 * CELL) / 2, y: 4, horizontal: true },
  left: { x: 4, y: (H - 28 * CELL) / 2, horizontal: false },
  right: { x: W - 4 - CELL, y: (H - 28 * CELL) / 2, horizontal: false },
  border: 2, borderGrey: 128,
};
export function drawCode(d, frame) {
  const cells = codeCells(frame);
  const set = (x, y, v) => { const i = (y * W + x) * 4; d[i] = v; d[i + 1] = v; d[i + 2] = v; d[i + 3] = 255; };
  for (const key of ['top', 'left', 'right']) {
    const p = CODE_LAYOUT[key];
    const len = 28 * CELL;
    const bw = p.horizontal ? len : CELL, bh = p.horizontal ? CELL : len;
    for (let y = p.y - 2; y < p.y + bh + 2; y++) for (let x = p.x - 2; x < p.x + bw + 2; x++) set(x, y, 128);
    cells.forEach((c, k) => {
      const x0 = p.horizontal ? p.x + k * CELL : p.x, y0 = p.horizontal ? p.y : p.y + k * CELL;
      for (let y = y0; y < y0 + CELL; y++) for (let x = x0; x < x0 + CELL; x++) set(x, y, c ? 255 : 0);
    });
  }
}

// ---- the head, turning on its neck ----------------------------------------------------------
export class Head {
  constructor(mesh) {
    this.mesh = mesh;
    const geo = mesh.geometry;
    this.base = geo.attributes.position.array.slice();
    this.baseNormal = geo.attributes.normal.array.slice();
    const n = this.base.length / 3;
    this.weight = new Float32Array(n);
    for (let i = 0; i < n; i++) {
      const y = this.base[i * 3 + 1];
      const t = Math.min(1, Math.max(0, (y - NECK_BLEND[0]) / (NECK_BLEND[1] - NECK_BLEND[0])));
      this.weight[i] = t * t * (3 - 2 * t);
    }
    this.pivot = new THREE.Vector3(...PIVOT);
  }
  // q: head rotation; places the scan so that the pivot is at pivotWorld.
  pose(q, pivotWorld) {
    const geo = this.mesh.geometry;
    const pos = geo.attributes.position.array, nor = geo.attributes.normal.array;
    const v = new THREE.Vector3(), qq = new THREE.Quaternion(), id = new THREE.Quaternion();
    for (let i = 0; i < this.weight.length; i++) {
      const w = this.weight[i];
      const k = i * 3;
      if (w <= 0) {
        pos[k] = this.base[k]; pos[k + 1] = this.base[k + 1]; pos[k + 2] = this.base[k + 2];
        nor[k] = this.baseNormal[k]; nor[k + 1] = this.baseNormal[k + 1]; nor[k + 2] = this.baseNormal[k + 2];
        continue;
      }
      if (w >= 1) qq.copy(q); else qq.copy(id).slerp(q, w);
      v.set(this.base[k] - this.pivot.x, this.base[k + 1] - this.pivot.y, this.base[k + 2] - this.pivot.z)
        .applyQuaternion(qq).add(this.pivot);
      pos[k] = v.x; pos[k + 1] = v.y; pos[k + 2] = v.z;
      v.set(this.baseNormal[k], this.baseNormal[k + 1], this.baseNormal[k + 2]).applyQuaternion(qq);
      nor[k] = v.x; nor[k + 1] = v.y; nor[k + 2] = v.z;
    }
    geo.attributes.position.needsUpdate = true;
    geo.attributes.normal.needsUpdate = true;
    geo.computeBoundingSphere();
    geo.computeBoundingBox();
    this.mesh.position.copy(pivotWorld).sub(this.pivot);
    this.mesh.updateMatrixWorld(true);
  }
}

export { THREE, loadHead, createRenderer, postFile, canvasToPng };
