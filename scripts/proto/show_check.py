"""Print the short form of a check-frames result (r17).
Usage: C:\\Python313\\python.exe -I scripts\\proto\\show_check.py VIDEO [DIR=preview]
Reads results/proto/gesture-tryon/checks/VIDEO-DIR-check.json."""
import json
import os
import sys

here = os.path.dirname(os.path.abspath(__file__))
video = sys.argv[1]
d = sys.argv[2] if len(sys.argv) > 2 else "preview"
path = os.path.join(here, "..", "..", "results", "proto", "gesture-tryon", "checks", f"{video}-{d}-check.json")
with open(path, encoding="utf-8") as f:
    rows = json.load(f)
for r in rows:
    print(r["frame"], r["phase"], "truth_ratio", r["truth_ratio"], "hand", r["hand"], "ratio", r.get("ratio"), "err_px", r.get("pinch_err_px"),
          "face", r["face"])
