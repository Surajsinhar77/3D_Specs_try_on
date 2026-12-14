// Hand-gesture glasses prototype (r17, 2026-12-11): live webcam, virtual glasses on the face;
// pinch the frame's arm near the hinge (thumb + index), the glasses come off with the hand and
// follow it; bring them back to the eyes and open the fingers: they go back on the face.
//
// One loop per camera picture: the same picture is given to the face tracker and the hand
// tracker, then drawn, then the glasses are drawn on top, all in one go. So the glasses always
// belong to the picture they are drawn on (no slip between fingers and frame).
//
// Address options (all optional):
//   mirror=0|1      selfie mirror view (default 1; 0 in test mode)
//   delegate=GPU|CPU  where MediaPipe runs (default GPU)
//   smooth=0        no smoothing of the face pose (default: a light One Euro filter)
//   hd=1            ask the camera for 1280x720 (default 640x480)
//   debug=1         draw the hand points, grab points and the face anchor
//   test=1          rig test mode: reads the rig's frame-number code, no CSS scaling, exposes
//                   window.proto; run=NAME&recordS=N saves the page log after N seconds to
//                   results/proto/gesture-tryon/NAME/page-log.json; ref=1 adds a plain video
//                   of the same camera (bottom right) to measure how much later our picture is
import * as THREE from 'three';
import { FaceLandmarker, HandLandmarker } from '/mp/vision_bundle.mjs';
import { GestureMachine, STATE } from './gesture.js';
import { pinchCues, pinchRead } from './pinch.js';
import { MM, buildGlasses, buildHeadOccluder, HandOccluder, makeEnvironment } from './glasses.js';

const Q = new URLSearchParams(location.search);
const TEST = Q.get('test') === '1';
const MIRROR = Q.has('mirror') ? Q.get('mirror') === '1' : !TEST;
const DELEGATE = (Q.get('delegate') || 'GPU').toUpperCase() === 'CPU' ? 'CPU' : 'GPU';
const SMOOTH = Q.get('smooth') !== '0';
const HD = Q.get('hd') === '1';
let DEBUG = Q.get('debug') === '1';
const RUN = Q.get('run');
const RECORD_S = Number(Q.get('recordS') || 0);
const REF = Q.get('ref') === '1';
// Version 3 options (r18, 2026-12-11), each one change that can be switched on or off alone:
//   handworker=1  the hand tracker runs in its own thread (hand-worker.js), at the same time as
//                 the face tracker on the page; the page still waits for both results of the
//                 same camera picture before it draws
//   gate=0|1      (default 1) while the glasses are on the face and no hand was seen in the last 3 looks,
//                 the hand tracker looks at every other picture only
//   handin=W      the hand tracker gets the picture scaled to W pixels wide (0 = as the camera)
//   fdel=, hdel=  GPU or CPU for the face tracker / the hand tracker (default: delegate=)
//   lazyhand=1    the hand model is loaded only after the first glasses are drawn
//   lmlog=1       (test mode) log the 21 hand points of every picture, image and 3D
const HANDWORKER = Q.get('handworker') === '1';
const GATE = Q.get('gate') !== '0';   // version 3 default ON (kept by the speed runs, r18 write-up 5.2b); ?gate=0 switches it off
const HANDIN = Number(Q.get('handin') || 0);
const pickDel = (v) => ((v || DELEGATE).toUpperCase() === 'CPU' ? 'CPU' : 'GPU');
const FDEL = pickDel(Q.get('fdel')), HDEL = pickDel(Q.get('hdel'));
const LAZYHAND = Q.get('lazyhand') === '1';
const LMLOG = Q.get('lmlog') === '1';
const FOLLOWGRIP = Q.get('followgrip') !== '0';   // version 3, change C (section 5.3 of the r18 write-up)
// r19 (2026-12-11): the shop page test (shop.html) sets window.__tryonEmbed before it imports this
// file; then nothing starts by itself: the shop page calls window.tryonApi.prepare() (models and
// warm-up, NO camera) and window.tryonApi.start() (camera, drawing). window.__tryonYield, if set, is
// awaited between the set-up steps (the shop page's low-priority background load). index.html
// sets neither, so the normal page starts as before (prepare, then camera, at once).
// r20 (2026-12-11): trackworker=1 sets up, warms up AND runs both trackers in one worker thread
// (tracker-worker.js), so the set-up never blocks the page's main thread; every camera picture is
// moved to the worker (a VideoFrame clone) and the points come back; the page draws as before.
const TRACKWORKER = Q.get('trackworker') === '1';
// r23 (2026-12-13), a COPY of r20's app.js (scripts/proto/r23/page/); each option OFF by default:
//   nohand=1    the hand tracker is never loaded or run (version 1 has no hand tracker, D11)
//   warmlate=1  (page path) the face model is set up at prepare(), but its warm-up on the grey
//               picture runs only in startCamera(), right after the camera has been asked for
//   pipe=1      (with trackworker=1) up to two camera pictures in flight to the worker: the worker
//               works on the next picture while the page draws the last one (results come back in order)
//   frame=1     r22's real 3D frame (/frames/frame.glb) is loaded in prepare() with three.js's glTF
//               reader and drawn instead of the code-made frame (scaled to mm, centred; placement not judged)
const NOHAND = Q.get('nohand') === '1';
const WARMLATE = Q.get('warmlate') === '1' && !TRACKWORKER;
const PIPE = Q.get('pipe') === '1' && TRACKWORKER;
const FRAME_URL = Q.get('frame') === '1' ? '/frames/frame.glb' : null;
const EMBED = window.__tryonEmbed === true;
const yieldStep = typeof window.__tryonYield === 'function' ? window.__tryonYield : () => Promise.resolve();
const SNAP_MS = 150;            // after a grab, the frame slides into the fingers in this time
const FACE_HOLD_MS = 500;       // face not found: keep the last face pose this long

const $ = (id) => document.getElementById(id);
const video = $('cam');
const bg = $('bg'), glc = $('gl'), hint = $('hint'), stage = $('stage');
const statusEl = $('status'), hudEl = $('hud');
window.proto = { status: 'loading', frames: 0, log: [], error: null,
  options: { TEST, MIRROR, DELEGATE, SMOOTH, HD, HANDWORKER, GATE, HANDIN, FDEL, HDEL, LAZYHAND, LMLOG, FOLLOWGRIP, TRACKWORKER, NOHAND, WARMLATE, PIPE, FRAME_URL } };

function setStatus(text) { statusEl.textContent = text; }
const clamp = (v, a, b) => Math.min(b, Math.max(a, v));

