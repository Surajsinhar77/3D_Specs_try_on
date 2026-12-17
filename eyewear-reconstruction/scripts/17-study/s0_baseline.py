"""Study 17, S0 / S7: hash every existing result file so the study can prove it changed nothing.

Usage: python s0_baseline.py write   -> results/17-study/s0-baseline.json
       python s0_baseline.py check   -> compares now with the saved baseline, prints differences
Reads only results/12-lens .. results/16-temple-tip, results/lens-contours-29.json, tests/snapshots,
tests/cases.json, data/shop-frames*/**/sizes.json.
"""
import glob
import hashlib
import json
import os
import sys

ER = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATTERNS = ["results/12-lens/**/*", "results/13-front/**/*", "results/14-hinge/**/*",
            "results/15-temple/**/*", "results/16-temple-tip/**/*", "results/lens-contours-29.json",
            "tests/snapshots/**/*", "tests/cases.json", "data/shop-frames*/**/sizes.json"]
OUT = os.path.join(ER, "results", "17-study", "s0-baseline.json")


def hashes():
    h = {}
    for p in PATTERNS:
        for f in glob.glob(os.path.join(ER, p), recursive=True):
            if os.path.isfile(f):
                rel = os.path.relpath(f, ER).replace("\\", "/")
                h[rel] = hashlib.sha256(open(f, "rb").read()).hexdigest()
    return h


def main():
    now = hashes()
    if sys.argv[1] == "write":
        json.dump({"n_files": len(now), "sha256": now}, open(OUT, "w", encoding="utf-8"), indent=0)
        print("baseline files", len(now))
    else:
        base = json.load(open(OUT, encoding="utf-8"))["sha256"]
        changed = [k for k in base if k in now and base[k] != now[k]]
        gone = [k for k in base if k not in now]
        new = [k for k in now if k not in base]
        print("baseline", len(base), "now", len(now), "changed", len(changed), "gone", len(gone),
              "new", len(new))
        for k in changed + gone + new:
            print(" ", k)


if __name__ == "__main__":
    main()
