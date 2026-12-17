"""Summary of bend_ratio.json (check 2). TRACK_FAILED = specs where the overlay shows the trace jumping between
temples or a wrong bend point (seen by eye 2026-12-15): Mandi, Pacific, Morla."""
import json, pathlib, statistics as st

ROOT = pathlib.Path(__file__).resolve().parents[2]
R = json.loads((ROOT / "results/15-temple/checks/bend/bend_ratio.json").read_text(encoding="utf-8"))
TRACK_FAILED = {"Mandi", "Pacific", "Morla"}
z = [r["temples"]["single"]["ratio"] for r in R if r["spec"].startswith("Black") and not r["tip_cut"] and "single" in r["temples"]]
print("Zenni uncut (true side):", len(z), "ratios", sorted(z), "median", round(st.median(z), 3))
diffs, means, far_higher = [], [], 0
for r in R:
    t = r["temples"]
    if r["spec"].startswith("Black") or r["spec"] in TRACK_FAILED or "near" not in t or "far" not in t:
        continue
    d = t["far"]["ratio"] - t["near"]["ratio"]; diffs.append(abs(d)); means.append((t["far"]["ratio"] + t["near"]["ratio"]) / 2)
    far_higher += d > 0
print("EyeBuyDirect clean tracks:", len(diffs), "|far-near| median", round(st.median(diffs), 3), "max", round(max(diffs), 3),
      "far higher on", far_higher)
print("EyeBuyDirect mean of near and far: min", round(min(means), 3), "median", round(st.median(means), 3), "max", round(max(means), 3))
