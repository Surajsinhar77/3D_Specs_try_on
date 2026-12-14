# checker v7: stored size and gzip-9 size of the MediaPipe WASM runtime and the face model (read only).
import gzip, os
P = os.path.join(os.path.dirname(__file__), '..', '..', 'work', 'downloads')
for f in (os.path.join(P, 'mediapipe-tasks-vision-1.3.0', 'wasm', 'vision_wasm_internal.wasm'),
          os.path.join(P, 'face-landmarker', 'face_landmarker.task')):
    b = open(f, 'rb').read()
    print(os.path.basename(f), 'stored', len(b), 'gzip9', len(gzip.compress(b, 9)))
