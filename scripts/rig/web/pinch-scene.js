// A hand that pinches the (virtual) glasses' hinge beside the head scan, pulls away and comes
// back, for the r17 gesture prototype test videos. New file (r17, 2026-12-11); it imports the
// rig's head and hand modules and changes nothing in them.
//
// Hand model: WebXR Input Profiles "generic-hand" right.glb (MIT, Copyright (c) 2019 Amazon),
// loaded by hand-scene.js. Its 25 joints are all children of "Armature" (no hierarchy), so a
// finger is bent by moving the later joints of its chain about a joint (as hand-scene.js does).
// Model axes (metres): fingers toward -y, thumb side -z, back of the hand +x, palm -x.
import { THREE } from './head-scene.js';
import { UNITS_PER_M, SKIN } from './hand-scene.js';

const D = Math.PI / 180;
const CHAIN = ['metacarpal', 'phalanx-proximal', 'phalanx-intermediate', 'phalanx-distal', 'tip'];
const chainOf = (bones, f) => CHAIN.map((c) => `${f}-${c}`).filter((n) => bones[n]);

function rotateChain(bones, chain, k, q) {
  const origin = bones[chain[k]].position.clone();
  for (let m = k; m < chain.length; m++) {
    const b = bones[chain[m]];
    if (m > k) b.position.sub(origin).applyQuaternion(q).add(origin);
    b.quaternion.premultiply(q);
  }
}
function localAxis(bone, axis) { return axis.clone().applyQuaternion(bone.quaternion); }
const X = new THREE.Vector3(1, 0, 0), Y = new THREE.Vector3(0, 1, 0);

// The glasses' right hinge on the true head, in head-scan units, computed the way the prototype
// page places its glasses (scripts/proto/gesture-tryon/app.js facePose + glasses.js MM): origin
// between the eye centres, 5 mm in front of the nose bridge along the face's forward axis, 2 mm
// down; right hinge at (-66, +9, -3) mm from the origin. 1 mm = eye distance / 63.
export function hingeInHead(lm, side = -1) {
  const mm = Math.hypot(lm.eye_r[0] - lm.eye_l[0], lm.eye_r[1] - lm.eye_l[1], lm.eye_r[2] - lm.eye_l[2]) / 63;
  const mid = new THREE.Vector3(...lm.eye_r).add(new THREE.Vector3(...lm.eye_l)).multiplyScalar(0.5);
  const fwd = lm.bridge[2] - mid.z + 5 * mm;           // the head frame's forward axis is +z
  const origin = mid.clone().add(new THREE.Vector3(0, -2 * mm, fwd));
  return origin.add(new THREE.Vector3(side * 66 * mm, 9 * mm, -3 * mm));
}

export class PinchHand {
  constructor(hand, { handScale = 1.0 } = {}) {
    this.hand = hand;
    this.material = new THREE.MeshPhongMaterial({ color: SKIN, shininess: 12, specular: 0x222222 });
    hand.skinned.material = this.material;
    hand.skinned.frustumCulled = false;
    this.base = {};
    for (const [name, b] of Object.entries(hand.bones)) this.base[name] = { p: b.position.clone(), q: b.quaternion.clone() };
    this.scaled = new THREE.Group();                 // metres -> head units
    this.scaled.add(hand.root);
    this.scaled.scale.setScalar(UNITS_PER_M * handScale);
    // forearm: from the wrist along +y of the model (away from the fingers)
    const wrist = this.base['wrist'].p;
    const len = 0.30;
    const geo = new THREE.CylinderGeometry(0.026, 0.033, len, 24, 1, false);
    geo.translate(0, len / 2, 0);
    this.forearm = new THREE.Mesh(geo, this.material);
    this.forearm.position.set(wrist.x - 0.005, wrist.y - 0.01, wrist.z + 0.012);
    this.scaled.add(this.forearm);
    this.placed = new THREE.Group();                 // the hand's pose in the head frame
    this.placed.add(this.scaled);
    this.inHead = new THREE.Group();                 // follows the head
    this.inHead.add(this.placed);
    this.closedAngles = null;
  }

