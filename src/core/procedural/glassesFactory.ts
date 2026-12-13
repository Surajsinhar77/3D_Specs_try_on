import * as THREE from 'three';
import type { CatalogItem, FrameStyle } from '../../types/eyewear';

/**
 * Procedural eyewear, used to test tracking and alignment without .glb asset bugs.
 *
 * Local space ("eye-span units": 1 = distance between the outer eye corners):
 *   origin = nose bridge pivot (landmark #168), +X = wearer's left in camera space,
 *   +Y = up, +Z = toward the camera; temple arms extend toward -Z.
 * The front of the frame is normalised to FRAME_WIDTH.
 */
export const FRAME_WIDTH = 1.5;

const LENS_CENTER_Y = -0.12;
const BRIDGE_GAP = 0.17;
export const TEMPLE_SPLAY_DEG = 7;

interface StyleSpec {
  halfW: number;
  halfH: number;
  rimThickness: number;
  rimDepth: number;
  outline: (t: number, a: number, b: number) => THREE.Vector2;
  doubleBridge?: boolean;
}

function superellipse(t: number, a: number, b: number, n: number): THREE.Vector2 {
  const c = Math.cos(t);
  const s = Math.sin(t);
  const e = 2 / n;
  return new THREE.Vector2(a * Math.sign(c) * Math.abs(c) ** e, b * Math.sign(s) * Math.abs(s) ** e);
}

// Outlines are for the lens on the +X side, centred at its own origin; +x points to the outer (temple) edge.
const STYLES: Record<FrameStyle, StyleSpec> = {
  round: {
    halfW: 0.25,
    halfH: 0.25,
    rimThickness: 0.035,
    rimDepth: 0.03,
    outline: (t, a, b) => new THREE.Vector2(a * Math.cos(t), b * Math.sin(t)),
  },
  wayfarer: {
    halfW: 0.3,
    halfH: 0.19,
    rimThickness: 0.055,
    rimDepth: 0.045,
    outline: (t, a, b) => {
      const p = superellipse(t, a, b, 4);
      p.x *= 1 + 0.12 * (p.y / b); // wider at the top
      if (p.y > 0) p.y += 0.04 * (p.x / a); // outer-top corner lifted
      return p;
    },
  },
  aviator: {
    halfW: 0.3,
    halfH: 0.25,
    rimThickness: 0.022,
    rimDepth: 0.02,
    doubleBridge: true,
    outline: (t, a, b) => {
      const p = superellipse(t, a, b, 2.4);
      if (p.y > 0) p.y *= 0.75; // flat brow line
      else p.y *= 1.15 - 0.3 * (p.x / a); // teardrop, deeper toward the nose
      return p;
    },
  },
};

function lensPoints(spec: StyleSpec, mirror: boolean, segments = 64): THREE.Vector2[] {
  const pts: THREE.Vector2[] = [];
  for (let i = 0; i < segments; i++) {
    const t = (i / segments) * Math.PI * 2;
    const p = spec.outline(t, spec.halfW, spec.halfH);
    if (mirror) p.x = -p.x;
    pts.push(p);
  }
  if (mirror) pts.reverse(); // keep counter-clockwise winding
  return pts;
}

function offsetOutward(pts: THREE.Vector2[], d: number): THREE.Vector2[] {
  return pts.map((p) => p.clone().multiplyScalar(1 + d / Math.max(p.length(), 1e-3)));
}

