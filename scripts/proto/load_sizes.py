"""What the prototype page loads, file by file: size as stored, and size after gzip (level 9), as
a server that compresses would send it (r18, version 3). Brotli is used too if Python's brotli
package is present (it is not installed for this project; then that column says so).

Usage (from the project folder):  C:\\Python313\\python.exe -I scripts\\proto\\load_sizes.py
Read only. The three.js file is read where it already is (D:, read only); the hand model too.
"""
import gzip
import os

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT = os.path.dirname(os.path.dirname(HERE))
MP = os.path.join(PROJECT, "work", "downloads", "mediapipe-tasks-vision-1.3.0")
FILES = [
    ("page: index.html", os.path.join(HERE, "gesture-tryon", "index.html"), "face"),
    ("page: app.js", os.path.join(HERE, "gesture-tryon", "app.js"), "face"),
    ("page: gesture.js", os.path.join(HERE, "gesture-tryon", "gesture.js"), "face"),
    ("page: pinch.js", os.path.join(HERE, "gesture-tryon", "pinch.js"), "face"),
    ("page: glasses.js", os.path.join(HERE, "gesture-tryon", "glasses.js"), "face"),
    ("three.js r160 (three.module.min.js)", r"D:\personal project\NEXA-3\web\gl\vendor\three.module.min.js", "face"),
    ("MediaPipe vision_bundle.mjs", os.path.join(MP, "vision_bundle.mjs"), "face"),
    ("MediaPipe vision_wasm_internal.js", os.path.join(MP, "wasm", "vision_wasm_internal.js"), "face"),
    ("MediaPipe vision_wasm_internal.wasm", os.path.join(MP, "wasm", "vision_wasm_internal.wasm"), "face"),
    ("face_landmarker.task", os.path.join(PROJECT, "work", "downloads", "face-landmarker", "face_landmarker.task"), "face"),
    ("page: hand-worker.js", os.path.join(HERE, "gesture-tryon", "hand-worker.js"), "hand"),
    ("hand_landmarker.task", r"D:\personal project\NEXA\assets\models\hand_landmarker.task", "hand"),
]
try:
    import brotli  # noqa: F401
    HAVE_BROTLI = True
except ImportError:
    HAVE_BROTLI = False

tot = {"face": [0, 0, 0], "hand": [0, 0, 0]}
for name, path, part in FILES:
    with open(path, "rb") as f:
        data = f.read()
    gz = len(gzip.compress(data, 9))
    br = len(brotli.compress(data, quality=11)) if HAVE_BROTLI else None
    tot[part][0] += len(data)
    tot[part][1] += gz
    tot[part][2] += br or 0
    print(f"{part:4s}  {name:40s} {len(data):>11,d} bytes   gzip-9 {gz:>11,d}" + (f"   brotli-11 {br:>11,d}" if br else ""))
for part in ("face", "hand"):
    raw, gz, br = tot[part]
    print(f"total, part '{part}': {raw:,d} bytes as stored, {gz:,d} after gzip-9" + (f", {br:,d} after brotli-11" if HAVE_BROTLI else ""))
raw = tot["face"][0] + tot["hand"][0]
gz = tot["face"][1] + tot["hand"][1]
print(f"total, all: {raw:,d} bytes as stored, {gz:,d} after gzip-9")
print("brotli: " + ("measured" if HAVE_BROTLI else "NOT measured (Python's brotli package is not installed; not installed for this)"))
