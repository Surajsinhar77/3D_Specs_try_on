// A clean spectacle frame made in code (r17): two rims, bridge, end pieces, two arms, lenses.
// Sizes in millimetres; the page scales it by the shopper's eye distance (63 mm assumed).
// Local axes: x = to the wearer's left (image right in a camera picture that is not mirrored),
// y = up, z = out of the face toward the camera. Origin = middle between the lens centres, on
// the front plane of the frame. Arms go toward -z (to the ears).
import * as THREE from 'three';

export const MM = Object.freeze({
  lensW: 50, lensH: 40, corner: 13, rim: 4.5, depth: 4.2,
  bridge: 18,
  hingeX: 66, hingeY: 9, hingeZ: -3,
  armLen: 108, earLen: 34, earDropDeg: 28, splayDeg: 4, armW: 3.0, armH: 5.0,
  eyeDist: 63,             // eye-centre distance the model is drawn for
});

function roundedRect(shape, w, h, r) {
  const x = -w / 2, y = -h / 2;
  shape.moveTo(x + r, y);
  shape.lineTo(x + w - r, y);
  shape.quadraticCurveTo(x + w, y, x + w, y + r);
  shape.lineTo(x + w, y + h - r);
  shape.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
  shape.lineTo(x + r, y + h);
  shape.quadraticCurveTo(x, y + h, x, y + h - r);
  shape.lineTo(x, y + r);
  shape.quadraticCurveTo(x, y, x + r, y);
  return shape;
}

// A soft room light map for reflections, drawn in code (no picture file).
export function makeEnvironment(renderer) {
  const c = document.createElement('canvas');
  c.width = 256; c.height = 128;
  const g = c.getContext('2d');
  const sky = g.createLinearGradient(0, 0, 0, 128);
  sky.addColorStop(0, '#ffffff'); sky.addColorStop(0.45, '#c9ccd0');
  sky.addColorStop(0.55, '#6e6a66'); sky.addColorStop(1, '#2a2826');
  g.fillStyle = sky; g.fillRect(0, 0, 256, 128);
  g.fillStyle = '#ffffff';
  g.fillRect(100, 18, 56, 26);           // a window / ceiling light in front
  g.fillRect(20, 30, 30, 40);
  g.fillRect(200, 30, 30, 40);
  const tex = new THREE.CanvasTexture(c);
  tex.mapping = THREE.EquirectangularReflectionMapping;
  tex.colorSpace = THREE.SRGBColorSpace;
  const pmrem = new THREE.PMREMGenerator(renderer);
  const env = pmrem.fromEquirectangular(tex).texture;
  pmrem.dispose(); tex.dispose();
  return env;
}

export function buildGlasses({ frameColor = 0x151515, lensTint = 0x8fa3b8 } = {}) {
  const group = new THREE.Group();
  group.name = 'glasses';
  const frameMat = new THREE.MeshStandardMaterial({ color: frameColor, roughness: 0.22, metalness: 0.05, envMapIntensity: 1.2 });
  const lensMat = new THREE.MeshStandardMaterial({
    color: lensTint, roughness: 0.04, metalness: 0.0, transparent: true, opacity: 0.16,
    envMapIntensity: 1.6, depthWrite: false,
  });
  const lensCX = MM.bridge / 2 + MM.lensW / 2;

  for (const side of [-1, 1]) {
    // rim: outer rounded rectangle with the lens opening cut out, extruded front to back
    const outer = roundedRect(new THREE.Shape(), MM.lensW + 2 * MM.rim, MM.lensH + 2 * MM.rim, MM.corner + MM.rim * 0.6);
    outer.holes.push(roundedRect(new THREE.Path(), MM.lensW, MM.lensH, MM.corner));
    const rimGeo = new THREE.ExtrudeGeometry(outer, {
      depth: MM.depth, bevelEnabled: true, bevelThickness: 0.7, bevelSize: 0.7, bevelSegments: 2, curveSegments: 10,
    });
    rimGeo.translate(0, 0, -MM.depth);
    const rim = new THREE.Mesh(rimGeo, frameMat);
    rim.position.set(side * lensCX, 0, 0);
    group.add(rim);
    // lens: a thin plate in the opening
    const lensGeo = new THREE.ShapeGeometry(roundedRect(new THREE.Shape(), MM.lensW, MM.lensH, MM.corner), 10);
    const lens = new THREE.Mesh(lensGeo, lensMat);
    lens.position.set(side * lensCX, 0, -MM.depth / 2);
    lens.renderOrder = 2;
    group.add(lens);
    // end piece (hinge block)
    const end = new THREE.Mesh(new THREE.BoxGeometry(6, 10, 7), frameMat);
    end.position.set(side * (lensCX + MM.lensW / 2 + MM.rim + 1.5), MM.hingeY, -3.5);
    group.add(end);
    // arm: straight part, then the part that bends down behind the ear
    const arm = new THREE.Group();
    arm.position.set(side * MM.hingeX, MM.hingeY, MM.hingeZ - 3);
    arm.rotation.y = side * MM.splayDeg * Math.PI / 180;   // splay outward a little
    const straight = new THREE.Mesh(new THREE.BoxGeometry(MM.armW, MM.armH, MM.armLen), frameMat);
    straight.position.set(0, 0, -MM.armLen / 2);
    arm.add(straight);
    const ear = new THREE.Group();
    ear.position.set(0, 0, -MM.armLen);
    ear.rotation.x = -MM.earDropDeg * Math.PI / 180;       // tip goes down
    const tip = new THREE.Mesh(new THREE.BoxGeometry(MM.armW, MM.armH * 0.8, MM.earLen), frameMat);
    tip.position.set(0, 0, -MM.earLen / 2);
    ear.add(tip);
    arm.add(ear);
    group.add(arm);
  }
  // bridge: a curved bar between the rims
  const curve = new THREE.QuadraticBezierCurve3(
    new THREE.Vector3(-MM.bridge / 2 - 1, 7, -MM.depth / 2),
    new THREE.Vector3(0, 12.5, -MM.depth / 2 + 0.5),
    new THREE.Vector3(MM.bridge / 2 + 1, 7, -MM.depth / 2));
  group.add(new THREE.Mesh(new THREE.TubeGeometry(curve, 16, 2.2, 10, false), frameMat));
  group.traverse((o) => { if (o.isMesh && o.material === frameMat) o.renderOrder = 1; });

  // points the shopper can grab (local mm): the two hinges and, for glasses lying free, the bridge
  const grab = {
    hinge_r: new THREE.Vector3(-MM.hingeX, MM.hingeY, MM.hingeZ),   // wearer's right
    hinge_l: new THREE.Vector3(MM.hingeX, MM.hingeY, MM.hingeZ),    // wearer's left
    bridge: new THREE.Vector3(0, 10, 0),
  };
  return { group, grab, frameMat, lensMat };
}

