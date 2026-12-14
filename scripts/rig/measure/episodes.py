"""Loss episodes: stretches of screens, after the first glasses, where the product's picture
is read but no glasses are shown. One line per episode: when it started (s after the click),
how long it lasted (s), the camera frame and motion segment where it started and ended.
Reads frames.csv of each run (no -I):
    C:\\Python313\\python.exe episodes.py PRODUCT RUN [RUN ...]"""
import csv
import json
import os
import sys

import mtools as mt


def main():
    product, runs = sys.argv[1], sys.argv[2:]
    for run in runs:
        d = os.path.join(mt.PROJECT, "results", "rig", "measure", product, run)
        if not os.path.exists(os.path.join(d, "frames.csv")):
            print(f"== {run}: no frames.csv")
            continue
        with open(os.path.join(d, "run.json"), encoding="utf-8") as f:
            video = mt.Video(json.load(f)["config"]["video"])
        with open(os.path.join(d, "frames.csv"), encoding="utf-8") as f:
            rows = [r for r in csv.DictReader(f) if r["n_prod"] != "" and float(r["t"]) >= 0]
        rows.sort(key=lambda r: float(r["ts"]))
        first = next((i for i, r in enumerate(rows) if r["present"] == "1"), None)
        if first is None:
            print(f"== {run}: glasses never shown")
            continue
        eps, cur = [], None
        for r in rows[first:]:
            if r["present"] != "1":
                if cur is None:
                    cur = [r, r]
                else:
                    cur[1] = r
            elif cur is not None:
                eps.append((cur[0], cur[1], r))
                cur = None
        if cur is not None:
            eps.append((cur[0], cur[1], None))
        total = float(rows[-1]["t"]) - float(rows[first]["t"])
        lost = sum((float(b["t"]) if b else float(e["t"])) - float(a["t"]) for a, e, b in eps)
        print(f"== {product}/{run}: {len(eps)} loss episodes; glasses missing {lost:.2f} s of {total:.2f} s after the first glasses")
        for a, e, b in eps:
            dur = (float(b["t"]) if b else float(e["t"])) - float(a["t"])
            na, nb = int(a["n_prod"]), int(b["n_prod"]) if b else None
            print(f"   from {float(a['t']):6.2f} s for {dur:5.2f} s{'' if b else ' (to the end of the run)'}: "
                  f"camera frame {na} ({video.segment[na]}) to {nb if nb is not None else '-'} ({video.segment[nb] if nb is not None else '-'})")


if __name__ == "__main__":
    main()
