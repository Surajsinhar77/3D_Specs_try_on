# Lenskart 3D Virtual Eyewear Try-On — Project Blueprint

## 1. Project Context & Vision
The goal is to build a **real-time, browser-based 3D virtual eyewear try-on prototype** (similar to Snapchat Lenses / Lenskart 3D Try-On) that can scale to **millions of concurrent users** without incurring heavy cloud GPU server costs.

### Core Architectural Principle: Client-Side Edge Compute
* **Zero Video Streaming to Servers:** All live camera frames stay locally on the user's device for privacy, low latency, and zero GPU backend cost.
* **Static Asset Backend:** Backend/CDN serves only lightweight, Draco-compressed `.glb` 3D eyewear models, SKU metadata, and asynchronous analytics.
* **Low-End Device Ready:** Engineered to run smoothly even on constrained Android devices (e.g., **2GB RAM / Qualcomm Snapdragon 712 / Adreno 616**).

---

## 2. Project Goals (Point-Wise)

### Prototype Goals (MVP)
1. **Live Camera & WebGL Sync:** Stream the user's webcam/front camera smoothly behind a transparent Three.js WebGL canvas.
2. **Real-Time 3D Face Tracking:** Run MediaPipe Face Landmarker on-device to extract **478 3D face landmarks** and a **4x4 facial transformation matrix** per frame.
3. **Accurate Eyewear Attachment:**
   * Anchor the 3D eyewear root pivot to the **nose bridge landmark** (`#168` / `#6`).
   * Drive head rotation (**yaw, pitch, roll**) using the facial transformation matrix quaternion.
   * Scale the frame dynamically based on live **eye/iris span** (`#468` & `#473` or outer eye corners `#33` & `#263`).
   * Apply frame-to-frame smoothing (`lerp` for position/scale, `slerp` for quaternion) to eliminate jitter.
4. **Realistic Head Occlusion:** Render an invisible, depth-writing head/cranium occluder mesh (`colorWrite: false`, `depthWrite: true`) so temple arms disappear naturally behind the user's ears when turning sideways.
5. **Interactive Demo Controls:** Provide a simple UI to switch between 2–3 eyewear frames, toggle a debug overlay (landmarks + wireframe occluder), and capture a try-on snapshot.

### Production Scaling Goals (Future Phases)
6. **CDN-First Asset Delivery:** Host Draco-compressed `.glb` models (`300 KB–800 KB` each) with KTX2/WebP textures on S3 + CloudFront with immutable caching.
7. **Frame Fit Estimation:** Calculate relative face width to display a *Narrow / Medium / Wide* recommendation badge.
8. **Device-Tiering & Fallbacks:** Auto-detect low-end GPUs/RAM to lower pixel ratio and texture resolution dynamically, preventing OOM crashes.

---

## 3. Recommended Tech Stack

| Layer | Technology | Purpose |
| :--- | :--- | :--- |
| **Frontend Framework** | **React + TypeScript + Vite** | Fast dev loop, strict typing for 3D math, lightweight bundle |
| **Styling / UI** | **Tailwind CSS** | Minimal, responsive overlay controls (frame switcher, debug toggle) |
| **3D Rendering Engine** | **Three.js** | WebGL rendering, `.glb` loading, PBR materials, depth occlusion |
| **ML Face Tracking** | **`@mediapipe/tasks-vision`** | On-device `FaceLandmarker` (478 3D landmarks + 4x4 pose matrix) |
| **3D Asset Pipeline** | **Blender + `@gltf-transform/cli`** | Align pivot at nose bridge, optimize meshes, Draco/KTX2 compression |
| **Hosting & CDN (Prod)** | **AWS S3 + CloudFront** | Global static delivery of `.glb` frames and versioned SKU JSON |

---

## 4. Low-End Device Guardrails (2GB RAM / SDM712)

To prevent frame drops and Out-of-Memory (OOM) tab crashes on low-end mobile devices:
* **Camera Input Resolution:** Request `640x480` (480p) instead of `1080p`.
* **Canvas Pixel Ratio (`dpr`):** Force `renderer.setPixelRatio(1)` on low-end devices.
* **Single Face Tracking:** Set MediaPipe `numFaces: 1`.
* **3D Mesh Budgets:** Keep each glasses frame under **15k–25k triangles** and **< 500 KB** compressed.
* **Strict GPU Memory Disposal:** When switching from Frame A to Frame B, explicitly call `.dispose()` on old geometries, materials, and textures instead of keeping multiple models cached in GPU memory.
* **Lightweight Lighting:** Use simple `HemisphereLight` + `DirectionalLight` with `MeshStandardMaterial` instead of heavy multi-pass physical refraction shaders or large 4K HDRI maps.

---

## 5. Recommended Folder Structure

```text
lenskart-3d-tryon/
├── public/
│   ├── models/                    # Optimized, Draco-compressed .glb frames
│   │   ├── wayfarer.glb
│   │   ├── aviator.glb
│   │   └── round.glb
│   ├── occluder/
│   │   └── head_occluder.glb      # Simplified invisible head/nose mesh
│   └── catalog.json               # SKU metadata (id, name, path, scaleOffset, yOffset)
├── src/
│   ├── components/
│   │   ├── TryOnCanvas.tsx        # Layered <video> + Three.js <canvas> wrapper
│   │   ├── FrameSwitcher.tsx      # UI bar to swap eyewear models
│   │   ├── DebugOverlay.tsx       # Toggle for landmark dots & occluder wireframe
│   │   └── SnapshotButton.tsx     # Composites video + WebGL canvas to downloadable image
│   ├── core/
│   │   ├── faceTracker.ts         # MediaPipe FaceLandmarker init & detectForVideo wrapper
│   │   ├── sceneManager.ts        # Three.js renderer, camera, lighting & resize logic
│   │   ├── eyewearController.ts   # Anchor math, IPD scaling, lerp/slerp smoothing, dispose()
│   │   └── deviceProfile.ts       # Detects low-end devices & sets resolution/dpr caps
│   ├── types/
│   │   └── eyewear.ts             # TypeScript interfaces for SKU catalog & tracking state
│   ├── App.tsx                    # Main app wiring camera, tracker, and UI controls
│   └── main.tsx                   # Vite entry point
├── package.json
├── tsconfig.json
└── PROJECT_BLUEPRINT.md
```

---

## 6. Development Phases

1. **Phase 1 — Camera & Scene Sync:** Set up Vite + React + TypeScript, stream webcam via `getUserMedia`, and render a synced transparent Three.js canvas with a test cube/axis helper.
2. **Phase 2 — MediaPipe Tracking:** Initialize `FaceLandmarker` in `VIDEO` mode (`outputFacialTransformationMatrixes: true`) and plot key landmarks (nose bridge `#168`, irises `#468`/`#473`) to confirm coordinate and mirror alignment.
3. **Phase 3 — Eyewear Alignment & Occlusion:** Build a simple procedural glasses mesh first (to isolate asset bugs), attach it using the transformation matrix + eye-span scaling, add `lerp`/`slerp` smoothing, and integrate the invisible head occluder mesh.
4. **Phase 4 — Real Assets & Polish:** Swap in Draco-compressed `.glb` models, add the frame switcher UI, debug toggle, snapshot button, and test performance on a low-end Android device.