  reset() {
    for (const [name, b] of Object.entries(this.hand.bones)) { b.position.copy(this.base[name].p); b.quaternion.copy(this.base[name].q); }
  }

  // angles: { a: index flex, tx, ty: thumb at its metacarpal (local X, local Y), t1: thumb flex }
  applyAngles({ a, tx, ty, t1 }, others = [30, 40, 28]) {
    const bones = this.hand.bones;
    this.reset();
    for (const f of ['middle-finger', 'ring-finger', 'pinky-finger']) {
      const ch = chainOf(bones, f);
      others.forEach((deg, j) => rotateChain(bones, ch, 1 + j, new THREE.Quaternion().setFromAxisAngle(localAxis(bones[ch[1 + j]], X), -deg * D)));
    }
    const idx = chainOf(bones, 'index-finger');
    [a, 1.2 * a, 0.8 * a].forEach((deg, j) => rotateChain(bones, idx, 1 + j, new THREE.Quaternion().setFromAxisAngle(localAxis(bones[idx[1 + j]], X), -deg * D)));
    const th = chainOf(bones, 'thumb');
    rotateChain(bones, th, 0, new THREE.Quaternion().setFromAxisAngle(localAxis(bones[th[0]], X), -tx * D));
    rotateChain(bones, th, 0, new THREE.Quaternion().setFromAxisAngle(localAxis(bones[th[0]], Y), ty * D));
    [t1, 0.8 * t1].forEach((deg, j) => rotateChain(bones, th, 1 + j, new THREE.Quaternion().setFromAxisAngle(localAxis(bones[th[1 + j]], X), -deg * D)));
  }

  tips() {   // model space (metres): thumb tip, index tip, wrist, middle knuckle
    const b = this.hand.bones;
    return { thumb: b['thumb-tip'].position.clone(), index: b['index-finger-tip'].position.clone(),
      wrist: b['wrist'].position.clone(), midKnuckle: b['middle-finger-phalanx-proximal'].position.clone() };
  }

  // Search the angles that bring thumb tip and index tip to about 12 mm apart (a pinch),
  // preferring small angles, with the pinch point in front of the palm (toward -x).
  findPinch() {
    let best = null;
    for (let a = 10; a <= 80; a += 5) for (let tx = -30; tx <= 60; tx += 5) for (let ty = -40; ty <= 40; ty += 5) for (let t1 = 0; t1 <= 50; t1 += 10) {
      this.applyAngles({ a, tx, ty, t1 });
      const t = this.tips();
      const d = t.thumb.distanceTo(t.index);
      const mid = t.thumb.clone().add(t.index).multiplyScalar(0.5);
      const palmSide = mid.x < 0.035 ? 0 : (mid.x - 0.035) * 0.5;   // keep the pinch in front of the palm
      const cost = Math.abs(d - 0.012) + 0.00004 * (a + Math.abs(tx) + Math.abs(ty) + t1) + palmSide;
      if (!best || cost < best.cost) best = { cost, d, angles: { a, tx, ty, t1 } };
    }
    this.closedAngles = best.angles;
    this.applyAngles(best.angles);
    return best;
  }

  // c: 0 = open (thumb and index apart), 1 = pinched
  setPinch(c) {
    const k = this.closedAngles;
    const o = 0.25;   // the open hand keeps a quarter of the closing angles (a loose "C")
    const f = o + (1 - o) * c;
    this.applyAngles({ a: k.a * f, tx: k.tx * f, ty: k.ty * f, t1: k.t1 * f });
    const t = this.tips();
    const palm = t.wrist.distanceTo(t.midKnuckle);
    return { tipDist: t.thumb.distanceTo(t.index), ratio: t.thumb.distanceTo(t.index) / palm, pinchModel: t.thumb.clone().add(t.index).multiplyScalar(0.5) };
  }

