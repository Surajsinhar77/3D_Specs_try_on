# r20 (2026-12-11), way 3 (smaller files): from Google's face_landmarker.task already on this PC
# (work/downloads/face-landmarker/, Apache 2.0) write into work/r20/:
#   face_detector.tflite          the face detector part alone (BlazeFace short-range), bytes unchanged
#   face_landmarker_noblend.task  the same bundle without face_blendshapes.tflite (the expressions
#                                 model, not used by the prototype); parts stored as in the original
# Nothing is downloaded. Prints the sizes and SHA-256 of what it wrote.
# Usage: C:\Python313\python.exe -I scripts\proto\make_small_face.py
import hashlib
import os
import zipfile

PROJECT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(PROJECT, 'work', 'downloads', 'face-landmarker', 'face_landmarker.task')
OUT = os.path.join(PROJECT, 'work', 'r20')
os.makedirs(OUT, exist_ok=True)


def sha(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()


with zipfile.ZipFile(SRC) as z:
    det = os.path.join(OUT, 'face_detector.tflite')
    with open(det, 'wb') as f:
        f.write(z.read('face_detector.tflite'))
    nob = os.path.join(OUT, 'face_landmarker_noblend.task')
    with zipfile.ZipFile(nob, 'w', compression=zipfile.ZIP_STORED) as o:
        for i in z.infolist():
            if i.filename == 'face_blendshapes.tflite':
                continue
            o.writestr(i, z.read(i.filename))
for p in (SRC, det, nob):
    print(f'{os.path.relpath(p, PROJECT)}: {os.path.getsize(p):,} bytes, sha256 {sha(p)}')
