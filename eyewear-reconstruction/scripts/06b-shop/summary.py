"""Summarise item 6b: frames, views, sizes, pixels, bytes; and bytes downloaded per the fetch log.

Usage: C:\\Python313\\python.exe -I summary.py
Reads data/shop-frames/*/*/sizes.json and try-ON/logs/fetch-log.csv (dl_images.py lines of
2026-12-13 from 22:00 on). Writes nothing.
"""
import collections
import csv
import glob
import json
import os

ROOT = r"E:\hare krishna\stratup\try-ON\eyewear-reconstruction\data\shop-frames"
frames = sorted(glob.glob(os.path.join(ROOT, "*", "*", "sizes.json")))
views = collections.Counter()
pix = collections.Counter()
total = 0
nphotos = 0
core = 0
for p in frames:
    r = json.load(open(p, encoding="utf-8"))
    vs = set()
    for ph in r["photos"]:
        v = ph["view"].split(" (")[0]
        vs.add(ph["view"] if v == "other" else v)
        pix[f'{ph["format"]} {ph["pixels"]}'] += 1
        total += ph["bytes"]
        nphotos += 1
    for v in vs:
        views[v] += 1
    has = {v.split(" (")[0] for v in vs}
    if {"front", "side", "three-quarter"} <= has:
        core += 1
    print(os.path.basename(os.path.dirname(p)), r["shop"], r.get("size_string", "").replace("\u25a1", "[]"),
          sorted(has))
print("frames", len(frames), "photos", nphotos, "bytes kept", total)
print("frames with front+side+three-quarter:", core)
for v, n in sorted(views.items()):
    print("view", n, v)
for k, n in sorted(pix.items()):
    print("pixels", n, k)
dl = 0
n = 0
with open(r"E:\hare krishna\stratup\try-ON\logs\fetch-log.csv", encoding="utf-8", errors="replace") as f:
    for row in csv.reader(f):
        if len(row) >= 5 and row[2] == "dl_images.py" and row[3] == "HTTP 200" and row[0] >= "2026-12-13 22:00":
            dl += int(row[4])
            n += 1
print("downloaded (fetch log, dl_images.py, since 22:00):", n, "files", dl, "bytes")