// ---------- One Euro filter (light smoothing that lags little when moving fast) ----------
class OneEuro {
  constructor(minCutoff, beta, dCutoff = 1.0) { this.minCutoff = minCutoff; this.beta = beta; this.dCutoff = dCutoff; this.x = null; this.dx = null; this.t = null; }
  static alpha(cutoff, dt) { const tau = 1 / (2 * Math.PI * cutoff); return 1 / (1 + tau / dt); }
  filter(v, tMs) {   // v: array of numbers
    if (this.x === null) { this.x = v.slice(); this.dx = v.map(() => 0); this.t = tMs; return v.slice(); }
    const dt = Math.max(1e-3, (tMs - this.t) / 1000); this.t = tMs;
    const ad = OneEuro.alpha(this.dCutoff, dt);
    const dxNew = v.map((x, i) => (x - this.x[i]) / dt);
    this.dx = this.dx.map((d, i) => d + ad * (dxNew[i] - d));
    const speed = Math.hypot(...this.dx);
    const a = OneEuro.alpha(this.minCutoff + this.beta * speed, dt);
    this.x = this.x.map((x, i) => x + a * (v[i] - x));
    return this.x.slice();
  }
  reset() { this.x = null; }
}

// ---------- pose helpers (scene units = camera pixels; X right, Y up, Z toward the camera) ----------
let W = 640, H = 480;
const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
const toScreen = (v) => [v.x, -v.y];
function localToWorld(pose, local) { return local.clone().multiplyScalar(pose.s).applyQuaternion(pose.q).add(pose.pos); }
function copyPose(p) { return { pos: p.pos.clone(), q: p.q.clone(), s: p.s }; }

// Face pose from Face Landmarker points: eye centres = middle of each eye's two corners
// (33/133 = wearer's right eye, 263/362 = left eye), up = chin (152) to forehead (10),
// nose bridge = 168. Glasses origin: between the eyes, 5 mm in front of the nose bridge.
function facePose(lm) {
  const P = (i) => V(lm[i].x * W, -lm[i].y * H, -lm[i].z * W);
  const er = P(33).add(P(133)).multiplyScalar(0.5);
  const el = P(263).add(P(362)).multiplyScalar(0.5);
  const x = el.clone().sub(er); const eyeD = x.length(); x.divideScalar(eyeD);
  const up = P(10).sub(P(152));
  const y = up.sub(x.clone().multiplyScalar(up.dot(x))).normalize();
  const z = V().crossVectors(x, y);
  const q = new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(x, y, z));
  const s = eyeD / MM.eyeDist;
  const mid = er.clone().add(el).multiplyScalar(0.5);
  const fwd = P(168).sub(mid).dot(z) + 5 * s;
  const pos = mid.clone().addScaledVector(z, fwd).addScaledVector(y, -2 * s);
  let x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9;
  for (const i of [10, 152, 234, 454]) { const px = lm[i].x * W, py = lm[i].y * H; x0 = Math.min(x0, px); x1 = Math.max(x1, px); y0 = Math.min(y0, py); y1 = Math.max(y1, py); }
  return { pos, q, s, eyeD, box: [x0, y0, x1, y1] };
}

// Hand: pinch ratio from the 3D world points (metres): thumb tip (4) to index tip (8) over
// the palm length (wrist 0 to middle knuckle 9). Pinch point = between the two tips.
// Hand turn: a frame from the palm (index knuckle 5, pinky knuckle 17, wrist 0, middle knuckle 9).
function handInfo(res) {
  if (!res.landmarks || !res.landmarks.length) return null;
  const lm = res.landmarks[0], wl = res.worldLandmarks[0];
  const P = lm.map((p) => V(p.x * W, -p.y * H, -p.z * W));
  const d = (a, b) => Math.hypot(wl[a].x - wl[b].x, wl[a].y - wl[b].y, wl[a].z - wl[b].z);
  const r = d(4, 8) / Math.max(1e-6, d(0, 9));
  const pinch = [(lm[4].x + lm[8].x) / 2 * W, (lm[4].y + lm[8].y) / 2 * H];
  const xh = P[5].clone().sub(P[17]).normalize();
  const up = P[9].clone().sub(P[0]);
  const yh = up.sub(xh.clone().multiplyScalar(up.dot(xh))).normalize();
  const zh = V().crossVectors(xh, yh);
  const q = new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(xh, yh, zh));
  const size = P[0].distanceTo(P[5]) + P[5].distanceTo(P[17]) + P[0].distanceTo(P[17]);
  const d2i = (a, b) => Math.hypot((lm[a].x - lm[b].x) * W, (lm[a].y - lm[b].y) * H);
  const size2 = d2i(0, 5) + d2i(5, 17) + d2i(0, 17);   // version 3.1: the hand's size in the picture (2D palm triangle, px)
  let x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9;
  for (const p of lm) { x0 = Math.min(x0, p.x * W); x1 = Math.max(x1, p.x * W); y0 = Math.min(y0, p.y * H); y1 = Math.max(y1, p.y * H); }
  // version 3: three cues vote on the pinch (pinch.js); r stays version 2's measure (logged)
  const cues = pinchCues(lm.map((p) => [p.x * W, p.y * H, p.z * W]), wl.map((p) => [p.x, p.y, p.z]), W, H);
  return { lm, P, r, pinch, q, size, size2, palm: P[0].distanceTo(P[9]), box: [x0, y0, x1, y1], score: res.handedness?.[0]?.[0]?.score ?? null, cues, read: pinchRead(cues) };
}
const overlap = (a, b) => a && b && a[0] < b[2] && b[0] < a[2] && a[1] < b[3] && b[1] < a[3];

// ---------- the rig's frame-number code (test mode only) ----------
let codeCtx = null;
function readCode(src) {
  if (!codeCtx) { const c = document.createElement('canvas'); c.width = 224; c.height = 8; codeCtx = c.getContext('2d', { willReadFrequently: true }); }
  codeCtx.drawImage(src, 208, 4, 224, 8, 0, 0, 224, 8);
  const d = codeCtx.getImageData(0, 0, 224, 8).data;
  const cells = [];
  for (let k = 0; k < 28; k++) { const i = (4 * 224 + k * 8 + 4) * 4; cells.push((d[i] + d[i + 1] + d[i + 2]) / 3 > 128 ? 1 : 0); }
  if (cells[0] !== 1 || cells[1] !== 0 || cells[26] !== 0 || cells[27] !== 1) return -1;
  const bits = cells.slice(2, 14), rev = cells.slice(14, 26).reverse();
  for (let k = 0; k < 12; k++) if (bits[k] !== rev[k]) return -1;
  if (bits.slice(0, 11).reduce((a, b) => a ^ b, 0) !== bits[11]) return -1;
  let n = 0; for (let k = 0; k < 11; k++) n = n * 2 + bits[k];
  return n;
}