// A head-shaped occluder (depth only, draws no colour): hides the parts of the arms that go
// behind the head. In glasses-local mm, so it moves and scales with the glasses on the face.
export function buildHeadOccluder() {
  const geo = new THREE.SphereGeometry(1, 32, 20);
  const mat = new THREE.MeshBasicMaterial({ colorWrite: false });
  const mesh = new THREE.Mesh(geo, mat);
  mesh.scale.set(70, 105, 96);               // half width, half height, half depth (mm)
  mesh.position.set(0, 18, -104);            // centre behind the eyes
  mesh.renderOrder = 0;
  return mesh;
}

// A hand occluder from the 21 hand points (depth only): spheres at the joints and cylinders
// along the bones, so the real fingers in the picture show in front of the glasses.
export const HAND_BONES = [
  [0, 1], [1, 2], [2, 3], [3, 4], [0, 5], [5, 6], [6, 7], [7, 8], [5, 9], [9, 10], [10, 11], [11, 12],
  [9, 13], [13, 14], [14, 15], [15, 16], [13, 17], [0, 17], [17, 18], [18, 19], [19, 20],
];
export class HandOccluder {
  constructor() {
    const mat = new THREE.MeshBasicMaterial({ colorWrite: false });
    this.joints = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 12, 8), mat, 21);
    this.bones = new THREE.InstancedMesh(new THREE.CylinderGeometry(1, 1, 1, 12, 1, true), mat, HAND_BONES.length);
    // the palm: a flat fan between wrist and knuckles
    this.palmGeo = new THREE.BufferGeometry();
    this.palmPos = new Float32Array(6 * 3 * 3);
    this.palmGeo.setAttribute('position', new THREE.BufferAttribute(this.palmPos, 3));
    this.palm = new THREE.Mesh(this.palmGeo, new THREE.MeshBasicMaterial({ colorWrite: false, side: THREE.DoubleSide }));
    this.group = new THREE.Group();
    this.group.add(this.joints, this.bones, this.palm);
    for (const m of [this.joints, this.bones, this.palm]) { m.renderOrder = -1; m.frustumCulled = false; }
    this.group.visible = false;
    this._m = new THREE.Matrix4(); this._q = new THREE.Quaternion(); this._v = new THREE.Vector3();
    this._s = new THREE.Vector3(); this._up = new THREE.Vector3(0, 1, 0);
  }
  // pts: 21 THREE.Vector3 in scene units (pixels); z is set by the caller (in front of the glasses)
  update(pts, radius) {
    if (!pts) { this.group.visible = false; return; }
    this.group.visible = true;
    for (let i = 0; i < 21; i++) {
      const r = i === 0 ? radius * 1.6 : radius * (i % 4 === 0 ? 0.9 : 1.05);
      this._m.compose(pts[i], this._q.identity(), this._s.set(r, r, r));
      this.joints.setMatrixAt(i, this._m);
    }
    HAND_BONES.forEach(([a, b], k) => {
      const d = this._v.subVectors(pts[b], pts[a]);
      const len = d.length() || 1e-3;
      this._q.setFromUnitVectors(this._up, d.clone().divideScalar(len));
      const mid = pts[a].clone().add(pts[b]).multiplyScalar(0.5);
      this._m.compose(mid, this._q, this._s.set(radius, len, radius));
      this.bones.setMatrixAt(k, this._m);
    });
    this.joints.instanceMatrix.needsUpdate = true;
    this.bones.instanceMatrix.needsUpdate = true;
    const fan = [[0, 1, 5], [0, 5, 9], [0, 9, 13], [0, 13, 17], [1, 2, 5], [5, 9, 13]];
    fan.forEach((tri, t) => tri.forEach((j, k) => {
      this.palmPos[(t * 3 + k) * 3] = pts[j].x; this.palmPos[(t * 3 + k) * 3 + 1] = pts[j].y;
      this.palmPos[(t * 3 + k) * 3 + 2] = pts[j].z;
    }));
    this.palmGeo.attributes.position.needsUpdate = true;
    this.palmGeo.computeBoundingSphere();
  }
}
