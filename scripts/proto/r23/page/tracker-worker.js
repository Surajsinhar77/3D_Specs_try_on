// r23 (2026-12-13): a COPY of r20's tracker-worker.js; added: the 'resources' message (the worker's
// own Resource Timing, for the bytes of test 2). Nothing else changed.
// r20 (2026-12-11): BOTH trackers (face and hand) in one worker thread, so that their set-up and
// warm-up never block the shop page's main thread. Option trackworker=1 of app.js.
// A classic worker (not a module worker): MediaPipe's bundle loads its WASM loader with
// importScripts, which exists only in classic workers (r18 1.4). The bundle is loaded with import().
// On the graphics-chip path MediaPipe draws on an OffscreenCanvas, which Chrome has in workers.
//
// Messages in:
//   { type: 'init', fdel: 'GPU'|'CPU', hdel: 'GPU'|'CPU', hand: true|false, warm: true,
//     faceModel, handModel }
//   { type: 'init-hand' }                            (lazy hand: load and warm the hand model later)
//   { type: 'detect', id, frame (VideoFrame|ImageBitmap, transferred), ts, hand: true|false }
// Messages out:
//   { type: 'ready', t: { start, faceModel, faceWarm, handModel, handWarm }, timeOrigin, gl: [...] }
//   { type: 'init-failed', error }
//   { type: 'hand-ready', t: { start, handModel, handWarm } }
//   { type: 'result', id, face: { faceLandmarks }, hand: { landmarks, worldLandmarks, handedness } | null,
//     faceMs, handMs, error }
//   { type: 'gl', ev: { at, kind, what } }           (WebGL context made or lost inside the worker)
'use strict';
let face = null, hand = null, HDEL = 'GPU', HAND_MODEL = '/models/hand_landmarker.task';
const FILESET = { wasmLoaderPath: '/mp/wasm/vision_wasm_internal.js', wasmBinaryPath: '/mp/wasm/vision_wasm_internal.wasm' };
let lib = null;

// the shop page's WebGL hook (shop.html) cannot see contexts made in this thread: record them here
(function hookGl() {
  if (typeof OffscreenCanvas === 'undefined' || !OffscreenCanvas.prototype.getContext) return;
  const orig = OffscreenCanvas.prototype.getContext;
  OffscreenCanvas.prototype.getContext = function (type, opts) {
    const ctx = orig.call(this, type, opts);
    if (ctx && /webgl/i.test(String(type)) && !this.__r20) {
      this.__r20 = true;
      self.postMessage({ type: 'gl', timeOrigin: performance.timeOrigin, ev: { at: performance.now(), kind: 'worker', what: 'made', ctype: String(type) } });
      this.addEventListener('webglcontextlost', () => self.postMessage({ type: 'gl', timeOrigin: performance.timeOrigin, ev: { at: performance.now(), kind: 'worker', what: 'lost' } }));
    }
    return ctx;
  };
})();

function grey() {
  const c = new OffscreenCanvas(640, 480);
  const g = c.getContext('2d'); g.fillStyle = '#808080'; g.fillRect(0, 0, 640, 480);
  return c;
}

async function loadHand(t) {
  t.handStart = performance.now();
  hand = await lib.HandLandmarker.createFromOptions(FILESET, {
    baseOptions: { modelAssetPath: HAND_MODEL, delegate: HDEL },
    runningMode: 'VIDEO', numHands: 1,
  });
  t.handModel = performance.now();
  const c = grey();
  hand.detectForVideo(c, 1); hand.detectForVideo(c, 2);
  t.handWarm = performance.now();
}

self.onmessage = async (event) => {
  const m = event.data;
  if (m.type === 'init') {
    const t = { start: performance.now() };
    try {
      lib = await import('/mp/vision_bundle.mjs');
      t.lib = performance.now();
      HDEL = m.hdel || 'GPU';
      if (m.handModel) HAND_MODEL = m.handModel;
      face = await lib.FaceLandmarker.createFromOptions(FILESET, {
        baseOptions: { modelAssetPath: m.faceModel || '/models/face_landmarker.task', delegate: m.fdel || 'GPU' },
        runningMode: 'VIDEO', numFaces: 1, outputFaceBlendshapes: false, outputFacialTransformationMatrixes: false,
      });
      t.faceModel = performance.now();
      if (m.warm !== false) { const c = grey(); face.detectForVideo(c, 1); face.detectForVideo(c, 2); }
      t.faceWarm = performance.now();
      if (m.hand) await loadHand(t);
      self.postMessage({ type: 'ready', t, timeOrigin: performance.timeOrigin });
    } catch (e) {
      self.postMessage({ type: 'init-failed', error: String(e && e.stack || e), t });
    }
    return;
  }
  if (m.type === 'resources') {
    // r23: this worker's own downloads (the page's Resource Timing does not list them)
    const resources = performance.getEntriesByType('resource').map((e) => ({ name: e.name.replace(self.location.origin, ''), transferSize: e.transferSize,
      encodedBodySize: e.encodedBodySize, decodedBodySize: e.decodedBodySize, startTime: e.startTime, responseStart: e.responseStart, responseEnd: e.responseEnd }));
    self.postMessage({ type: 'resources', resources, timeOrigin: performance.timeOrigin });
    return;
  }
  if (m.type === 'init-hand') {
    const t = {};
    try { await loadHand(t); self.postMessage({ type: 'hand-ready', t, timeOrigin: performance.timeOrigin }); }
    catch (e) { self.postMessage({ type: 'init-failed', error: String(e && e.stack || e), t }); }
    return;
  }
  if (m.type === 'detect') {
    let faceRes = null, handRes = null, error = null, faceMs = 0, handMs = 0;
    try {
      const t0 = performance.now();
      const r = face.detectForVideo(m.frame, m.ts);
      faceMs = performance.now() - t0;
      faceRes = { faceLandmarks: r.faceLandmarks };
      if (m.hand && hand) {
        const t1 = performance.now();
        const h = hand.detectForVideo(m.frame, m.ts);
        handMs = performance.now() - t1;
        handRes = { landmarks: h.landmarks, worldLandmarks: h.worldLandmarks, handedness: h.handedness };
      }
    } catch (e) { error = String(e && e.stack || e); }
    try { m.frame.close(); } catch (e) { /* already closed */ }
    self.postMessage({ type: 'result', id: m.id, face: faceRes, hand: handRes, faceMs, handMs, error });
  }
};