// Test mode: copy only the code strip out of the frozen picture, without blocking the page
// (VideoFrame.copyTo runs while the trackers work); the 2D-canvas way above is the fallback.
function decodeCells(cells) {
  if (cells[0] !== 1 || cells[1] !== 0 || cells[26] !== 0 || cells[27] !== 1) return -1;
  const bits = cells.slice(2, 14), rev = cells.slice(14, 26).reverse();
  for (let k = 0; k < 12; k++) if (bits[k] !== rev[k]) return -1;
  if (bits.slice(0, 11).reduce((a, b) => a ^ b, 0) !== bits[11]) return -1;
  let n = 0; for (let k = 0; k < 11; k++) n = n * 2 + bits[k];
  return n;
}
async function readCodeAsync(src) {
  const isFrame = typeof VideoFrame !== 'undefined' && src instanceof VideoFrame;
  if (!isFrame || !src.format) return readCode(src);
  const rect = { x: 208, y: 4, width: 224, height: 8 };
  const buf = new Uint8Array(src.allocationSize({ rect }));
  const layout = await src.copyTo(buf, { rect });
  const f = src.format;
  const rgb = /^(RGBA|RGBX|BGRA|BGRX)$/.test(f);
  if (!rgb && !/^(I420|I420A|I422|I444|NV12)$/.test(f)) return readCode(src);
  const { offset, stride } = layout[0];
  const cells = [];
  for (let k = 0; k < 28; k++) {
    const x = k * 8 + 4, i = offset + 4 * stride + x * (rgb ? 4 : 1);
    const v = rgb ? (buf[i] + buf[i + 1] + buf[i + 2]) / 3 : buf[i];
    cells.push(v > 128 ? 1 : 0);
  }
  return decodeCells(cells);
}

// ---------- set-up ----------
let faceLm, handLm, renderer, scene, camera, glassesRoot, glasses, faceRig, handOcc, hctx, bctx;
const V3 = Q.get('v3') !== '0';   // version 3 rules (gesture.js, pinch.js); ?v3=0: version 2's
const machine = new GestureMachine({ holdUntilAway: Q.get('hold') !== '0', v3: V3, depthPull: Q.get('depth') !== '0' });   // ?depth=0: version 3 without 3.1   // ?hold=0: version 1 release rule
const faceFilterPos = new OneEuro(2.0, 0.05), faceFilterRot = new OneEuro(2.0, 2.0), handRotFilter = new OneEuro(3.0, 3.0);

// ---------- the hand tracker: on the page, or in its own thread (version 3, handworker=1) ----------
const FILESET = { wasmLoaderPath: '/mp/wasm/vision_wasm_internal.js', wasmBinaryPath: '/mp/wasm/vision_wasm_internal.wasm' };
let handReady = false, handWorker = null, handId = 0, workerResources = null;
const handPending = new Map();
function blankPicture() {
  const blank = document.createElement('canvas'); blank.width = 640; blank.height = 480;
  const g = blank.getContext('2d'); g.fillStyle = '#808080'; g.fillRect(0, 0, 640, 480);
  return blank;
}
async function initHand() {
  const t0 = performance.now();
  if (HANDWORKER) {
    handWorker = new Worker('./hand-worker.js');
    const ready = await new Promise((resolve, reject) => {
      handWorker.onmessage = (e) => { if (e.data.type === 'ready') resolve(e.data); else if (e.data.type === 'init-failed') reject(new Error(e.data.error)); };
      handWorker.onerror = (e) => reject(new Error(`hand worker: ${e.message}`));
      handWorker.postMessage({ type: 'init', delegate: HDEL, warm: true });
    });
    handWorker.onmessage = (e) => {
      const m = e.data;
      if (m.type === 'result') { const done = handPending.get(m.id); if (done) { handPending.delete(m.id); done(m); } }
      else if (m.type === 'resources' && workerResources) workerResources(m);
    };
    window.proto.handWorker = { ms: ready.ms };
  } else {
    handLm = await HandLandmarker.createFromOptions(FILESET, {
      baseOptions: { modelAssetPath: '/models/hand_landmarker.task', delegate: HDEL },
      runningMode: 'VIDEO', numHands: 1,
    });
    // warm-up (the first picture sets up the graphics chip, about 2 s on this laptop)
    window.proto.prep && (window.proto.prep.handModelAt = performance.now());
    await yieldStep('hand-warm');
    const blank = blankPicture();
    handLm.detectForVideo(blank, 1); handLm.detectForVideo(blank, 2);
  }
  handReady = true;
  window.proto.handReadyAt = performance.now();
  window.proto.handInitMs = Math.round(performance.now() - t0);
}
// smaller picture for the hand tracker (handin=W)
let smallCanvas = null, smallCtx = null;
function handInput(snap) {
  if (!HANDIN) return snap;
  if (!smallCanvas) {
    const h = Math.round(HANDIN * H / W);
    smallCanvas = new OffscreenCanvas(HANDIN, h);
    smallCtx = smallCanvas.getContext('2d');
  }
  smallCtx.drawImage(snap, 0, 0, smallCanvas.width, smallCanvas.height);
  return smallCanvas;
}
// start the hand tracker on this picture; returns a promise of { landmarks, worldLandmarks, handedness, ms }
function handStart(snap, ts) {
  if (HANDWORKER) {
    let frame;
    if (HANDIN) frame = handInput(snap).transferToImageBitmap();
    else frame = snap.clone ? snap.clone() : null;
    if (!frame) return Promise.resolve({ landmarks: null, error: 'no frame clone' });
    const id = ++handId;
    const p = new Promise((resolve) => handPending.set(id, resolve));
    handWorker.postMessage({ type: 'detect', id, frame, ts }, [frame]);
    return p;
  }
  return null;
}
function handOnPage(snap, ts) {
  const t0 = performance.now();
  const r = handLm.detectForVideo(handInput(snap), ts);
  return { landmarks: r.landmarks, worldLandmarks: r.worldLandmarks, handedness: r.handedness, ms: performance.now() - t0 };
}

