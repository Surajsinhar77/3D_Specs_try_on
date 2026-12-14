"""Design study (r18, version 3): three-way pinch readings (closed / open / unsure) from one or
more cues, on the cue tables written by pinch_cues.py. DESIGN data only.

Usage (from the project folder):  C:\\Python313\\python.exe -I scripts\\proto\\pinch_combo.py RUN [RUN ...]
Reads results/proto/gesture-tryon/design/cues-RUN.csv. For each candidate rule it prints, per
context (near / away / edge), how many truly closed pictures were read open (these can let go of
held glasses), how many truly open pictures were read closed (these can start a grab), how many
were read unsure, and in which truth phases the wrong readings fell.
"""
import collections
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT = os.path.dirname(os.path.dirname(HERE))


def rules():
    def r_v2(c):     # version 2: closed below 0.28, open above 0.42
        return "closed" if c["r_v2"] < 0.28 else "open" if c["r_v2"] > 0.42 else "unsure"

    def r2min(c):    # 2D, smallest of three thumb-index pairs over the 2D hand size
        return "closed" if c["r2_min"] < 0.33 else "open" if c["r2_min"] > 0.45 else "unsure"

    def r2min_and_3d(c):   # closed by 2D; open only when 2D and 3D both say open
        if c["r2_min"] < 0.33:
            return "closed"
        if c["r2_min"] > 0.45 and c["r3_min"] > 0.45:
            return "open"
        return "unsure"

    def r2min_bend(c):     # closed when 2D says closed and the index is bent; open when 2D open or index straight
        if c["r2_min"] < 0.33 and c["idx_bend"] > 50:
            return "closed"
        if c["r2_min"] > 0.45 or c["idx_bend"] < 45:
            return "open"
        return "unsure"

    def vote(c):           # 3 cues vote: 2D measure, 3D measure, index bend; 2 of 3 decide
        v = [c["r2_min"] < 0.33, c["r3_min"] < 0.40, c["idx_bend"] > 55]
        o = [c["r2_min"] > 0.45, c["r3_min"] > 0.50, c["idx_bend"] < 45]
        return "closed" if sum(v) >= 2 else "open" if sum(o) >= 2 else "unsure"

    return {"v2 (3D tips/palm)": r_v2, "2D min": r2min, "2D min, open needs 3D too": r2min_and_3d,
            "2D min + index bend": r2min_bend, "vote of 3": vote}


def main(runs):
    rows = []
    for run in runs:
        with open(os.path.join(PROJECT, "results", "proto", "gesture-tryon", "design", f"cues-{run}.csv"), encoding="utf-8") as f:
            for r in csv.DictReader(f):
                for k in ("r_v2", "r3_size", "r3_min", "r2_size", "r2_min", "r3i_size", "idx_bend", "thumb_bend", "edge_px"):
                    r[k] = float(r[k])
                rows.append(r)
    for name, rule in rules().items():
        print(f"\n== {name}")
        for ctx in ("near", "away", "edge"):
            sel = [r for r in rows if r["ctx"] == ctx and r["truth"] in ("closed", "open")]
            cnt = collections.Counter()
            bad_phase = collections.Counter()
            for r in sel:
                read = rule(r)
                cnt[(r["truth"], read)] += 1
                if (r["truth"], read) in (("closed", "open"), ("open", "closed")):
                    bad_phase[f"{r['truth']}->{read}@{r['phase']}"] += 1
            nc = sum(v for (t, _), v in cnt.items() if t == "closed")
            no = sum(v for (t, _), v in cnt.items() if t == "open")
            print(f"  {ctx:5s} closed {nc}: read open {cnt[('closed', 'open')]}, unsure {cnt[('closed', 'unsure')]} | "
                  f"open {no}: read closed {cnt[('open', 'closed')]}, unsure {cnt[('open', 'unsure')]} | wrong by phase {dict(bad_phase.most_common(6))}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    main(sys.argv[1:])
