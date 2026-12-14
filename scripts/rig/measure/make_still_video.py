"""Makes results/rig/videos/head-still-front/: the head of head-v1-front held still, facing
the camera, for 35 s (1,050 frames), each frame with its own frame-number code. For start-up
measurements: the motion videos start turning 3 s after the camera opens, so a product that
needs a frontal face to start would be timed partly on the motion. Run without -I.

How: frame n = frame (n mod 90) of head-v1-front (the "still" segment, 0-3 s: the same pose,
fresh noise), with the code cells rewritten to n. Truth: row 0 of head-v1-front for every
frame (segment "still"). Meta and background copied, with a note.
Usage: C:\\Python313\\python.exe make_still_video.py
"""
import csv
import json
import os
import shutil

import numpy as np

import mtools as mt

SRC, DST = "head-v1-front", "head-still-front"


def code_cells(n):
    bits = [(n >> i) & 1 for i in range(10, -1, -1)]
    bits.append(sum(bits) % 2)
    return [1, 0] + bits + bits[::-1] + [0, 1]


def main():
    sdir = os.path.join(mt.VIDEOS, SRC)
    ddir = os.path.join(mt.VIDEOS, DST)
    os.makedirs(ddir, exist_ok=True)
    meta = mt.read_meta(sdir)
    layout = meta["code"]["layout"]
    cell = layout["cell"]
    src = open(os.path.join(sdir, f"{SRC}.y4m"), "rb")
    header = src.readline()
    start = len(header)
    fb = mt.W * mt.H * 3 // 2
    tag = b"FRAME\n"
    with open(os.path.join(ddir, f"{DST}.y4m"), "wb") as out:
        out.write(header)
        for n in range(mt.NFRAMES):
            src.seek(start + (n % 90) * (len(tag) + fb) + len(tag))
            buf = np.frombuffer(src.read(fb), dtype=np.uint8).copy()
            y = buf[:mt.W * mt.H].reshape(mt.H, mt.W)
            u = buf[mt.W * mt.H:mt.W * mt.H * 5 // 4].reshape(mt.H // 2, mt.W // 2)
            v = buf[mt.W * mt.H * 5 // 4:].reshape(mt.H // 2, mt.W // 2)
            for key in ("top", "left", "right"):
                p = layout[key]
                for k, c in enumerate(code_cells(n)):
                    x0 = p["x"] + (k * cell if p["horizontal"] else 0)
                    y0 = p["y"] + (0 if p["horizontal"] else k * cell)
                    y[y0:y0 + cell, x0:x0 + cell] = 235 if c else 16      # video range white / black
                    u[y0 // 2:(y0 + cell) // 2, x0 // 2:(x0 + cell) // 2] = 128
                    v[y0 // 2:(y0 + cell) // 2, x0 // 2:(x0 + cell) // 2] = 128
            out.write(tag)
            out.write(buf.tobytes())
    src.close()
    with open(os.path.join(sdir, f"{SRC}-truth.csv"), newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    head, row0 = rows[0], rows[1]
    with open(os.path.join(ddir, f"{DST}-truth.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(head)
        for n in range(mt.NFRAMES):
            r = list(row0)
            r[0] = str(n)
            r[1] = f"{n / mt.FPS:.4f}"
            r[2] = "still"
            w.writerow(r)
    meta["video"] = DST
    meta["motion"] = "still (made by scripts/rig/measure/make_still_video.py from frames 0-89 of head-v1-front)"
    meta["motion_segments_s"] = [{"name": "still", "from": 0, "to": 35}]
    with open(os.path.join(ddir, f"{DST}-meta.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, indent=2)
    shutil.copyfile(os.path.join(sdir, "background.png"), os.path.join(ddir, "background.png"))
    # check: every frame's code reads back
    v = mt.Video(DST)
    bad = 0
    for n in range(0, mt.NFRAMES, 1):
        img = v.frame(n)
        got, _ = mt.decode_frame(img[:, :, 1], mt.Affine([[1, 0, 0], [0, 1, 0]]), v.layout)
        if got != n:
            bad += 1
    print(f"{DST}: {mt.NFRAMES} frames written, {os.path.getsize(os.path.join(ddir, DST + '.y4m'))} bytes; "
          f"codes read back wrong in {bad} frames")


if __name__ == "__main__":
    main()