// ---------- r20: both trackers in one worker (trackworker=1) ----------
let trackWorker = null, trackId = 0;
const trackPending = new Map();
function trackInit() {
  const t0 = performance.now();
  trackWorker = new Worker('./tracker-worker.js');
  return new Promise((resolve, reject) => {
    trackWorker.onerror = (e) => {
      const msg = `tracker worker: ${e.message}`;
      if (window.shopRec) window.shopRec.errors.push({ at: performance.now(), msg });
      reject(new Error(msg));
    };
    trackWorker.onmessage = (e) => {
      const m = e.data;
      if (m.type === 'result') { const done = trackPending.get(m.id); if (done) { trackPending.delete(m.id); done(m); } }
      else if (m.type === 'gl') {
        // contexts made or lost in the worker, put on the page's record (worker clock moved to the page's)
        const ev = { ...m.ev, at: m.ev.at + (m.timeOrigin - performance.timeOrigin), clicked: !!(window.shop && window.shop.click) };
        if (window.shopRec) (ev.what === 'lost' ? window.shopRec.glLost : window.shopRec.gl).push(ev);
      } else if (m.type === 'ready') {
        workerShift = m.timeOrigin - performance.timeOrigin;
        const to = (v) => (v != null ? v + workerShift : null);
        const p = window.proto.prep;
        p.worker = { createdAt: t0, lib: to(m.t.lib), faceModelAt: to(m.t.faceModel), faceWarmAt: to(m.t.faceWarm), handModelAt: to(m.t.handModel), handWarmAt: to(m.t.handWarm),
          ms: { lib: Math.round(m.t.lib - m.t.start), faceModel: Math.round(m.t.faceModel - m.t.lib), faceWarm: Math.round(m.t.faceWarm - m.t.faceModel),
            handModel: m.t.handModel ? Math.round(m.t.handModel - m.t.handStart) : null, handWarm: m.t.handWarm ? Math.round(m.t.handWarm - m.t.handModel) : null } };
        p.faceModelAt = p.worker.faceModelAt; p.faceWarmAt = p.worker.faceWarmAt; p.handModelAt = p.worker.handModelAt;
        resolve(m);
      } else if (m.type === 'hand-ready') {
        handReady = true; window.proto.handReadyAt = m.t.handWarm + workerShift; window.proto.handInitMs = Math.round(m.t.handWarm - m.t.handStart);
      } else if (m.type === 'init-failed') {
        if (window.shopRec) window.shopRec.errors.push({ at: performance.now(), msg: `tracker worker init failed: ${m.error}` });
        reject(new Error(m.error));
      }
    };
    trackWorker.postMessage({ type: 'init', fdel: FDEL, hdel: HDEL, hand: !LAZYHAND && !NOHAND, warm: true, faceModel: Q.get('facemodel') || '/models/face_landmarker.task' });
  });
}
// r23: the worker's own Resource Timing (its downloads are not in the page's list), moved onto the page's clock
function trackResources() {
  if (!trackWorker) return Promise.resolve(null);
  return new Promise((resolve) => {
    const prev = trackWorker.onmessage;
    const timer = setTimeout(() => { trackWorker.onmessage = prev; resolve(null); }, 3000);
    trackWorker.onmessage = (e) => {
      if (e.data.type === 'resources') {
        clearTimeout(timer); trackWorker.onmessage = prev;
        const shift = e.data.timeOrigin - performance.timeOrigin;
        resolve(e.data.resources.map((r) => ({ ...r, startTime: +(r.startTime + shift).toFixed(1), responseStart: +(r.responseStart + shift).toFixed(1), responseEnd: +(r.responseEnd + shift).toFixed(1), where: 'worker' })));
      } else if (prev) prev(e);
    };
    trackWorker.postMessage({ type: 'resources' });
  });
}
// r23: r22's real 3D frame copy, read with three.js's glTF reader (r160, /gl/vendor/GLTFLoader.js)
let frameObj = null;
async function loadFrame() {
  const f = window.proto.prep.frame = { startAt: performance.now() };
  const { GLTFLoader } = await import('/gl/vendor/GLTFLoader.js');
  f.readerAt = performance.now();
  const buf = await (await fetch(FRAME_URL)).arrayBuffer();
  f.fetchedAt = performance.now(); f.bytes = buf.byteLength;
  const gltf = await new GLTFLoader().parseAsync(buf, '');
  f.parsedAt = performance.now();
  const root = gltf.scene;
  const box = new THREE.Box3().setFromObject(root);
  const size = box.getSize(new THREE.Vector3());
  const k = Math.max(size.x, size.y, size.z) < 2 ? 1000 : 1;   // glTF is in metres; the glasses' local units are mm
  const c = box.getCenter(new THREE.Vector3());
  root.scale.setScalar(k);
  root.position.set(-c.x * k, -c.y * k, -box.max.z * k);       // centred left-right and up-down; its front at z = 0
  frameObj = new THREE.Group(); frameObj.add(root);
  f.sizeMm = [size.x * k, size.y * k, size.z * k].map((v) => +v.toFixed(1)); f.scale = k;
  f.doneAt = performance.now();
}
let workerShift = null;
async function trackDetect(snap, ts, wantHand) {
  let frame = null;
  if (typeof VideoFrame !== 'undefined' && snap instanceof VideoFrame) frame = snap.clone();
  else frame = await createImageBitmap(snap);
  const id = ++trackId;
  const p = new Promise((resolve) => trackPending.set(id, resolve));
  trackWorker.postMessage({ type: 'detect', id, frame, ts, hand: wantHand }, [frame]);
  return p;
}

