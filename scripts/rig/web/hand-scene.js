// A hand (with forearm) that covers the eyes of the head scan, for the r15 hand videos.
// Hand model: WebXR Input Profiles "generic-hand" right.glb, MIT licence, Copyright (c) 2019
// Amazon (work/downloads/webxr-generic-hand/, served under /hand/ by server.js). The model is
// in metres; its 25 joints are all direct children of "Armature" (no joint hierarchy), so a
// finger is bent here by moving the later joints of its chain by hand.
import { THREE } from './head-scene.js';
import { GLTFLoader } from '/gl/vendor/GLTFLoader.js';

// head-scan units per metre: eye-centre distance 1.1613 units taken as 63 mm (an assumed
// adult average; the scan's real size is not known)
export const UNITS_PER_M = 1.1613 / 0.063;
export const SKIN = 0xcf9f88;

const FINGERS = ['index-finger', 'middle-finger', 'ring-finger', 'pinky-finger'];
const CHAIN = ['metacarpal', 'phalanx-proximal', 'phalanx-intermediate', 'phalanx-distal', 'tip'];

export async function loadHand() {
  const gltf = await new GLTFLoader().loadAsync('/hand/right.glb');
  let skinned = null;
  const bones = {};
  gltf.scene.traverse((o) => {
    if (o.isSkinnedMesh && !skinned) skinned = o;
    if (o.isBone) bones[o.name] = o;
  });
  return { root: gltf.scene, skinned, bones };
}

// Rotate joint chain[k..] about joint chain[k]'s origin by quaternion d (armature space).
function rotateChain(bones, chain, k, d) {
  const origin = bones[chain[k]].position.clone();
  for (let m = k; m < chain.length; m++) {
    const b = bones[chain[m]];
    if (m > k) b.position.sub(origin).applyQuaternion(d).add(origin);
    b.quaternion.premultiply(d);
  }
}

// Bend the fingers a little toward the palm and close the gaps between them, so that the hand
// lies like a hand held over the eyes. Angles in degrees: flex per joint, spread at the knuckle.
export function poseFingers(hand, { flex = [8, 12, 10], spread = { 'index-finger': 4, 'middle-finger': 0, 'ring-finger': -4, 'pinky-finger': -8 }, thumbIn = 0 } = {}) {
  const { bones } = hand;
  const D = Math.PI / 180;
  for (const f of FINGERS) {
    const chain = CHAIN.map((c) => `${f}-${c}`).filter((n) => bones[n]);
    const prox = 1;
    // spread: about the knuckle's local Y axis (the XR hand convention: -Z along the bone,
    // +Y out of the back of the hand)
    const yAxis = new THREE.Vector3(0, 1, 0).applyQuaternion(bones[chain[prox]].quaternion);
    rotateChain(bones, chain, prox, new THREE.Quaternion().setFromAxisAngle(yAxis, (spread[f] || 0) * D));
    for (let j = 0; j < 3; j++) {
      const k = prox + j;
      const xAxis = new THREE.Vector3(1, 0, 0).applyQuaternion(bones[chain[k]].quaternion);
      rotateChain(bones, chain, k, new THREE.Quaternion().setFromAxisAngle(xAxis, -flex[j] * D));
    }
  }
  if (thumbIn) {
    const chain = CHAIN.map((c) => `thumb-${c}`).filter((n) => bones[n]);
    const xAxis = new THREE.Vector3(1, 0, 0).applyQuaternion(bones[chain[0]].quaternion);
    rotateChain(bones, chain, 0, new THREE.Quaternion().setFromAxisAngle(xAxis, -thumbIn * D));
  }
}

