"""Item 11: record the fresh test set (folder names + SHA-256 of every photo and sizes.json) with the
clock time, BEFORE the frozen run. Reads only.
Usage: python record_fresh.py OUT.json
"""
import datetime
import hashlib
import json
import os
import sys

ROOT = r"E:\hare krishna\stratup\try-ON\eyewear-reconstruction\data\shop-frames-fresh\eyebuydirect"
out = {"recorded_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "shop": "EyeBuyDirect",
       "rule": "research/11-temple-warning.md P.1", "frames": {}}
for d in sorted(os.listdir(ROOT)):
    files = {}
    for f in sorted(os.listdir(os.path.join(ROOT, d))):
        files[f] = hashlib.sha256(open(os.path.join(ROOT, d, f), "rb").read()).hexdigest()
    out["frames"][d] = files
with open(sys.argv[1], "w", encoding="utf-8") as fh:
    json.dump(out, fh, indent=1)
print(out["recorded_at"], len(out["frames"]), sum(len(v) for v in out["frames"].values()))
