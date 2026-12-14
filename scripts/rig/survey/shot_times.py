"""Print when given burst pictures were asked for and when Chrome finished them.

Usage: C:\\Python313\\python.exe -I shot_times.py FOLDER:I,J [FOLDER:I,J ...]
FOLDER is under results/rig/survey/; I and J are picture numbers (b05 -> 5).
"""
import json
import os
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "results", "rig", "survey")

for arg in sys.argv[1:]:
    folder, picks = arg.split(":")
    path = os.path.join(ROOT, folder)
    shots = []
    for name in sorted(os.listdir(path)):
        if name.startswith("burst-") and name.endswith(".json"):
            with open(os.path.join(path, name), encoding="utf-8") as handle:
                record = json.load(handle)
            shots.extend(record["shots"])
            started = record["started"]
    by_index = {int(s["file"][1:3]): s for s in shots}
    parts = []
    for p in picks.split(","):
        s = by_index[int(p)]
        parts.append(f"b{int(p):02d} asked {s['ms_before'] / 1000:.2f} finished {s['ms_after'] / 1000:.2f} clock {s['clock']}")
    print(f"{folder} (burst started {started}): " + "; ".join(parts))