export function createProceduralGlasses(item: CatalogItem): THREE.Group {
  const spec = STYLES[item.style] ?? STYLES.wayfarer;

  const frameMat = new THREE.MeshStandardMaterial({
    color: item.frameColor,
    metalness: item.metalness,
    roughness: item.roughness,
  });
  const lensMat = new THREE.MeshStandardMaterial({
    color: item.lensColor,
    metalness: 0,
    roughness: 0.05,
    transparent: true,
    opacity: item.lensOpacity,
    depthWrite: false,
    side: THREE.DoubleSide,
  });

  const root = new THREE.Group();
  root.name = `glasses:${item.id}`;
  const front = new THREE.Group();
  root.add(front);

  const lensCenterX = BRIDGE_GAP / 2 + spec.halfW;

  for (const side of [1, -1] as const) {
    const inner = lensPoints(spec, side === -1);
    const outer = offsetOutward(inner, spec.rimThickness);

    const rimShape = new THREE.Shape(outer);
    rimShape.holes.push(new THREE.Path(inner));
    const rimGeo = new THREE.ExtrudeGeometry(rimShape, {
      depth: spec.rimDepth,
      bevelEnabled: true,
      bevelThickness: spec.rimDepth * 0.3,
      bevelSize: spec.rimThickness * 0.25,
      bevelSegments: 2,
      curveSegments: 8,
    });
    rimGeo.translate(0, 0, -spec.rimDepth / 2);
    const rim = new THREE.Mesh(rimGeo, frameMat);
    rim.position.set(side * lensCenterX, LENS_CENTER_Y, 0);
    front.add(rim);

    const lens = new THREE.Mesh(new THREE.ShapeGeometry(new THREE.Shape(inner)), lensMat);
    lens.position.set(side * lensCenterX, LENS_CENTER_Y, -0.005);
    lens.renderOrder = 2;
    front.add(lens);
  }

  // Bridge(s)
  const bridgeRadius = spec.rimThickness * 0.45;
  const innerEdge = BRIDGE_GAP / 2 + spec.rimThickness * 0.3;
  const addBridge = (y: number, arch: number) => {
    const curve = new THREE.QuadraticBezierCurve3(
      new THREE.Vector3(-innerEdge, y, 0),
      new THREE.Vector3(0, y + arch, 0.02),
      new THREE.Vector3(innerEdge, y, 0),
    );
    front.add(new THREE.Mesh(new THREE.TubeGeometry(curve, 16, bridgeRadius, 8), frameMat));
  };
  addBridge(LENS_CENTER_Y + spec.halfH * 0.35, 0.05);
  if (spec.doubleBridge) {
    const topY = LENS_CENTER_Y + spec.halfH * 0.75 + spec.rimThickness;
    const curve = new THREE.LineCurve3(
      new THREE.Vector3(-innerEdge - 0.04, topY, 0),
      new THREE.Vector3(innerEdge + 0.04, topY, 0),
    );
    front.add(new THREE.Mesh(new THREE.TubeGeometry(curve, 4, bridgeRadius, 8), frameMat));
  }

  // Normalise the front width before adding temples, so the hinges land at ±FRAME_WIDTH/2.
  const box = new THREE.Box3().setFromObject(front);
  const k = FRAME_WIDTH / (box.max.x - box.min.x);
  front.scale.setScalar(k);

  const hingeX = FRAME_WIDTH / 2;
  const hingeY = (LENS_CENTER_Y + spec.halfH * 0.55) * k;
  const armW = Math.max(spec.rimThickness * 0.6, 0.02);
  const armH = Math.max(spec.rimThickness, 0.035);
  // ~10 cm hinge-to-ear and ~4 cm ear bend, for an eye span of ~9 cm.
  const armLen = 1.12;
  const tipLen = 0.4;
  const tipAngle = THREE.MathUtils.degToRad(30);
  // Temples splay outward so they run along the sides of the head (the head is wider at the ears
  // than at the hinges) instead of cutting across the cheeks.
  const splay = THREE.MathUtils.degToRad(TEMPLE_SPLAY_DEG);

  for (const side of [1, -1] as const) {
    const endPiece = new THREE.Mesh(new THREE.BoxGeometry(0.05, armH * 1.3, 0.07), frameMat);
    endPiece.position.set(side * (hingeX - 0.02), hingeY, -0.03);
    root.add(endPiece);

    const temple = new THREE.Group();
    temple.position.set(side * hingeX, hingeY, -0.06);
    temple.rotation.y = -side * splay; // rotating about Y swings the -Z arm toward ±X
    const arm = new THREE.Mesh(new THREE.BoxGeometry(armW, armH, armLen), frameMat);
    arm.position.z = -armLen / 2;
    temple.add(arm);

    const tip = new THREE.Mesh(new THREE.BoxGeometry(armW, armH * 0.8, tipLen), frameMat);
    const tipPivot = new THREE.Group();
    tipPivot.position.z = -armLen;
    tipPivot.rotation.x = -tipAngle; // bend down behind the ear
    tip.position.z = -tipLen / 2;
    tipPivot.add(tip);
    temple.add(tipPivot);
    root.add(temple);
  }

  return root;
}

/** Frees every geometry, material and texture under `obj`. Call before removing a frame. */
export function disposeObject(obj: THREE.Object3D): void {
  obj.traverse((child) => {
    const mesh = child as THREE.Mesh;
    if (mesh.geometry) mesh.geometry.dispose();
    const material = mesh.material as THREE.Material | THREE.Material[] | undefined;
    if (!material) return;
    for (const mat of Array.isArray(material) ? material : [material]) {
      for (const value of Object.values(mat)) {
        if (value instanceof THREE.Texture) value.dispose();
      }
      mat.dispose();
    }
  });
}
