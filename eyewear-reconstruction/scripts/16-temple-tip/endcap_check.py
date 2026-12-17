"""Check of assumption 6 (2026-12-16; new script, nothing existing changed): is the last-10 % window biased low by the
rounded end (skeleton stops early, distance transform shrinks)? From e2.json (unchanged), per spec: median width in
path windows 50-60 / 60-70 / 70-80 / 80-90 / 90-100 % and 'end-excluded' 80-95 %, as a share of the 50-60 % window."""
import json, pathlib
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
E = json.loads((ROOT / "results/16-temple-tip/e2/e2.json").read_text(encoding="utf-8"))
TP = json.loads((ROOT / "results/16-temple-tip/taper.json").read_text(encoding="utf-8"))["specs"]
wins = [(0.5, 0.6), (0.6, 0.7), (0.7, 0.8), (0.8, 0.9), (0.9, 1.0)]
print("spec           | width share of the 50-60 % window: 60-70  70-80  80-90  90-100 | 90-100 vs 80-90 | taper ratio used")
drops = []
for r in E:
    if "width_px" not in r or TP.get(r["spec"], {}).get("isolation") != "passed":
        continue
    w = np.array(r["width_px"]); n = len(w)
    m = [np.median(w[int(a * n):max(int(a * n) + 1, int(b * n))]) for a, b in wins]
    rel = [v / m[0] for v in m]; drops.append(m[4] / m[3])
    print(f"{r['spec'][-14:]:14s} | {rel[1]:5.2f}  {rel[2]:5.2f}  {rel[3]:5.2f}  {rel[4]:5.2f} | {m[4] / m[3]:5.2f} | {TP[r['spec']].get('taper_ratio')}")
print(f"median (90-100 %) / (80-90 %) = {np.median(drops):.2f}; below 0.8 on {sum(d < 0.8 for d in drops)} of {len(drops)}")
