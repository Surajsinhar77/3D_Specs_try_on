"""r15: does the product's shown picture slow down while the hand is over the eyes?

    C:\\Python313\\python.exe -I scripts\\rig\\hand\\rate_by_phase.py PRODUCT/RUN [PRODUCT/RUN ...]

From frames.csv: the times at which the product's shown camera frame changes. Each interval
between two changes is put in "cover" when the later frame lies from the zone-enter frame to
9 frames after the leave frame of an event, else in "no hand" when the shown frame has no hand
in the picture. Prints the median and 90th percentile interval (ms) and the shown rate from
the median, for both.
"""
import csv
import json
import os
import statistics
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))


def main(args):
    for pr in args:
        d = os.path.join(PROJECT, "results", "rig", "hand", pr)
        with open(os.path.join(d, "summary.json"), encoding="utf-8") as f:
            video = json.load(f)["video"]
        vd = os.path.join(PROJECT, "results", "rig", "videos", video)
        with open(os.path.join(vd, f"{video}-hand-events.json"), encoding="utf-8") as f:
            events = json.load(f)["events"]
        with open(os.path.join(vd, f"{video}-truth.csv"), encoding="utf-8") as f:
            hand_px = [int(r["hand_px"]) for r in csv.DictReader(f)]
        rows = []
        with open(os.path.join(d, "frames.csv"), encoding="utf-8") as f:
            for r in csv.DictReader(f):
                if r["n_prod"]:
                    rows.append((float(r["ts"]), int(r["n_prod"]), r["present"] == "1"))
        rows.sort()
        first = next((i for i, r in enumerate(rows) if r[2]), 0)
        rows = rows[first:]
        cover, clear = [], []
        last_t, last_n = None, None
        for t, n, _ in rows:
            if last_n is not None and n != last_n:
                iv = (t - last_t) * 1000
                if any(e["zone_enter_frame"] <= n <= e["leave_frame"] + 9 for e in events):
                    cover.append(iv)
                elif hand_px[n] == 0:
                    clear.append(iv)
            if n != last_n:
                last_t, last_n = t, n

        def stat(v):
            if len(v) < 5:
                return f"n={len(v)}"
            q = sorted(v)
            med = statistics.median(q)
            return f"n={len(v)} median {med:.1f} ms ({1000 / med:.1f} a second), 90th pct {q[int(0.9 * (len(q) - 1))]:.1f} ms"
        print(f"{pr}: no hand: {stat(clear)} | cover: {stat(cover)}")


if __name__ == "__main__":
    main(sys.argv[1:])
