"""Checker v2: print request time (ms_before) and finish time (ms_after) of chosen shots in
r5's burst-*.json files, to see how wide the time window of each screenshot really is.

usage: python -I burst_gaps.py BURST_FOLDER [FILE_PREFIX ...]   e.g. ... front b05 b06
"""
import glob
import json
import os
import sys


def main():
    folder = sys.argv[1]
    want = sys.argv[2:]
    for path in sorted(glob.glob(os.path.join(folder, "burst-*.json"))):
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        print(os.path.basename(path), "started", data.get("started"))
        for s in data.get("shots", []):
            if not want or any(s["file"].startswith(w) for w in want):
                print(f"  {s['file']:18s} requested {s['ms_before'] / 1000:6.2f} s  finished {s['ms_after'] / 1000:6.2f} s"
                      f"  window {(s['ms_after'] - s['ms_before']) / 1000:5.2f} s")


if __name__ == "__main__":
    main()
