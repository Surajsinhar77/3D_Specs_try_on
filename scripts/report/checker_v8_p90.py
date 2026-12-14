"""Checker v8, third read-out: per run, the whole-picture time (total_ms: from the start of the
page's work on a camera picture to the drawn glasses) in the 8 s after the first glasses, median,
90th percentile and largest, the same window as scripts/proto/analyze_preload.py.
Run: C:\\Python313\\python.exe scripts/report/checker_v8_p90.py
"""
import json
import os
import glob

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def pct(v, q):
    v = sorted(v)
    if not v:
        return None
    k = (len(v) - 1) * q / 100.0
    lo = int(k)
    hi = min(lo + 1, len(v) - 1)
    return round(v[lo] + (v[hi] - v[lo]) * (k - lo), 1)


rows = []
for d in sorted(glob.glob(os.path.join(ROOT, "results/proto/warmup/WJ-*")) + glob.glob(os.path.join(ROOT, "results/proto/warmup/WK-*"))):
    with open(os.path.join(d, "shop-log.json"), encoding="utf-8") as f:
        log = json.load(f)
    p = log["proto"]
    fg = p.get("firstGlassesAt")
    fr = [x for x in log["frames"] if x.get("done_at") is not None and fg <= x["done_at"] <= fg + 8000]
    tot = [x["total_ms"] for x in fr]
    has_cap = any("cap" in x for x in log["frames"][:5])
    name = os.path.basename(d)
    print(f"{name}: n={len(tot)} median={pct(tot, 50)} p90={pct(tot, 90)} max={max(tot) if tot else None} cap_field={has_cap}")
