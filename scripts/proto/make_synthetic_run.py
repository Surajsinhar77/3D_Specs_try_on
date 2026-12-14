"""Self-check of analyze_gesture_run.py on a made-up run with known answers (r17).

Run without -I:  C:\\Python313\\python.exe scripts\\proto\\make_synthetic_run.py
Writes a fake video folder results/rig/videos/zz-synthetic/ (truth, events, meta) and a fake run
results/proto/gesture-tryon/zz-synthetic/ (run.json, page-log.json), with:
  5 pinch events like head-v3-pinch; the "page" grabs 3 frames after the true grab, releases
  4 frames after the true release, is ON_FACE 5 frames after that; while HELD its grab point is
  the true pinch point of 2 frames EARLIER plus an offset of (+3, -2) px plus noise of 1 px;
  one false grab is planted at frame 60 (before event 1).
Then runs the analysis and checks: grabs 5, put back 5, false grabs 1, lag k = 2 (+-0.25),
offset (3, -2) (+-0.5). Deletes both folders at the end (they are made-up data).
"""
import csv
import json
import os
import shutil
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT = os.path.dirname(os.path.dirname(HERE))
VID = os.path.join(PROJECT, "results", "rig", "videos", "zz-synthetic")
RUN = os.path.join(PROJECT, "results", "proto", "gesture-tryon", "zz-synthetic")


def main():
    os.makedirs(VID, exist_ok=True)
    os.makedirs(RUN, exist_ok=True)
    rng = np.random.default_rng(7)
    events = []
    rows = []
    phase = ["none"] * 1050
    event = [0] * 1050
    c = [0.0] * 1050
    for e, T in enumerate([3, 9, 15, 21, 27], start=1):
        s = T * 30
        for n in range(s, s + 150):
            event[n] = e
            u = (n - s) / 30
            phase[n] = "approach" if u < 0.6 else "wait" if u < 0.9 else "hold" if u < 3.9 else "rest" if u < 4.4 else "leave"
            c[n] = 1.0 if 0.9 + 0.1 <= u < 3.9 + 0.1 else 0.0
        grab = next(n for n in range(s, s + 150) if c[n] >= 0.5)
        rel = next(n for n in range(grab, s + 150) if c[n] < 0.5)
        events.append({"event": e, "start_frame": s, "end_frame": s + 149, "arrive_frame": s + 18, "first_shown_frame": s + 3,
                       "grab_frame": grab, "release_frame": rel, "closed_on_arrival": False})
    px = 250 + 120 * np.sin(np.arange(1050) / 20.0)
    py = 190 + 60 * np.cos(np.arange(1050) / 25.0)
    head = ["frame", "time_s", "segment", "event", "phase", "yaw_deg", "pitch_deg", "roll_deg", "eye_r_px", "eye_r_py", "eye_l_px", "eye_l_py",
            "bridge_px", "bridge_py", "eye_dist_px", "hinge_r_px", "hinge_r_py", "hand_shown", "pinch_px", "pinch_py", "pinch_c", "tip_dist_mm",
            "tip_ratio", "closed", "hand_roll_deg", "approach", "away"]
    with open(os.path.join(VID, "zz-synthetic-truth.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(head)
        for n in range(1050):
            shown = 1 if event[n] else 0
            w.writerow([n, n / 30, phase[n], event[n], phase[n], 0, 0, 0, 285, 200, 355, 200, 320, 195, 70, 245, 192, shown,
                        f"{px[n]:.3f}" if shown else "", f"{py[n]:.3f}" if shown else "", c[n], 12, 0.13, int(c[n] >= 0.5), 0, 0, 0])
    with open(os.path.join(VID, "zz-synthetic-events.json"), "w") as f:
        json.dump(events, f)
    with open(os.path.join(VID, "zz-synthetic-meta.json"), "w") as f:
        json.dump({"video": "zz-synthetic", "motion": "pinch", "code": {"layout": {"cells": 28, "cell": 8, "top": {"x": 208, "y": 4, "horizontal": True},
                   "left": {"x": 4, "y": 128, "horizontal": False}, "right": {"x": 628, "y": 128, "horizontal": False}}}}, f)
    # the made-up page log: 36 s, every camera frame worked on, frames 0..1049 then 0..29 (second pass)
    log = []
    state = "ON_FACE"
    held_from = {ev["grab_frame"] + 3: ev for ev in events}
    rel_at = {ev["release_frame"] + 4: ev for ev in events}
    on_at = {ev["release_frame"] + 9: ev for ev in events}
    for i, n in enumerate(list(range(1050)) + list(range(30))):
        ev = None
        if i < 1050:
            if n == 60:
                ev = "grab"          # the planted false grab (immediately let go below)
            if n == 62:
                ev = "release-face"
            if n in held_from:
                state, ev = "HELD", "grab"
            if n in rel_at:
                state, ev = "RETURNING", "release-face"
            if n in on_at:
                state, ev = "ON_FACE", "on-face"
        grab_pt = None
        if state == "HELD" and i < 1050:
            k = max(0, n - 2)
            grab_pt = [float(px[k] + 3 + rng.normal(0, 1)), float(py[k] - 2 + rng.normal(0, 1))]
        log.append({"i": i + 1, "t": 1000 + i * 33.333, "code": n, "cap": None, "pf": i, "snap_ms": 0.5, "code_ms": 0.3, "face_ms": 9.0,
                    "hand_ms": 12.0, "draw_ms": 3.0, "total_ms": 25.0, "done_at": 1000 + i * 33.333 + 25, "state": state, "ev": ev, "from": state,
                    "face": "found", "hand": 1, "r": 0.1, "pinch": [float(px[n]), float(py[n])], "grab_pt": grab_pt, "anchor": [320, 200], "S": 70,
                    "snapKind": "frame"})
    with open(os.path.join(RUN, "page-log.json"), "w") as f:
        json.dump({"log": log}, f)
    with open(os.path.join(RUN, "run.json"), "w") as f:
        json.dump({"run": "zz-synthetic", "video": "zz-synthetic", "cpu": 1, "delegate": "GPU", "validity": "VALID", "pageStatus": "saved",
                   "shots": [], "viewport": {"w": 1280, "h": 760}}, f)
    out = subprocess.run([sys.executable, os.path.join(HERE, "analyze_gesture_run.py"), "zz-synthetic"], capture_output=True, text=True)
    print(out.stdout[-3000:], out.stderr[-3000:])
    with open(os.path.join(RUN, "summary.json")) as f:
        s = json.load(f)
    lf = s["sync"]["lag_fit"]
    checks = {
        "grabs 5": s["grabs_ok"] == 5, "put back 5": s["put_back_ok"] == 5, "false grabs 1": s["false_grabs"] == 1,
        "lag 2 +-0.25": abs(lf["k"] - 2) <= 0.25, "offset (3,-2) +-0.5": abs(lf["offset_px"][0] - 3) <= 0.5 and abs(lf["offset_px"][1] + 2) <= 0.5,
        "grab delay 3": all(d["grab_delay_frames"] == 3 for d in s["events"]),
    }
    for k, v in checks.items():
        print(("PASS " if v else "FAIL ") + k)
    shutil.rmtree(VID)
    shutil.rmtree(RUN)
    print("made-up folders deleted")
    sys.exit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
