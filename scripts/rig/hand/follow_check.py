"""r15: during the cover, do the glasses follow the head (tracking) or stay where they were
(held)? For runs on head-v2-hand-turn, where the head turns while the hand is up.

    C:\\Python313\\python.exe scripts\\rig\\hand\\follow_check.py PRODUCT RUN

For every screen whose shown frame is inside an event's cover (zone-enter to leave) and on
which at least one lens opening was found, it compares the lens centre with two predictions
from the run's own fit (summary.json): at the shown frame's true pose ("follows"), and at the
pose of the frame before the hand entered the zone ("held"). Prints per event the median
distances in units of S, and the head's turn between the two poses.
"""
import csv
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "measure"))
import mtools as mt  # noqa: E402


def main(product, run, summary_name="summary.json"):
    out_dir = os.path.join(mt.PROJECT, "results", "rig", "hand", product, run)
    with open(os.path.join(out_dir, summary_name), encoding="utf-8") as f:
        s = json.load(f)
    video = mt.Video(s["video"])
    with open(os.path.join(mt.VIDEOS, video.name, f"{video.name}-hand-events.json"), encoding="utf-8") as f:
        events = {e["event"]: e for e in json.load(f)["events"]}
    gap = np.linalg.norm(video.landmarks["eye_r"] - video.landmarks["eye_l"])
    k = s["fit"]["lag_frames"]
    pts = {"r": video.landmarks["eye_r"] + np.array(s["fit"]["lens_points_vs_eyes_in_eye_distances"]["right"]) * gap,
           "l": video.landmarks["eye_l"] + np.array(s["fit"]["lens_points_vs_eyes_in_eye_distances"]["left"]) * gap}
    per = {}
    with open(os.path.join(out_dir, "frames.csv"), encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if not r["n_prod"] or not r["event"] or r["event"] == "0":
                continue
            n = int(r["n_prod"])
            e = events[int(r["event"])]
            if not (e["zone_enter_frame"] <= n < e["leave_frame"]):
                continue
            t = video.rows[n]
            S = t["eye_dist_px"] / max(math.cos(math.radians(t["yaw_deg"])), 0.5)
            held_n = e["zone_enter_frame"] - 1
            for side in ("r", "l"):
                if not r[f"{side}_x"]:
                    continue
                m = np.array([float(r[f"{side}_x"]), float(r[f"{side}_y"])])
                follow = mt.project(video, np.array([n - k]), pts[side])[0]
                held = mt.project(video, np.array([held_n - k]), pts[side])[0]
                per.setdefault(e["event"], []).append((np.linalg.norm(m - follow) / S, np.linalg.norm(m - held) / S,
                                                       abs(t["yaw_deg"] - video.rows[held_n]["yaw_deg"]),
                                                       np.linalg.norm(follow - held) / S))
    print(f"{product}/{run} ({video.name}), lag {k} frames")
    for ev, v in sorted(per.items()):
        a = np.array(v)
        late = a[a[:, 2] >= 8]          # screens where the head has turned 8 degrees or more since the hand came
        print(f"  event {ev}: lens observations {len(a)}; with the head turned >= 8 deg since the hand came: {len(late)}"
              + (f"; median distance to 'follows' {np.median(late[:, 0]):.3f} S, to 'held' {np.median(late[:, 1]):.3f} S, "
                 f"the two predictions {np.median(late[:, 3]):.3f} S apart, turn {np.median(late[:, 2]):.1f} deg" if len(late) else ""))


if __name__ == "__main__":
    main(*sys.argv[1:4])   # optional third argument: another summary file (e.g. summary-fitfrom28.json)