// r19: the set-up is split in two. prepare(): models and warm-up, no camera (can run in the
// background before the shopper clicks); startCamera(): the camera and the drawing. init() runs
// both one after the other, as the page always did. prepare() runs once (same promise after).
let prepared = null;
function prepare() {
  if (!prepared) prepared = prepareOnce();
  return prepared;
}
async function prepareOnce() {
  const t0 = performance.now();
  window.proto.prep = { startAt: t0 };
  if (TRACKWORKER) {
    // r20: everything in the worker; this thread only waits for its answer
    setStatus('Preparing the trackers...');
    await trackInit();
    lastTs = 2;
    if (!LAZYHAND && !NOHAND) { handReady = true; window.proto.handReadyAt = window.proto.prep.worker.handWarmAt; window.proto.handInitMs = window.proto.prep.worker.ms.handModel + window.proto.prep.worker.ms.handWarm; }
    if (FRAME_URL) { await yieldStep('frame'); await loadFrame(); }   // r23
    const t1w = window.proto.prep.worker.faceModelAt, t2w = performance.now();
    window.proto.prep.endAt = t2w;
    return { t0, t1: t1w, t2: t2w };
  }
  setStatus('Loading the face model...');
  faceLm = await FaceLandmarker.createFromOptions(FILESET, {
    baseOptions: { modelAssetPath: Q.get('facemodel') || '/models/face_landmarker.task', delegate: FDEL },   // r20: facemodel= another face model file
    runningMode: 'VIDEO', numFaces: 1, outputFaceBlendshapes: false, outputFacialTransformationMatrixes: false,
  });
  const t1 = performance.now();
  window.proto.prep.faceModelAt = t1;
  await yieldStep('face-warm');
  // Warm-up: the first picture through each tracker sets up the graphics chip (about 2 s each
  // on this laptop, smoke run 13:29). Do it on a blank picture now, before the camera opens, so
  // that the live picture never freezes at the start.
  setStatus('Preparing the face tracker...');
  if (!WARMLATE) {
    const blank = blankPicture();
    for (let k = 1; k <= 2; k++) faceLm.detectForVideo(blank, k);
    lastTs = 2;
    window.proto.prep.faceWarmAt = performance.now();
  } else window.proto.prep.faceWarmDeferred = true;   // r23 warmlate=1: the warm-up runs in startCamera()
  if (!LAZYHAND && !NOHAND) { await yieldStep('hand'); setStatus('Loading the hand model...'); await initHand(); }
  if (FRAME_URL) { await yieldStep('frame'); await loadFrame(); }   // r23
  const t2 = performance.now();
  window.proto.prep.endAt = t2;
  return { t0, t1, t2 };
}
async function init() {
  await prepare();
  await startCamera();
}
async function startCamera() {
  const { t0, t1, t2 } = await prepare();
  const t2b = performance.now();
  window.proto.cam = { startAt: t2b };
  setStatus('Starting the camera...');
  const gumP = navigator.mediaDevices.getUserMedia({
    audio: false,
    video: { width: { ideal: HD ? 1280 : 640 }, height: { ideal: HD ? 720 : 480 }, frameRate: { ideal: 30 }, facingMode: 'user' },
  });
  if (WARMLATE && faceLm && window.proto.prep.faceWarmAt == null) {
    // r23 warmlate=1: the face tracker's warm-up, while the browser opens the camera
    window.proto.cam.lateWarmStartAt = performance.now();
    const blank = blankPicture();
    for (let k = 1; k <= 2; k++) faceLm.detectForVideo(blank, k);
    lastTs = 2;
    window.proto.prep.faceWarmAt = window.proto.cam.lateWarmAt = performance.now();
  }
  const stream = await gumP;
  window.proto.cam.streamAt = performance.now();
  video.srcObject = stream;
  await video.play();
  W = video.videoWidth; H = video.videoHeight;
  const t3 = performance.now();
  window.proto.cam.playingAt = t3;
  window.proto.startup = { face_model_ms: Math.round(t1 - t0), face_warm_and_hand_ms: Math.round(t2 - t1), lazy_hand: LAZYHAND, camera_ms: Math.round(t3 - t2b), size: [W, H],
    camera_open_at_ms: Math.round(t3), track: stream.getVideoTracks()[0].getSettings() };
  if (REF) { const ref = $('ref'); ref.srcObject = stream; ref.style.display = 'block'; await ref.play(); }

  for (const c of [bg, hint]) { c.width = W; c.height = H; }
  bctx = bg.getContext('2d', { alpha: false, desynchronized: false });
  hctx = hint.getContext('2d');
  layout();
  window.addEventListener('resize', layout);

  renderer = new THREE.WebGLRenderer({ canvas: glc, alpha: true, antialias: true, premultipliedAlpha: true });
  renderer.setClearColor(0x000000, 0);
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  setRendererSize();
  scene = new THREE.Scene();
  scene.environment = makeEnvironment(renderer);
  camera = new THREE.OrthographicCamera(0, W, 0, -H, -20000, 20000);
  scene.add(new THREE.AmbientLight(0xffffff, 0.7));
  const key = new THREE.DirectionalLight(0xffffff, 1.8); key.position.set(0.3, 0.7, 1); scene.add(key);
  glasses = buildGlasses();
  glassesRoot = new THREE.Group(); glassesRoot.add(glasses.group); glassesRoot.visible = false; scene.add(glassesRoot);
  if (frameObj) { glasses.group.visible = false; glassesRoot.add(frameObj); }   // r23 frame=1: the real frame copy is drawn instead
  faceRig = new THREE.Group(); faceRig.add(buildHeadOccluder()); faceRig.visible = false; scene.add(faceRig);
  handOcc = new HandOccluder(); scene.add(handOcc.group);

  window.addEventListener('keydown', (e) => {
    if (e.key === 'd') DEBUG = !DEBUG;
    if (e.key === 'h') { const h = $('help'); h.style.display = h.style.display === 'none' ? '' : 'none'; }
  });
  window.proto.status = 'running';
  window.proto.runStartedAt = performance.now();
  window.proto.cam.drawingReadyAt = window.proto.runStartedAt;
  setStatus('');
  video.requestVideoFrameCallback(onFrame);
}

let displayScale = 1;
function layout() {
  if (TEST) { displayScale = 1; } else {
    const availW = window.innerWidth - 16, availH = window.innerHeight - 16;
    displayScale = Math.min(availW / W, availH / H);
  }
  stage.style.width = `${Math.round(W * displayScale)}px`;
  stage.style.height = `${Math.round(H * displayScale)}px`;
  stage.style.transform = MIRROR ? 'scaleX(-1)' : 'none';
  if (renderer) setRendererSize();
}
function setRendererSize() {
  // the glasses are drawn at the screen's size (sharp); ?sharp=0 draws them at the camera's size
  const ratio = TEST || Q.get('sharp') === '0' ? 1 : Math.min(2, displayScale * (window.devicePixelRatio || 1));
  renderer.setPixelRatio(ratio);
  renderer.setSize(W, H, false);
}

// ---------- per picture ----------
let lastTs = 0, frameNo = 0;
let sinceHand = 99, gateFlip = 0;   // version 3 gate: looks since a hand was last seen; every-other toggle
let lastFace = null, lastFaceT = -1e9, faceHeldFrames = 0;
let glassesPose = null;          // where the glasses are drawn now
let held = null;                 // grab data while HELD
let releasePose = null;          // pose at the moment of letting go near the face
const fpsTimes = [];
let helpHidden = false;
let hudAt = 0;
const sums = { face: 0, hand: 0, total: 0, n: 0 };

// The camera picture is frozen once per loop, so trackers and drawing use the same picture.
// VideoFrame is made at once (no wait); if MediaPipe refuses it, ImageBitmap is used instead.
let snapMode = Q.get('snap') === 'bitmap' || typeof VideoFrame === 'undefined' ? 'bitmap' : 'frame';
async function freeze(v) {
  if (snapMode === 'frame') { try { return new VideoFrame(v); } catch (e) { snapMode = 'bitmap'; window.proto.snapNote = `VideoFrame failed: ${e}`; } }
  return createImageBitmap(v);
}

// One picture: never let an error stop the loop (it is counted and shown in the log instead).
// Version 2 (change A, written 13:42 to 13:44): the next picture is asked for at the START of the work, so a
// picture that arrives while this one is being worked on is taken right after, instead of
// waiting for the one after it (version 1 asked at the end; ?early=0 brings that back).
const EARLY = Q.get('early') !== '0';
let stopped = false, loopErrors = 0, busy = false;
// r20: catchup=1: a camera picture that arrives while the previous one is still being worked on is
// worked on right after it, instead of being dropped. With the trackers on the page the work is one
// block, so the browser delivers such a picture afterwards anyway; with trackworker=1 the page
// waits for the worker without blocking, the callback fires while busy, and the picture was lost
const CATCHUP = Q.get('catchup') === '1';
let missed = null;
// r23 pipe=1: up to MAXIN pictures in flight (only with the worker: the page's part after the
// worker's answer runs in one go, and the worker answers in order, so the pictures stay in order)
const MAXIN = PIPE ? 2 : 1;
let inflight = 0;
async function onFrame(now, meta, fromCatchup) {
  if (stopped) return;
  if (inflight >= MAXIN) { if (CATCHUP) missed = [now, meta]; video.requestVideoFrameCallback(onFrame); return; }
  inflight += 1; busy = inflight >= MAXIN;
  if (EARLY && !fromCatchup) video.requestVideoFrameCallback(onFrame);
  try {
    await work(now, meta);
  } catch (e) {
    loopErrors += 1; window.proto.loopErrors = loopErrors; window.proto.lastError = String(e && e.stack || e);
    if (loopErrors <= 3) console.error(e);
  } finally {
    inflight -= 1; busy = inflight >= MAXIN;
    if (!stopped && !EARLY) video.requestVideoFrameCallback(onFrame);
    if (CATCHUP && missed && !stopped) { const m = missed; missed = null; onFrame(m[0], m[1], true); }
  }
}

