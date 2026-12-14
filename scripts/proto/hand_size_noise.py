"""Design study (r18, version 3.1): how much the hand's size in the picture changes while the hand
rests or holds still, and while it is pulled. Hand size = perimeter of the palm triangle (wrist,
index knuckle, little-finger knuckle) in picture pixels, as app.js computes it.

Usage: C:\\Python313\\python.exe -I scripts\\proto\\hand_size_noise.py RUN [RUN ...]
Needs runs recorded with lmlog=1 (the D-* design runs). For each event: the size at the first
picture of the phase "touch" (touch videos) or "hold" (pinch videos), then the largest change
|ln(size / that size)| during that phase, and (pinch videos) at the end of the "away" phase.
DESIGN data only.
"""
import csv
import json
import math
import os
import sys

here = os.path.dirname(os.path.abspath(__file__))
root = os.path.join(here, "..", "..")
for run in sys.argv[1:]:
    with open(os.path.join(root, "results", "proto", "gesture-tryon", run, "run.json"), encoding="utf-8") as f:
        rec = json.load(f)
    with open(os.path.join(root, "results", "proto", "gesture-tryon", run, "page-log.json"), encoding="utf-8") as f:
        log = json.load(f)["log"]
    with open(os.path.join(root, "results", "rig", "videos", rec["video"], f"{rec['video']}-truth.csv"), encoding="utf-8") as f:
        truth = list(csv.DictReader(f))
    rows, prev = [], None
    for r in log:
        c = r.get("code")
        if c is None or c < 0 or c >= len(truth):
            continue
        if prev is not None and c < prev - 500:
            break
        prev = c
        if not r.get("hl"):
            continue
        p = [(r["hl"][3 * i], r["hl"][3 * i + 1]) for i in (0, 5, 17)]
        size = math.dist(p[0], p[1]) + math.dist(p[1], p[2]) + math.dist(p[0], p[2])
        rows.append((c, truth[c]["phase"], int(float(truth[c]["event"])), size))
    still = "touch" if rec["video"].endswith("touch") else "hold"
    for e in sorted({ev for _, _, ev, _ in rows if ev}):
        st = [s for c, ph, ev, s in rows if ev == e and ph == still]
        if not st:
            continue
        s0 = st[0]
        wob = max(abs(math.log(s / s0)) for s in st)
        away = [s for c, ph, ev, s in rows if ev == e and ph == "pause"]
        far = f", at the far point (pause) {max(abs(math.log(s / s0)) for s in away):.3f}" if away else ""
        print(f"{run} event {e}: largest size change while {still}: {wob:.3f} (ln ratio){far}")
