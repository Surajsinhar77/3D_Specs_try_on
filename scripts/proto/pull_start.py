"""How soon the drawn glasses start to move after the hand begins to pull (r18, version 3).

Usage: C:\\Python313\\python.exe -I scripts\\proto\\pull_start.py RUN [RUN ...]
Reads results/proto/gesture-tryon/RUN/frames.csv (made by analyze_gesture_run.py). For each event
of a pinch video: the true pull start = the first frame whose truth phase is "away"; the glasses'
place before it = the drawn anchor (glasses centre) in the last worked picture before that frame;
the answer = frames from the pull start to the first worked picture whose drawn anchor is 3 px or
more from that place. (The head is still during the events of every pinch video, so the glasses
on the face do not move by themselves.) Prints each event and the median.
"""
import csv
import math
import os
import statistics
import sys

here = os.path.dirname(os.path.abspath(__file__))
for run in sys.argv[1:]:
    with open(os.path.join(here, "..", "..", "results", "proto", "gesture-tryon", run, "frames.csv"), encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f)]
    out, grip_out = [], []
    for r in rows:
        r["truth_event"] = str(int(float(r["truth_event"]))) if r["truth_event"] != "" else "0"
    events = sorted({int(r["truth_event"]) for r in rows if r["truth_event"] != "0"})
    for e in events:
        ev = [r for r in rows if r["truth_event"] == str(e)]
        away = [int(r["code"]) for r in ev if r["truth_phase"] == "away"]
        if not away:
            continue
        a0 = min(away)
        before = [r for r in ev if int(r["code"]) < a0 and r["anchor_x"] != ""]
        if not before:
            continue
        bx, by = float(before[-1]["anchor_x"]), float(before[-1]["anchor_y"])
        moved = [int(r["code"]) for r in ev if int(r["code"]) >= a0 and r["anchor_x"] != ""
                 and math.hypot(float(r["anchor_x"]) - bx, float(r["anchor_y"]) - by) >= 3]
        out.append((e, moved[0] - a0 if moved else None))
        grip_out.append((e, sum(1 for r in ev if r["state"] == "GRIP" and r["truth_phase"] in ("away", "pause", "back"))))
    vals = [v for _, v in out if v is not None]
    print(f"{run}: frames from the pull start to the glasses moving 3 px, per event {out}; median {statistics.median(vals) if vals else None}")
    print(f"{run}: pictures still in GRIP (glasses on the face) while the hand is away (truth phases away, pause, back), per event {grip_out}")