// The whole arm: hand model (metres) inside a group placed in head-scan units, plus a tapered
// forearm from the wrist. `cover` gives the hand pose over the eyes, in head-scan units (the
// head's own frame: face toward +z, +y up, +x = subject's left).
export class Arm {
  constructor(hand, opts) {
    this.hand = hand;
    this.material = new THREE.MeshPhongMaterial({ color: SKIN, shininess: 12, specular: 0x222222 });
    hand.skinned.material = this.material;
    hand.skinned.frustumCulled = false;
    this.handScaled = new THREE.Group();          // metres -> units, and the hand's orientation
    this.handScaled.add(hand.root);
    this.handScaled.scale.setScalar(UNITS_PER_M * (opts.handScale || 1));   // handScale: hands differ in size
    // model axes -> head axes: fingers (-y_m) to +x_h, thumb side (-z_m) to +y_h, back of the
    // hand (+x_m) to +z_h (toward the camera), then tilted so the finger tops lean to the brow
    const basis = new THREE.Matrix4().makeBasis(
      new THREE.Vector3(0, 0, 1), new THREE.Vector3(-1, 0, 0), new THREE.Vector3(0, -1, 0));
    const q = new THREE.Quaternion().setFromRotationMatrix(basis);
    const tilt = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(1, 0, 0), -(opts.tiltDeg || 0) * Math.PI / 180);
    const yawIn = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), (opts.yawDeg || 0) * Math.PI / 180);
    this.handScaled.quaternion.copy(yawIn.multiply(tilt).multiply(q));
    this.arm = new THREE.Group();                 // hand + forearm, posed in head units
    this.arm.add(this.handScaled);
    // anchor: a point of the hand model (metres) that goes to opts.anchorHead (units)
    this.anchorModel = new THREE.Vector3(...opts.anchorModel);
    this.handScaled.position.set(0, 0, 0);
    this.handScaled.updateMatrix();
    const a = this.anchorModel.clone().applyMatrix4(this.handScaled.matrix);
    this.handScaled.position.copy(new THREE.Vector3(...opts.anchorHead)).sub(a);
    this.handScaled.updateMatrixWorld(true);
    // forearm: from the wrist joint along opts.forearmDir
    hand.root.updateMatrixWorld(true);
    this.arm.updateMatrixWorld(true);
    const wrist = new THREE.Vector3();
    hand.bones['wrist'].getWorldPosition(wrist);   // in arm space (arm has identity transform now)
    const len = 0.30 * UNITS_PER_M;
    const geo = new THREE.CylinderGeometry(0.026 * UNITS_PER_M, 0.034 * UNITS_PER_M, len, 24, 1, false);
    geo.translate(0, -len / 2, 0);                // top of the cylinder at the origin
    this.forearm = new THREE.Mesh(geo, this.material);
    const dir = new THREE.Vector3(...opts.forearmDir).normalize();
    this.forearm.quaternion.setFromUnitVectors(new THREE.Vector3(0, -1, 0), dir);
    this.forearm.position.copy(wrist).addScaledVector(dir, -opts.forearmBack * UNITS_PER_M);
    this.arm.add(this.forearm);
    this.down = new THREE.Vector3(...opts.downOffset);
    this.downRot = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 0, 1), (opts.downRollDeg || 0) * Math.PI / 180);
    this.inHead = new THREE.Group();              // follows the head: pivot + rotation
    this.inHead.add(this.arm);
    this.pivot = new THREE.Vector3(...opts.pivot);
  }

  // up: 0 = down (out of the picture), 1 = over the eyes. q, pivotWorld: the head's pose.
  pose(up, q, pivotWorld) {
    const u = 1 - up;
    this.arm.position.copy(this.down).multiplyScalar(u);
    this.arm.quaternion.identity().slerp(this.downRot, u);
    // head frame: world = pivotWorld + q * (p - pivot)
    this.inHead.quaternion.copy(q);
    this.inHead.position.copy(pivotWorld).sub(this.pivot.clone().applyQuaternion(q));
    this.inHead.visible = up > 0;
    this.inHead.updateMatrixWorld(true);
  }

  meshes() { return [this.hand.skinned, this.forearm]; }
}

// Hand mask: renders the head (black, hides what is behind it) and the arm (white) into a
// render target without anti-aliasing; returns a Uint8Array W*H of 0/1, row 0 = top.
export function renderMask(renderer, scene, camera, headMesh, arm, target, W, H, buffer) {
  const headMat = headMesh.material;
  const armMat = arm.material;
  const black = renderMask.black || (renderMask.black = new THREE.MeshBasicMaterial({ color: 0x000000 }));
  const white = renderMask.white || (renderMask.white = new THREE.MeshBasicMaterial({ color: 0xffffff }));
  headMesh.material = black;
  arm.hand.skinned.material = white;
  arm.forearm.material = white;
  const clear = new THREE.Color();
  renderer.getClearColor(clear);
  const alpha = renderer.getClearAlpha();
  renderer.setRenderTarget(target);
  renderer.setClearColor(0x000000, 1);
  renderer.clear();
  renderer.render(scene, camera);
  renderer.readRenderTargetPixels(target, 0, 0, W, H, buffer);
  renderer.setRenderTarget(null);
  renderer.setClearColor(clear, alpha);
  headMesh.material = headMat;
  arm.hand.skinned.material = armMat;
  arm.forearm.material = armMat;
  const mask = new Uint8Array(W * H);
  for (let y = 0; y < H; y++) {
    const src = (H - 1 - y) * W * 4;               // WebGL rows start at the bottom
    for (let x = 0; x < W; x++) mask[y * W + x] = buffer[src + x * 4] > 127 ? 1 : 0;
  }
  return mask;
}