async function work(now, meta) {
  const tA = performance.now();
  let snap = null;
  if (snapMode === 'frame') { try { snap = new VideoFrame(video); } catch (e) { snapMode = 'bitmap'; window.proto.snapNote = `VideoFrame failed: ${e}`; } }
  if (!snap) snap = await freeze(video);      // ImageBitmap way (waits)
  let snapKind = snapMode;
  const tB = performance.now();
  const ts = Math.max(lastTs + 1, Math.round(now));
  lastTs = ts;
  let code = -1;
  const codeP = TEST ? readCodeAsync(snap).catch(() => -1) : null;   // finishes while the trackers work
  const tC = performance.now();
  // version 3, gate=1: while the glasses are on the face (or put down, or no face) and no hand was
  // seen in the last 3 looks, the hand tracker looks at every other picture only
  const gateable = GATE && sinceHand >= 3 && (machine.state === STATE.ON_FACE || machine.state === STATE.NO_FACE || machine.state === STATE.FREE);
  let runHand = handReady;
  if (runHand && gateable) { gateFlip ^= 1; if (gateFlip === 0) runHand = false; } else gateFlip = 0;
  const handP = runHand && !TRACKWORKER ? handStart(snap, ts) : null;     // in its own thread: starts now, runs beside the face tracker
  let faceRes, handRes = null, twRes = null;
  try {
    if (TRACKWORKER) {   // r20: both trackers in the worker, one after the other, on a copy of this picture
      twRes = await trackDetect(snap, ts, runHand);
      if (twRes.error) throw new Error(twRes.error);
      faceRes = twRes.face;
    } else faceRes = faceLm.detectForVideo(snap, ts);
  } catch (e) {
    snap.close && snap.close();
    if (snapMode === 'frame') {          // MediaPipe did not take a VideoFrame: use ImageBitmap from now on
      snapMode = 'bitmap'; window.proto.snapNote = `detect on VideoFrame failed: ${e}`;
      return;
    }
    stopped = true;
    window.proto.status = 'failed'; window.proto.error = `face: ${e}`; setStatus(`Face tracker failed: ${e}`);
    return;
  }
  const tD = performance.now();
  if (window.proto.firstFrameAt == null) window.proto.firstFrameAt = tA;   // r19: first picture worked on
  if (window.proto.firstFaceAt == null && faceRes.faceLandmarks && faceRes.faceLandmarks.length) window.proto.firstFaceAt = tD;   // r19: first face found
  if (runHand) handRes = TRACKWORKER ? (twRes.hand || { landmarks: null }) : (handP ? await handP : handOnPage(snap, ts));
  if (runHand) sinceHand = handRes.landmarks && handRes.landmarks.length ? 0 : sinceHand + 1;
  const tE0 = performance.now();
  // version 2: the code is filled in when its copy is done (below), no wait here;
  // ?codewait=1 waits for it here as version 1 did (test mode only)
  let codeDone = false;
  if (codeP && Q.get('codewait') === '1') { code = await codeP; codeDone = true; }
  const tE = performance.now();
  const codeWait = tE - tE0;

  // face pose (held for a moment when the face is not found)
  let fp = faceRes.faceLandmarks && faceRes.faceLandmarks.length ? facePose(faceRes.faceLandmarks[0]) : null;
  const hi = handRes ? handInfo(handRes) : null;
  let faceNote = fp ? 'found' : 'none';
  if (fp && lastFace && hi && overlap(hi.box, fp.box)) {
    // a hand over the face can drag the face points: a sudden jump then is not trusted
    const jump = Math.hypot(fp.pos.x - lastFace.pos.x, fp.pos.y - lastFace.pos.y);
    if (jump > 0.35 * lastFace.eyeD && faceHeldFrames < 15) { fp = null; faceNote = 'jump-held'; }
  }
  if (fp && SMOOTH) {
    const p = faceFilterPos.filter([fp.pos.x, fp.pos.y, fp.pos.z, fp.s * 60], now);
    let qa = [fp.q.x, fp.q.y, fp.q.z, fp.q.w];
    if (faceFilterRot.x && qa[0] * faceFilterRot.x[0] + qa[1] * faceFilterRot.x[1] + qa[2] * faceFilterRot.x[2] + qa[3] * faceFilterRot.x[3] < 0) qa = qa.map((v) => -v);
    const qf = faceFilterRot.filter(qa, now);
    fp = { ...fp, pos: V(p[0], p[1], p[2]), s: p[3] / 60, q: new THREE.Quaternion(qf[0], qf[1], qf[2], qf[3]).normalize() };
  }
  if (fp) { lastFace = fp; lastFaceT = now; faceHeldFrames = 0; }
  else if (lastFace && now - lastFaceT < FACE_HOLD_MS) { fp = lastFace; faceHeldFrames += 1; if (faceNote === 'none') faceNote = 'held'; }
  else { faceFilterPos.reset(); faceFilterRot.reset(); }

  if (hi) {
    let qa = [hi.q.x, hi.q.y, hi.q.z, hi.q.w];
    if (handRotFilter.x && qa[0] * handRotFilter.x[0] + qa[1] * handRotFilter.x[1] + qa[2] * handRotFilter.x[2] + qa[3] * handRotFilter.x[3] < 0) qa = qa.map((v) => -v);
    const qf = handRotFilter.filter(qa, now);
    hi.qf = new THREE.Quaternion(qf[0], qf[1], qf[2], qf[3]).normalize();
  } else handRotFilter.reset();

  // gesture state
  const names = ['hinge_r', 'hinge_l'];
  const faceIn = fp ? { S: fp.eyeD, anchor: toScreen(fp.pos), grabPoints: names.map((n) => ({ name: n, p: toScreen(localToWorld(fp, glasses.grab[n])) })) } : null;
  const freeGrabPoints = glassesPose ? ['hinge_r', 'hinge_l', 'bridge'].map((n) => ({ name: n, p: toScreen(localToWorld(glassesPose, glasses.grab[n])) })) : null;
  const before = machine.state;
  const out = machine.update({ t: now, face: faceIn, freeGrabPoints, heldAnchor: glassesPose ? toScreen(glassesPose.pos) : null, hand: hi ? { r: hi.r, p: hi.pinch, read: V3 ? hi.read : undefined, edgePx: hi.cues.edgePx, size: hi.size2 } : null });

  if (out.event === 'grab' && hi && glassesPose) {
    const grabLocal = glasses.grab[out.grabbed].clone();
    const hingeW = localToWorld(glassesPose, grabLocal);
    const pinchW = V(hi.pinch[0], -hi.pinch[1], hingeW.z);
    held = { grabLocal, relQ: hi.qf.clone().invert().multiply(glassesPose.q), size0: hi.size, s0: glassesPose.s, z0: hingeW.z,
      off0: hingeW.clone().sub(pinchW), t0: now, hq0: hi.qf.clone() };
  }
  if (out.event === 'grab' && !TEST && !helpHidden) { helpHidden = true; $('help').style.display = 'none'; }   // first grab: the help has done its job (key h brings it back)
  if (out.event === 'release-face') releasePose = copyPose(glassesPose);
  if (out.event === 'release-free' || out.event === 'release-face') held = null;

  const st = machine.state;
  if (st === STATE.HELD && held) {
    if (hi) {
      const q = hi.qf.clone().multiply(held.relQ);
      const s = held.s0 * clamp(hi.size / held.size0, 0.6, 1.8);
      const k = Math.max(0, 1 - (now - held.t0) / SNAP_MS);
      const turn = hi.qf.clone().multiply(held.hq0.clone().invert());
      const off = held.off0.clone().applyQuaternion(turn).multiplyScalar(k * k);
      const target = V(hi.pinch[0], -hi.pinch[1], held.z0).add(off);
      glassesPose = { pos: target.sub(held.grabLocal.clone().multiplyScalar(s).applyQuaternion(q)), q, s };
    }
    // no hand this picture: the glasses wait where they are
  } else if (st === STATE.RETURNING && fp && releasePose) {
    const u = machine.returnProgress(now);
    const e = 1 - Math.pow(1 - u, 3);
    glassesPose = { pos: releasePose.pos.clone().lerp(fp.pos, e), q: releasePose.q.clone().slerp(fp.q, e), s: releasePose.s + (fp.s - releasePose.s) * e };
  } else if ((st === STATE.ON_FACE || st === STATE.ARMED || st === STATE.CLOSING || st === STATE.GRIP) && machine.home === STATE.ON_FACE && fp) {
    glassesPose = copyPose(fp);
    // version 3, change C (?followgrip=0 switches it off): in GRIP the frame moves with the closed
    // fingers from the first pixel (it is held); it counts as taken off only after the pull
    if (st === STATE.GRIP && FOLLOWGRIP && hi && machine.pinch === 'closed' && machine.gripP) {
      glassesPose.pos.x += hi.pinch[0] - machine.gripP[0];
      glassesPose.pos.y -= hi.pinch[1] - machine.gripP[1];
    }
  } else if (st === STATE.NO_FACE) {
    glassesPose = null;
  }
  // FREE (and ARMED / CLOSING over free glasses): the glasses stay where they are

  // draw: camera picture, hints, then the glasses, all from this one picture
  bctx.drawImage(snap, 0, 0, W, H);
  drawHints(hi, faceIn, out, freeGrabPoints);
  if (glassesPose) {
    glassesRoot.visible = true;
    glassesRoot.position.copy(glassesPose.pos); glassesRoot.quaternion.copy(glassesPose.q); glassesRoot.scale.setScalar(glassesPose.s);
  } else glassesRoot.visible = false;
  if (fp) {
    faceRig.visible = true;
    faceRig.position.copy(fp.pos); faceRig.quaternion.copy(fp.q); faceRig.scale.setScalar(fp.s);
  } else faceRig.visible = false;
  if (hi) {
    const zFront = 5000;     // the hand is drawn in front of the glasses (see the write-up for when that is wrong)
    handOcc.update(hi.P.map((p) => V(p.x, p.y, zFront)), 0.105 * hi.palm);
  } else handOcc.update(null);
  renderer.render(scene, camera);
  const tF = performance.now();
  if (glassesRoot.visible && window.proto.firstGlassesAt == null) {
    window.proto.firstGlassesAt = tF;                    // ms since the page started to load
    if (LAZYHAND && !NOHAND && !handReady && TRACKWORKER) trackWorker.postMessage({ type: 'init-hand' });
    else if (LAZYHAND && !NOHAND && !handReady) initHand().catch((e) => { window.proto.handError = String(e && e.stack || e); });
  }

  // log and numbers on screen
  frameNo += 1;
  fpsTimes.push(now); while (fpsTimes.length && now - fpsTimes[0] > 1000) fpsTimes.shift();
  const grabbedPt = st === STATE.HELD && held && glassesPose ? toScreen(localToWorld(glassesPose, held.grabLocal)) : null;
  const rec = {
    i: frameNo, t: +now.toFixed(2), code, cap: meta.captureTime != null ? +meta.captureTime.toFixed(2) : null,
    pf: meta.presentedFrames, snap_ms: +(tB - tA).toFixed(2), code_ms: +(tC - tB + codeWait).toFixed(2),
    face_ms: +(tD - tC).toFixed(2), hand_ms: +(tE0 - tD).toFixed(2), draw_ms: +(tF - tE).toFixed(2), total_ms: +(tF - tA).toFixed(2),
    done_at: +tF.toFixed(2), state: st, ev: out.event, from: before, face: faceNote, hand: hi ? 1 : 0,
    r: hi ? +hi.r.toFixed(3) : null, pinch: hi ? hi.pinch.map((v) => +v.toFixed(1)) : null, read: hi ? hi.read : null,
    cues: hi ? [+hi.cues.r2_min.toFixed(3), +hi.cues.r3_min.toFixed(3), +hi.cues.idxBend.toFixed(1), +hi.cues.edgePx.toFixed(1)] : null,
    grab_pt: grabbedPt ? grabbedPt.map((v) => +v.toFixed(1)) : null,
    anchor: glassesPose ? toScreen(glassesPose.pos).map((v) => +v.toFixed(1)) : null,
    S: fp ? +fp.eyeD.toFixed(1) : null, snapKind,
    hrun: runHand ? 1 : 0, hw_ms: handRes && handP ? +handRes.ms.toFixed(2) : null,
  };
  if (twRes) {   // r20: the trackers' own times inside the worker; tw_rt = the whole round trip seen by the page
    rec.tw_rt = rec.face_ms; rec.face_ms = +twRes.faceMs.toFixed(2); rec.hand_ms = +twRes.handMs.toFixed(2);
  }
  if (LMLOG && hi) {
    rec.hl = hi.lm.flatMap((p) => [+(p.x * W).toFixed(2), +(p.y * H).toFixed(2), +(p.z * W).toFixed(2)]);
    rec.hw = handRes.worldLandmarks[0].flatMap((p) => [+(p.x * 1000).toFixed(2), +(p.y * 1000).toFixed(2), +(p.z * 1000).toFixed(2)]);   // mm
    rec.hs = hi.score != null ? +hi.score.toFixed(3) : null;
  }
  window.proto.log.push(rec);
  if (codeP && !codeDone) codeP.then((c) => { rec.code = c; }).finally(() => { snap.close && snap.close(); });
  else if (snap.close) snap.close();
  if (!TEST && window.proto.log.length > 20000) window.proto.log.splice(0, 5000);   // live use: keep the last pictures only
  window.proto.frames = frameNo;
  sums.face += rec.face_ms; sums.hand += rec.hand_ms; sums.total += rec.total_ms; sums.n += 1;
  if (now - hudAt > 300) {
    hudAt = now;
    const n = Math.max(1, sums.n);
    const camLag = rec.cap != null ? ` | camera to drawn ${(tF - rec.cap).toFixed(0)} ms` : '';
    hudEl.textContent = `${labelOf(st)}\n${fpsTimes.length} pictures/s | face ${(sums.face / n).toFixed(1)} ms | hand ${(sums.hand / n).toFixed(1)} ms | whole picture ${(sums.total / n).toFixed(1)} ms${camLag}\nface ${FDEL}, hand ${HDEL}${HANDWORKER ? ' (own thread)' : ''}${GATE ? ', gate' : ''}${SMOOTH ? '' : ', no smoothing'} | ${W}x${H}${handReady ? '' : ' | hand tracker loading...'}`;
    hudEl.className = `state-${st}`;
    sums.face = sums.hand = sums.total = sums.n = 0;
  }
  if (TEST && RUN && RECORD_S && window.proto.status === 'running' && performance.now() - window.proto.runStartedAt > RECORD_S * 1000) {
    window.proto.status = 'saving';
    saveLog().then(() => { window.proto.status = 'saved'; }, (e) => { window.proto.status = 'save-failed'; window.proto.error = String(e); });
  }
}