  // Place the hand so that the model point `pinchModel` (metres) lands on `targetHead` (head
  // units), with the model->head rotation `q`; then put the whole hand in the head's pose.
  place(pinchModel, targetHead, q, headQ, pivotWorld, pivot) {
    this.placed.quaternion.copy(q);
    const p = pinchModel.clone().multiplyScalar(this.scaled.scale.x).applyQuaternion(q);
    this.placed.position.copy(targetHead).sub(p);
    this.inHead.quaternion.copy(headQ);
    this.inHead.position.copy(pivotWorld).sub(pivot.clone().applyQuaternion(headQ));
    this.inHead.updateMatrixWorld(true);
  }

  // world position of the pinch point (between the tips) after place()
  pinchWorld(pinchModel) {
    return pinchModel.clone().applyMatrix4(this.hand.root.matrixWorld);
  }
}

// Model -> head rotation for the hand at the right hinge: palm toward the temple and backward,
// so the back of the hand is turned toward the camera; fingers up and forward.
export function handOrientation(palmToward = [0.55, -0.05, -1.0], fingersToward = [0.15, 0.85, 0.5], rollDeg = 0) {
  const n = new THREE.Vector3(...palmToward).normalize();          // palm normal (model -x)
  let f = new THREE.Vector3(...fingersToward);
  f.sub(n.clone().multiplyScalar(f.dot(n))).normalize();           // fingers (model -y)
  const xm = n.clone().negate(), ym = f.clone().negate();
  const zm = new THREE.Vector3().crossVectors(xm, ym);
  const q = new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(xm, ym, zm));
  if (rollDeg) q.premultiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 0, 1), rollDeg * D));
  return q;
}

// ---- motion scripts (35 s, 1050 frames, 30 frames a second) ----------------------------------
// pinch:      5 events at 3, 9, 15, 21, 27 s; the head faces the camera.
// pinch-turn: the same, but the head turns to 15 degrees (to the subject's left, so the right
//             temple comes toward the camera) between 1 and 2.5 s, stays there, and turns back
//             between 33 and 34.5 s.
// touch:      the hand comes to the hinge and rests there 1.5 s and leaves, without pinching:
//             events 1-3 with thumb and index apart (open "C"), events 4-5 with thumb and index
//             already together (the hand arrives pinched, as when resting fingers on the temple).
// Event phases (seconds from the event start), pinch videos:
//   approach 0-0.6 (open) | wait 0.6-0.9 | close 0.9-1.1 | hold 1.1-1.3 | away 1.3-2.3 |
//   pause 2.3-2.6 | back 2.6-3.6 | settle 3.6-3.9 | open 3.9-4.1 | rest 4.1-4.4 | leave 4.4-5.0
export const EVENTS_S = [3, 9, 15, 21, 27];
export const AWAY_M = 0.17;                                   // 17 cm
export const AWAY_DIR = [-0.45, -0.45, 0.77];                 // head frame: outward, down, toward the camera
                                                              // (first try -0.62,-0.52,0.47 took the hand to the
                                                              // picture's edge, where it was not found)
export const AWAY_ROLL_DEG = 15;                              // the hand turns this much while away
export const MOTIONS = ['pinch', 'pinch-turn', 'touch', 'pinch-turn-r', 'pinch-turn20', 'pinch-turn-r20', 'pinch-p2', 'touch-v4', 'pinch-turn10z', 'pinch-turn-r12z'];
// r18 (version 3 judging videos, written between clock readings 14:33:35 and 14:37:40, before they were rendered): another head angle and
// other hand paths, so that rules designed on the four r17 videos are judged on pictures they were
// not designed on. yaw: head turn in degrees (positive = the pinched right temple toward the
// camera); away: direction of the pull in the head frame (outward, up, toward the camera); awayM:
// pull length in metres; roll: the hand's turn while away (degrees); from: where the hand comes
// from and leaves to (head units, from the hinge); rest: touch only, offset of the resting point
// from the hinge (head units: outward, up, forward); rub: touch only, rub size.
export const MOTION_SET = {
  'pinch-turn20': { yaw: 20, away: [-0.25, -0.15, 0.95], awayM: 0.15, roll: -20 },
  'pinch-turn-r20': { yaw: -20, away: [-0.6, 0.05, 0.8], awayM: 0.16, roll: 25 },
  'pinch-p2': { yaw: 0, away: [-0.35, -0.6, 0.72], awayM: 0.18, roll: 10 },
  'touch-v4': { yaw: 12, from: [-3.0, -4.5, 1.2], rest: [0, 0.09, -0.19], rub: 0.006 },
  // r18 version 3.1 judging videos (written between clock readings 15:14:28 and 15:14:37, before the 3.1 rules): pulls mostly
  // toward the camera, at two other head angles
  'pinch-turn10z': { yaw: 10, away: [0, -0.1, 1.0], awayM: 0.14, roll: -10 },
  'pinch-turn-r12z': { yaw: -12, away: [-0.25, 0.2, 0.95], awayM: 0.15, roll: 15 },
};
// pinch-turn-r (added 13:45 for judging version 2's change B, which was designed from pinch-turn):
//             the head turned 15 degrees the other way (to the subject's right, so the right
//             temple, where the hand pinches, turns away from the camera)
const smooth = (u) => { const v = Math.min(1, Math.max(0, u)); return v * v * (3 - 2 * v); };

