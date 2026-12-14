"""Print one event of a run picture by picture (r18): frame, truth phase and closedness, the
page's reading and cues, state and event, pinch point distance to the true hinge in eye distances.
Usage: C:\\Python313\\python.exe -I scripts\\proto\\show_timeline.py RUN EVENT
Reads results/proto/gesture-tryon/RUN/page-log.json and run.json, and the video's truth."""
import csv
import json
import math
import os
import sys

here = os.path.dirname(os.path.abspath(__file__))
root = os.path.join(here, "..", "..")
run, event = sys.argv[1], int(sys.argv[2])
with open(os.path.join(root, "results", "proto", "gesture-tryon", run, "run.json"), encoding="utf-8") as f:
    rec = json.load(f)
with open(os.path.join(root, "results", "proto", "gesture-tryon", run, "page-log.json"), encoding="utf-8") as f:
    log = json.load(f)["log"]
with open(os.path.join(root, "results", "rig", "videos", rec["video"], f"{rec['video']}-truth.csv"), encoding="utf-8") as f:
    truth = list(csv.DictReader(f))
prev = None
for r in log:
    c = r.get("code")
    if c is None or c < 0 or c >= len(truth):
        continue
    if prev is not None and c < prev - 500:
        break
    prev = c
    t = truth[c]
    if int(t["event"]) != event:
        continue
    dn = ""
    if r.get("pinch") and t["hinge_r_px"]:
        dn = f"{math.hypot(r['pinch'][0] - float(t['hinge_r_px']), r['pinch'][1] - float(t['hinge_r_py'])) / float(t['eye_dist_px']):.2f}"
    print(f"{c:4d} {t['phase']:8s} c={float(t['pinch_c']):.2f} read={str(r.get('read')):7s} cues={r.get('cues')} r={r.get('r')} "
          f"dS={dn:5s} {r['state']:9s} {r.get('ev') or ''}")
