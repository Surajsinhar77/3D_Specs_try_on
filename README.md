# 3D_Specs_try_on

Real-time, browser-based 3D eyewear try-on. Everything runs on the user's device: the camera feed never leaves the browser.
See [`lenskart_3d_try_on_blueprint.md`](./lenskart_3d_try_on_blueprint.md) for the full vision and roadmap.

**Stack:** React 19 + TypeScript + Vite, Tailwind CSS v4, Three.js, MediaPipe Face Landmarker (`@mediapipe/tasks-vision`).

## Getting started

Requires Node `^20.19` or `>=22.12`.

```bash
npm install
npm run dev        # http://localhost:5173 (also exposed on your LAN)
```

Other scripts: `npm run build`, `npm run preview`, `npm run typecheck`.

> The camera only works in a **secure context**: `localhost` or HTTPS. To test on a phone over the LAN you need HTTPS,
> for example a tunnel (ngrok, cloudflared) or `@vitejs/plugin-basic-ssl`.

On first load the app downloads the MediaPipe WASM runtime (jsDelivr) and the `face_landmarker.task` model (Google storage).
Both URLs are in `src/core/faceTracker.ts`. Self-host them for production.

## What works now (MVP)

- Mirrored webcam feed with a transparent Three.js canvas on top
- MediaPipe face tracking: 478 landmarks plus a 4×4 facial transformation matrix, `numFaces: 1`, GPU delegate with CPU fallback
- Eyewear anchored at the nose bridge (#168), rotated by the head-pose matrix, scaled by the 3D outer-eye-corner span (#33/#263), smoothed with lerp/slerp
- An invisible, depth-only head occluder, so temple arms disappear behind the head when you turn
- Four procedural frames (Clear Lavender geometric square, Wayfarer, Aviator, Round), a frame switcher, a debug toggle (landmark dots + occluder wireframe) and a PNG snapshot
- Device tiering: low-end devices get a 480p camera, pixel ratio 1 and no MSAA. Old frames are disposed when you switch.

## Measure mode (facial measurements in mm)

Open the **Measure** tab, or go to `http://localhost:5173/?mode=measure`. It estimates facial dimensions from the webcam with one ordinary camera.

- **Scale:** a single camera can't separate size from distance, so the iris is the physical reference.
  - Default: the adult average iris (11.7 mm), giving about ±4.3% scale error.
  - **Calibrate with card** (recommended): hold a bank/ID card flat on the forehead and mark its edges on a zoomed snapshot.
    This measures *your* iris once (saved locally), and the scale error drops to about ±1.5%.
- **Geometry:** landmarks are back-projected to metric 3D (mm) with a pinhole model, so head turns and off-centre positions are corrected.
  The camera FOV (default 62°, set it with `?fov=`) mainly affects the reported distance, not feature sizes.
- **Continuous:** only near-frontal, eyes-open, steady frames are used. Each value is a rolling median over about 5 s,
  with a model-based ±95% range: scale error, frame noise and landmark-placement error.
- **Not measurable from a frontal webcam:** pupil diameter and ear height/width. They are listed as such, not estimated.
  Face/forehead height use the top of the face mesh, not the hairline (low confidence).
- **Export:** CSV or JSON, including the calibration and assumptions.
- The ± ranges are estimates until validated against calliper measurements on real people.
- Code: `src/measure/` (geometry, feature definitions, calibration, estimator) and `src/components/measure/`.

## Project layout

```text
public/catalog.json             SKU metadata (style, colours, scaleOffset, yOffset, optional modelPath)
public/models/                  Drop Draco-compressed .glb frames here
src/core/faceTracker.ts         MediaPipe FaceLandmarker wrapper
src/core/sceneManager.ts        Renderer, camera (63° FOV to match MediaPipe), lights, resize
src/core/eyewearController.ts   Anchor/rotation/scale math, smoothing, frame swapping + dispose, .glb loading
src/core/procedural/            Procedural glasses and head occluder
src/core/deviceProfile.ts       Low-end device detection
src/components/                 TryOnCanvas, FrameSwitcher, DebugOverlay, SnapshotButton
```

## Adding real `.glb` frames (Phase 4)

1. In Blender, put the origin at the nose bridge, with +Y up, the front facing +Z and the temples extending toward −Z.
2. Optimize: `npx @gltf-transform/cli optimize in.glb public/models/wayfarer.glb --compress draco --texture-compress webp`
3. Add `"modelPath": "/models/wayfarer.glb"` to the SKU in `public/catalog.json`.
   The model is scaled automatically to the standard frame width. Fine-tune it with `scaleOffset` and `yOffset`.
   If loading fails, the procedural frame is used instead.

## Tuning

- **Frame preview (no camera):** `http://localhost:5173/?preview` opens a 360° turntable. Add `&frame=<id>` to pick a frame
  and `&angle=<deg>` to freeze the rotation. `?frame=<id>` also works in try-on mode.
- **Camera FOV (perspective):** MediaPipe assumes a very wide 63° vertical camera. The app rescales its depth to a
  realistic webcam FOV (default 62° across the long side). If the temple arms swing too much when you tilt or turn,
  try `http://localhost:5173/?fov=50`. If they look flattened, try `?fov=75`. Turn on Debug to see the depth and yaw/pitch/roll.
- Smoothing: the `positionAlpha`, `rotationAlpha` and `scaleAlpha` defaults in `src/core/eyewearController.ts`
- Occluder size and position: `src/core/procedural/occluder.ts`. Turn on Debug to see the wireframe.
