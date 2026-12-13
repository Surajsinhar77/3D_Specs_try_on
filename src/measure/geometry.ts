import * as THREE from 'three';
import type { NormalizedLandmark } from '@mediapipe/tasks-vision';

/**
 * Converts MediaPipe landmarks (normalised image coords plus relative depth) into metric 3D points (mm)
 * in camera space, using the iris as the physical scale reference.
 *
 * Pinhole model: an object of size S mm at distance Z mm spans S·f/Z pixels.
 * So the iris (known diameter in mm, measured in px) gives the mm-per-pixel at the iris plane: s0 = irisMm / irisPx,
 * and the distance of that plane: Z0 = f · s0.
 * Each landmark's depth is offset from Z0 using MediaPipe's relative z (same units as x, i.e. image width).
 *
 * With Z_i = Z0 + dz_i·s0 and Z0 = f·s0, back-projection is linear in s0:
 *   X_i = s0 · (u_i − cx)(1 + dz_i/f),  Y_i = s0 · (v_i − cy)(1 + dz_i/f),  Z_i − Z0 = s0 · dz_i
 * So we work in "corrected pixel" space (u', v', dz) and the iris diameter measured there gives s0 exactly,
 * including off-centre perspective. Lateral sizes depend only on s0, so an error in the assumed focal length
 * mostly affects the reported distance, not the feature sizes.
 */

export const IRIS_RIGHT = { center: 468, ring: [469, 470, 471, 472] } as const; // subject's right eye
export const IRIS_LEFT = { center: 473, ring: [474, 475, 476, 477] } as const;
export const FOREHEAD_CENTER = 151;

export interface ImageGeometry {
  width: number; // px
  height: number; // px
  focalPx: number;
}

/** Focal length in px from the FOV across the image's longer side (square pixels assumed). */
export function focalLengthPx(width: number, height: number, longSideFovDeg: number): number {
  const long = Math.max(width, height);
  return long / 2 / Math.tan(THREE.MathUtils.degToRad(longSideFovDeg / 2));
}

/** Perspective-corrected pixel coordinates relative to the principal point (see header). */
function corrected(lm: NormalizedLandmark, g: ImageGeometry, zRef: number): [number, number, number] {
  const dz = (lm.z - zRef) * g.width;
  const k = 1 + dz / g.focalPx;
  return [(lm.x * g.width - g.width / 2) * k, (lm.y * g.height - g.height / 2) * k, dz];
}

function px3(lm: NormalizedLandmark, g: ImageGeometry): [number, number, number] {
  // MediaPipe z is in roughly the same scale as x (normalised by image width).
  return [lm.x * g.width, lm.y * g.height, lm.z * g.width];
}

function dist3(a: [number, number, number], b: [number, number, number]): number {
  return Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]);
}

/**
 * Horizontal iris diameter in px for one eye. The vertical diameter is unreliable because the eyelids cover it.
 * The ring points come as two opposite pairs; the pair whose vector is more horizontal is used, so this works
 * whatever order the model emits them in. 3D distance compensates for small head turns.
 */
function irisDiameterPx(
  lms: NormalizedLandmark[],
  ring: readonly number[],
  g: ImageGeometry,
  zRef: number,
): number | null {
  const p = ring.map((i) => lms[i]);
  if (p.some((x) => !x)) return null;
  const pairA: [NormalizedLandmark, NormalizedLandmark] = [p[0], p[2]];
  const pairB: [NormalizedLandmark, NormalizedLandmark] = [p[1], p[3]];
  const horiz = (pair: [NormalizedLandmark, NormalizedLandmark]) =>
    Math.abs(pair[0].x - pair[1].x) * g.width - Math.abs(pair[0].y - pair[1].y) * g.height;
  const pair = horiz(pairA) >= horiz(pairB) ? pairA : pairB;
  return dist3(corrected(pair[0], g, zRef), corrected(pair[1], g, zRef));
}

export interface IrisMeasurement {
  /** Mean horizontal iris diameter of both eyes, px. */
  diameterPx: number;
  /** Mean normalised z of both iris centres. */
  zNorm: number;
  /** Relative disagreement between the two eyes (a quality signal). */
  asymmetry: number;
}

export function measureIris(lms: NormalizedLandmark[], g: ImageGeometry): IrisMeasurement | null {
  const rc = lms[IRIS_RIGHT.center];
  const lc = lms[IRIS_LEFT.center];
  if (!rc || !lc) return null;
  const zNorm = (rc.z + lc.z) / 2;
  const r = irisDiameterPx(lms, IRIS_RIGHT.ring, g, zNorm);
  const l = irisDiameterPx(lms, IRIS_LEFT.ring, g, zNorm);
  if (!r || !l) return null;
  const diameterPx = (r + l) / 2;
  return { diameterPx, zNorm, asymmetry: Math.abs(r - l) / diameterPx };
}

export interface MetricFace {
  /** xyz per landmark in mm, camera space (+x right in the raw image, +y down, +z away from camera). */
  points: Float32Array;
  /** Distance from the camera to the iris plane, mm. */
  distanceMm: number;
  /** mm per pixel at the iris plane. */
  mmPerPx: number;
  irisPx: number;
}

export function toMetric(lms: NormalizedLandmark[], g: ImageGeometry, irisMm: number): MetricFace | null {
  const iris = measureIris(lms, g);
  if (!iris || iris.diameterPx < 4) return null;
  const s0 = irisMm / iris.diameterPx;
  const z0 = g.focalPx * s0;
  const points = new Float32Array(lms.length * 3);
  for (let i = 0; i < lms.length; i++) {
    const [u, v, dz] = corrected(lms[i], g, iris.zNorm);
    points[i * 3] = u * s0;
    points[i * 3 + 1] = v * s0;
    points[i * 3 + 2] = z0 + dz * s0;
  }
  return { points, distanceMm: z0, mmPerPx: s0, irisPx: iris.diameterPx };
}

export function pointDistance(points: Float32Array, a: number, b: number): number {
  const ax = a * 3;
  const bx = b * 3;
  return Math.hypot(points[ax] - points[bx], points[ax + 1] - points[bx + 1], points[ax + 2] - points[bx + 2]);
}

export interface HeadPose {
  yawDeg: number;
  pitchDeg: number;
  rollDeg: number;
}

const _m = new THREE.Matrix4();
const _e = new THREE.Euler(0, 0, 0, 'YXZ');

export function poseFromMatrix(matrix: number[] | null): HeadPose | null {
  if (!matrix) return null;
  _m.fromArray(matrix);
  _e.setFromRotationMatrix(_m);
  const d = THREE.MathUtils.radToDeg;
  return { yawDeg: d(_e.y), pitchDeg: d(_e.x), rollDeg: d(_e.z) };
}

/** Eye aperture / eye width; below about 0.12 the eye is closing and the iris landmarks are unreliable. */
export function eyeOpenness(lms: NormalizedLandmark[], g: ImageGeometry): number {
  const ratio = (top: number, bottom: number, outer: number, inner: number) =>
    dist3(px3(lms[top], g), px3(lms[bottom], g)) / Math.max(dist3(px3(lms[outer], g), px3(lms[inner], g)), 1e-3);
  return Math.min(ratio(159, 145, 33, 133), ratio(386, 374, 263, 362));
}