function labelOf(st) {
  return {
    NO_FACE: 'Looking for your face...', ON_FACE: 'Glasses on. Pinch the arm near the hinge to take them off',
    ARMED: 'Ready: close thumb and index to hold the frame', CLOSING: 'Holding...', HELD: 'Holding the glasses. Bring them to your eyes and open your fingers',
    GRIP: 'Holding the frame: pull to take the glasses off', RETURNING: 'Putting them on...', FREE: 'Glasses put down. Pinch the frame to pick them up',
  }[st] || st;
}

function drawHints(hi, faceIn, out, freeGrabPoints) {
  hctx.clearRect(0, 0, W, H);
  const st = machine.state;
  if ((st === STATE.ARMED || st === STATE.CLOSING || st === STATE.GRIP) && machine.armedName) {
    const pts = machine.home === STATE.ON_FACE ? (faceIn ? faceIn.grabPoints : []) : (freeGrabPoints || []);
    const g = pts.find((p) => p.name === machine.armedName);
    if (g) {
      const S = faceIn ? faceIn.S : 60;
      hctx.lineWidth = Math.max(2, S * 0.04);
      hctx.strokeStyle = st === STATE.CLOSING || st === STATE.GRIP ? 'rgba(80,220,140,0.95)' : 'rgba(255,255,255,0.8)';
      hctx.beginPath(); hctx.arc(g.p[0], g.p[1], S * 0.22, 0, 2 * Math.PI); hctx.stroke();
    }
  }
  if (!DEBUG) return;
  if (faceIn) {
    hctx.fillStyle = 'rgba(0,200,255,0.9)';
    for (const g of faceIn.grabPoints) { hctx.beginPath(); hctx.arc(g.p[0], g.p[1], 4, 0, 2 * Math.PI); hctx.fill(); }
    hctx.strokeStyle = 'rgba(0,200,255,0.5)';
    for (const g of faceIn.grabPoints) { hctx.beginPath(); hctx.arc(g.p[0], g.p[1], machine.o.grabRadiusS * faceIn.S, 0, 2 * Math.PI); hctx.stroke(); }
  }
  if (hi) {
    hctx.fillStyle = 'rgba(255,220,0,0.9)';
    for (const p of hi.lm) { hctx.fillRect(p.x * W - 2, p.y * H - 2, 4, 4); }
    hctx.fillStyle = machine.pinch === 'closed' ? 'rgba(255,60,60,1)' : 'rgba(60,255,60,1)';
    hctx.beginPath(); hctx.arc(hi.pinch[0], hi.pinch[1], 5, 0, 2 * Math.PI); hctx.fill();
  }
}