export function pinchPoseAt(frame, motion) {
  const t = frame / 30;
  const p = { segment: 'still', yaw: 0, pitch: 0, roll: 0, scale: 1, event: 0, phase: 'none', c: 0, away: 0, approach: 0, visible: false, rollDeg: 0 };
  const set = MOTION_SET[motion] || {};
  if (motion === 'pinch-turn' || motion === 'pinch-turn-r' || set.yaw) {
    const yaw = set.yaw || (motion === 'pinch-turn' ? 15 : -15);
    p.yaw = yaw * (t < 33 ? smooth((t - 1) / 1.5) : 1 - smooth((t - 33) / 1.5));
  }
  EVENTS_S.forEach((T, i) => {
    const u = t - T;
    if (u < 0 || u >= 5.0) return;
    p.event = i + 1; p.visible = true;
    if (motion === 'touch' || motion === 'touch-v4') {
      // approach 0-0.6, rest at the hinge 0.6-2.1 (with a small rub), leave 2.1-2.7
      p.c = i < 3 ? 0 : 1;
      if (u < 0.6) { p.phase = 'approach'; p.approach = 1 - smooth(u / 0.6); }
      else if (u < 2.1) { p.phase = 'touch'; p.approach = 0; p.rub = Math.sin((u - 0.6) * 2 * Math.PI * 1.5) * (set.rub || 0.004); }
      else if (u < 2.7) { p.phase = 'leave'; p.approach = smooth((u - 2.1) / 0.6); }
      else { p.phase = 'none'; p.visible = false; p.event = 0; }
      return;
    }
    if (u < 0.6) { p.phase = 'approach'; p.approach = 1 - smooth(u / 0.6); p.c = 0; }
    else if (u < 0.9) { p.phase = 'wait'; p.c = 0; }
    else if (u < 1.1) { p.phase = 'close'; p.c = smooth((u - 0.9) / 0.2); }
    else if (u < 1.3) { p.phase = 'hold'; p.c = 1; }
    else if (u < 2.3) { p.phase = 'away'; p.c = 1; p.away = smooth((u - 1.3) / 1.0); }
    else if (u < 2.6) { p.phase = 'pause'; p.c = 1; p.away = 1; }
    else if (u < 3.6) { p.phase = 'back'; p.c = 1; p.away = 1 - smooth((u - 2.6) / 1.0); }
    else if (u < 3.9) { p.phase = 'settle'; p.c = 1; }
    else if (u < 4.1) { p.phase = 'open'; p.c = 1 - smooth((u - 3.9) / 0.2); }
    else if (u < 4.4) { p.phase = 'rest'; p.c = 0; }
    else { p.phase = 'leave'; p.c = 0; p.approach = smooth((u - 4.4) / 0.6); }
    p.rollDeg = (set.roll ?? AWAY_ROLL_DEG) * p.away;
  });
  if (p.phase !== 'none') p.segment = p.phase;
  else if (Math.abs(p.yaw) > 1e-6) p.segment = 'turned';
  return p;
}
