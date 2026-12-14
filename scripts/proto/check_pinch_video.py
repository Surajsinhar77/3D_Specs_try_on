"""Check that every frame of an r17 pinch video carries its own frame number (r17).

Run without -I:  C:\\Python313\\python.exe scripts\\proto\\check_pinch_video.py VIDEO [VIDEO ...]
Reads results/rig/videos/VIDEO/VIDEO.y4m frame by frame (grey plane only) and decodes the
rig's frame code with rig_tools (all three copies); prints how many frames read right.
"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(PROJECT, "scripts", "rig"))
import rig_tools as rt  # noqa: E402


def check(video):
    vdir = os.path.join(PROJECT, "results", "rig", "videos", video)
    meta = rt.read_meta(vdir)
    layout = meta["code"]["layout"]
    w, h = meta["width"], meta["height"]
    frame_bytes = w * h * 3 // 2
    right = wrong = 0
    bad = []
    with open(os.path.join(vdir, f"{video}.y4m"), "rb") as f:
        f.readline()                                   # stream header
        n = 0
        while True:
            head = f.readline()
            if not head:
                break
            data = f.read(frame_bytes)
            if len(data) < frame_bytes:
                break
            gray = np.frombuffer(data, dtype=np.uint8, count=w * h).reshape(h, w)
            got, _ = rt.decode(gray, rt.Mapping(), layout)
            if got == n:
                right += 1
            else:
                wrong += 1
                if len(bad) < 10:
                    bad.append((n, got))
            n += 1
    print(f"{video}: {n} frames, code right {right}, wrong {wrong}{'; first wrong: ' + str(bad) if bad else ''}")
    return wrong == 0 and n == meta["frames"]


if __name__ == "__main__":
    ok = all([check(v) for v in sys.argv[1:]])
    sys.exit(0 if ok else 1)