// What the page loaded, and how many bytes came before the first glasses were drawn (version 3).
// Resource Timing of the page and of the hand worker (its times moved onto the page's clock).
// transferSize is 0 for a file served from the browser's cache.
async function loadReport() {
  const nav = performance.getEntriesByType('navigation')[0];
  const pick = (r, where, shift = 0) => ({ name: r.name.replace(location.origin, ''), where, transferSize: r.transferSize, encodedBodySize: r.encodedBodySize,
    decodedBodySize: r.decodedBodySize, startTime: +(r.startTime + shift).toFixed(1), responseEnd: +(r.responseEnd + shift).toFixed(1) });
  const all = [pick(nav, 'page'), ...performance.getEntriesByType('resource').map((r) => pick(r, 'page'))];
  if (handWorker) {
    const w = await new Promise((resolve) => { workerResources = resolve; handWorker.postMessage({ type: 'resources' }); setTimeout(() => resolve(null), 3000); });
    if (w) { const shift = w.timeOrigin - performance.timeOrigin; for (const r of w.resources) all.push(pick(r, 'worker', shift)); }
  }
  const fg = window.proto.firstGlassesAt;
  const sum = (f) => all.filter(f).reduce((a, r) => a + (r.transferSize || 0), 0);
  return { firstGlassesAt: fg != null ? +fg.toFixed(1) : null, handReadyAt: window.proto.handReadyAt != null ? +window.proto.handReadyAt.toFixed(1) : null,
    handInitMs: window.proto.handInitMs ?? null, bytesToFirstGlasses: fg != null ? sum((r) => r.responseEnd <= fg) : null, bytesAll: sum(() => true), resources: all };
}

async function saveLog() {
  let load = null;
  try { load = await loadReport(); } catch (e) { load = { error: String(e) }; }
  const body = JSON.stringify({ options: { ...window.proto.options, EARLY, V3 }, load, handWorker: window.proto.handWorker || null, handError: window.proto.handError || null,
    startup: window.proto.startup, userAgent: navigator.userAgent,
    hardwareConcurrency: navigator.hardwareConcurrency, gesture: machine.o, snapNote: window.proto.snapNote || null,
    loopErrors: window.proto.loopErrors || 0, lastError: window.proto.lastError || null, log: window.proto.log });
  const answer = await fetch(`/save?path=${encodeURIComponent(`${RUN}/page-log.json`)}`, { method: 'POST', body });
  if (!answer.ok) throw new Error(`save: HTTP ${answer.status}`);
}

function failed(e) {
  window.proto.status = 'failed'; window.proto.error = String(e && e.stack || e);
  setStatus(`Could not start: ${e && e.message || e}. Allow the camera for this page and reload.`);
  console.error(e);
}
if (EMBED) {
  // (named tryonApi: on the shop page "window.tryon" is the element with id "tryon"; smoke run smk3-A2)
  window.tryonApi = {
    prepare: () => prepare().catch((e) => { failed(e); throw e; }),
    start: () => startCamera().catch((e) => { failed(e); throw e; }),
    workerResources: () => trackResources(),   // r23
  };
} else {
  init().catch(failed);
}
