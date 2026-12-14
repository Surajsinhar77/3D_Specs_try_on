"""Design study (r18, version 3): how well different hand-point cues tell a closed pinch from an
open one, next to the face and away from it, at the picture's edge and inside it.

Run without -I (numpy), from the project folder:
    C:\\Python313\\python.exe scripts\\proto\\pinch_cues.py RUN [RUN ...]

Reads results/proto/gesture-tryon/RUN/page-log.json (made with lmlog=1: the 21 hand points of
every picture, image pixels "hl" and 3D millimetres "hw") and the video's truth. For every worked
picture with a hand found and a truth pinch state that is clear (truth pinch_c >= 0.9 = closed,
<= 0.1 = open), it computes the cues below and prints, per context, the spread of each cue for
closed and for open pictures (min, 5th, 50th, 95th percentile, max), and how many pictures a
threshold halfway between would get wrong. Contexts: "near" = the true pinch point within 1.1 eye
distances of the true hinge; "away" = farther; "edge" = any hand point within 12 px of the
picture's edge (or outside it). Writes results/proto/gesture-tryon/design/cues-<RUN>.csv.
This is DESIGN data: the videos read here can no longer judge a rule chosen from it.
"""
import csv
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(PROJECT, "scripts", "rig"))
import rig_tools as rt  # noqa: E402

W, H = 640, 480


def pts(flat):
    a = np.array(flat, dtype=float).reshape(21, 3)
    return a


def d(a, i, j):
    return float(np.linalg.norm(a[i] - a[j]))


def angle(a, i, j, k):
    """Bend at j (0 = straight), degrees."""
    u = a[i] - a[j]
    v = a[k] - a[j]
    c = np.dot(u, v) / (np.linalg.norm(u) * np.linalg.norm(v) + 1e-9)
    return 180.0 - math.degrees(math.acos(max(-1.0, min(1.0, c))))


def cues(hl, hw):
    """hl: image points (px, z in px), hw: 3D points (mm)."""
    w3 = pts(hw)
    i2 = pts(hl)[:, :2]
    i3 = pts(hl)
    palm3 = d(w3, 0, 9)
    size3 = (d(w3, 0, 5) + d(w3, 5, 17) + d(w3, 0, 17) + d(w3, 0, 9) + d(w3, 5, 6) + d(w3, 9, 10)) / 6
    size2 = (d(i2, 0, 5) + d(i2, 5, 17) + d(i2, 0, 17) + d(i2, 0, 9)) / 4
    return {
        "r_v2": d(w3, 4, 8) / palm3,                     # version 2's measure (3D tips over palm length)
        "r3_size": d(w3, 4, 8) / size3,                  # 3D tips over a mean of 6 hand bones
        "r3_min": min(d(w3, 4, 8), d(w3, 4, 7), d(w3, 3, 8)) / size3,   # thumb to index, nearest of 3 pairs
        "r2_size": d(i2, 4, 8) / size2,                  # 2D tips over the 2D hand size
        "r2_min": min(d(i2, 4, 8), d(i2, 4, 7), d(i2, 3, 8)) / size2,
        "r3i_size": d(i3, 4, 8) / (sum(d(i3, a, b) for a, b in ((0, 5), (5, 17), (0, 17), (0, 9))) / 4),   # image x,y with MediaPipe's z
        "idx_bend": angle(w3, 5, 6, 7) + angle(w3, 6, 7, 8),          # index finger bend, degrees
        "thumb_bend": angle(w3, 2, 3, 4),
        "tip_gap_mm": d(w3, 4, 8),
        "palm_mm": palm3,
        "edge_px": float(min(i2[:, 0].min(), i2[:, 1].min(), W - i2[:, 0].max(), H - i2[:, 1].max())),
    }


def main(runs):
    out_dir = os.path.join(PROJECT, "results", "proto", "gesture-tryon", "design")
    os.makedirs(out_dir, exist_ok=True)
    allrows = []
    for run in runs:
        rdir = os.path.join(PROJECT, "results", "proto", "gesture-tryon", run)
        with open(os.path.join(rdir, "run.json"), encoding="utf-8") as f:
            rec = json.load(f)
        with open(os.path.join(rdir, "page-log.json"), encoding="utf-8") as f:
            page = json.load(f)
        vdir = os.path.join(PROJECT, "results", "rig", "videos", rec["video"])
        truth = rt.read_truth(os.path.join(vdir, f"{rec['video']}-truth.csv"))
        prev, passno = None, 0
        rows = []
        for r in page["log"]:
            c = r.get("code")
            if c is None or c < 0:
                continue
            if prev is not None and c < prev - 500:
                passno += 1
            prev = c
            if passno != 0 or c >= len(truth) or not r.get("hl"):
                continue
            t = truth[c]
            if t["hand_shown"] != 1 or t["pinch_px"] == "":
                continue
            pc = float(t["pinch_c"])
            state = "closed" if pc >= 0.9 else "open" if pc <= 0.1 else "between"
            S = float(t["eye_dist_px"])
            dn = math.hypot(t["pinch_px"] - t["hinge_r_px"], t["pinch_py"] - t["hinge_r_py"]) / S
            cu = cues(r["hl"], r["hw"])
            ctx = "edge" if cu["edge_px"] < 12 else ("near" if dn <= 1.1 else "away")
            row = {"run": run, "code": c, "phase": t["phase"], "event": t["event"], "truth": state, "pinch_c": pc,
                   "near_S": round(dn, 3), "ctx": ctx, "hs": r.get("hs"), **{k: round(v, 4) for k, v in cu.items()}}
            rows.append(row)
        with open(os.path.join(out_dir, f"cues-{run}.csv"), "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            w.writeheader()
            w.writerows(rows)
        allrows += rows
        print(f"{run}: {rec['video']}: {len(rows)} pictures with a hand and truth")
    names = ["r_v2", "r3_size", "r3_min", "r2_size", "r2_min", "r3i_size", "idx_bend", "thumb_bend", "tip_gap_mm", "hs"]
    for ctx in ("near", "away", "edge", "all"):
        sel = [r for r in allrows if ctx == "all" or r["ctx"] == ctx]
        cl = [r for r in sel if r["truth"] == "closed"]
        op = [r for r in sel if r["truth"] == "open"]
        print(f"\n== context {ctx}: closed {len(cl)}, open {len(op)} pictures")
        for n in names:
            a = np.array([r[n] for r in cl if r[n] is not None], dtype=float)
            b = np.array([r[n] for r in op if r[n] is not None], dtype=float)
            if not len(a) or not len(b):
                continue
            q = lambda x: [round(float(np.percentile(x, p)), 3) for p in (0, 5, 50, 95, 100)]
            # best single threshold (either direction) and its errors
            best = None
            for th in np.unique(np.concatenate([a, b])):
                e1 = int((a > th).sum() + (b <= th).sum())     # closed is low
                e2 = int((a < th).sum() + (b >= th).sum())     # closed is high
                for e, side in ((e1, "closed below"), (e2, "closed above")):
                    if best is None or e < best[0]:
                        best = (e, side, float(th))
            print(f"  {n:11s} closed {q(a)}  open {q(b)}  best cut {best[1]} {best[2]:.3f}: {best[0]} wrong of {len(a) + len(b)}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    main(sys.argv[1:])
