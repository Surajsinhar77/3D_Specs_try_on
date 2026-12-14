// Hand tracker in its own thread (r18, 2026-12-11; version 3, option handworker=1).
// A classic worker (not a module worker): MediaPipe's bundle loads its WASM loader with
// importScripts, which exists only in classic workers. The bundle itself is an ES module, so it
// is loaded with import().
//
// Messages in:
//   { type: 'init', delegate: 'GPU'|'CPU', modelPath, warm: true }
//   { type: 'detect', id, frame: VideoFrame|ImageBitmap (transferred), ts }
// Messages out:
//   { type: 'ready', ms: { load, warm }, timeOrigin, resources: [...] } | { type: 'init-failed', error }
//   { type: 'result', id, landmarks, worldLandmarks, handedness, ms, error }
// The page waits for the result of the same camera picture before it draws, so the picture,
// the fingers and the glasses still come from one camera picture.
let hand = null;

function resources() {
  return performance.getEntriesByType('resource').map((r) => ({ name: r.name, transferSize: r.transferSize,
    encodedBodySize: r.encodedBodySize, decodedBodySize: r.decodedBodySize, startTime: r.startTime, responseEnd: r.responseEnd }));
}

self.onmessage = async (event) => {
  const m = event.data;
  if (m.type === 'init') {
    try {
      const t0 = performance.now();
      const { HandLandmarker } = await import('/mp/vision_bundle.mjs');
      const fileset = { wasmLoaderPath: '/mp/wasm/vision_wasm_internal.js', wasmBinaryPath: '/mp/wasm/vision_wasm_internal.wasm' };
      hand = await HandLandmarker.createFromOptions(fileset, {
        baseOptions: { modelAssetPath: m.modelPath || '/models/hand_landmarker.task', delegate: m.delegate },
        runningMode: 'VIDEO', numHands: 1,
      });
      const t1 = performance.now();
      if (m.warm) {
        const c = new OffscreenCanvas(640, 480);
        const g = c.getContext('2d'); g.fillStyle = '#808080'; g.fillRect(0, 0, 640, 480);
        hand.detectForVideo(c, 1); hand.detectForVideo(c, 2);
      }
      const t2 = performance.now();
      self.postMessage({ type: 'ready', ms: { load: Math.round(t1 - t0), warm: Math.round(t2 - t1) }, timeOrigin: performance.timeOrigin, resources: resources() });
    } catch (e) {
      self.postMessage({ type: 'init-failed', error: String(e && e.stack || e) });
    }
    return;
  }
  if (m.type === 'resources') { self.postMessage({ type: 'resources', timeOrigin: performance.timeOrigin, resources: resources() }); return; }
  if (m.type === 'detect') {
    const t0 = performance.now();
    let res = null, error = null;
    try { res = hand.detectForVideo(m.frame, m.ts); } catch (e) { error = String(e); }
    try { m.frame.close(); } catch (e) { /* already closed */ }
    const ms = performance.now() - t0;
    self.postMessage({ type: 'result', id: m.id, ms, error,
      landmarks: res ? res.landmarks : null, worldLandmarks: res ? res.worldLandmarks : null, handedness: res ? res.handedness : null });
  }
};
