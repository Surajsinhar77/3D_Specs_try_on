"""Checker v10: unpacked size and gzip level 9 size of the 13 try-on files of r23 test 2,
read from the paths serve-r23.js serves them from (read only). Own code, Python zlib.
Also: is a brotli module available (to recompute the brotli sizes)?"""
import os, zlib, hashlib, json, sys

P = sys.argv[1]
files = {
    "/mp/wasm/vision_wasm_internal.wasm": os.path.join(P, "work/downloads/mediapipe-tasks-vision-1.3.0/wasm/vision_wasm_internal.wasm"),
    "/models/face_landmarker.task": os.path.join(P, "work/downloads/face-landmarker/face_landmarker.task"),
    "/gl/vendor/three.module.min.js": "D:/personal project/NEXA-3/web/gl/vendor/three.module.min.js",
    "/mp/wasm/vision_wasm_internal.js": os.path.join(P, "work/downloads/mediapipe-tasks-vision-1.3.0/wasm/vision_wasm_internal.js"),
    "/mp/vision_bundle.mjs": os.path.join(P, "work/downloads/mediapipe-tasks-vision-1.3.0/vision_bundle.mjs"),
    "/frames/frame.glb": os.path.join(P, "results/realframe/build_v8/frame.glb"),
    "/gl/vendor/GLTFLoader.js": "D:/personal project/NEXA-3/web/gl/vendor/GLTFLoader.js",
    "/gl/utils/BufferGeometryUtils.js": "D:/personal project/NEXA-3/web/gl/utils/BufferGeometryUtils.js",
    "/r23/app.js": os.path.join(P, "scripts/proto/r23/page/app.js"),
    "/r23/gesture.js": os.path.join(P, "scripts/proto/r23/page/gesture.js"),
    "/r23/glasses.js": os.path.join(P, "scripts/proto/r23/page/glasses.js"),
    "/r23/pinch.js": os.path.join(P, "scripts/proto/r23/page/pinch.js"),
    "/r23/tracker-worker.js": os.path.join(P, "scripts/proto/r23/page/tracker-worker.js"),
}
tot_raw = tot_gz = 0
for name, f in files.items():
    if not os.path.exists(f):
        print("MISSING", name, f)
        continue
    b = open(f, "rb").read()
    c = zlib.compressobj(9, zlib.DEFLATED, 31)
    gz = len(c.compress(b) + c.flush())
    tot_raw += len(b)
    tot_gz += gz
    print(name, "raw", len(b), "gzip9", gz)
print("TOTAL raw", tot_raw, "gzip9", tot_gz)
try:
    import brotli  # noqa
    print("brotli module: yes")
except Exception:
    print("brotli module: no")
