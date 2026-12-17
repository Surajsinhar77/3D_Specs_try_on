"""Item 12 lens: does adding the groove fix the lens height pattern of 6.2?
Fixed before the run: g = 0.5 mm per side. Visible width = A - 2g; predicted B = (A - 2g) * ratio + 2g,
ratio = outline height / width from remove_arm.py (no units). The best-fit g is printed as a pattern only.
"""
import json
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
rows = [r for r in json.loads((ROOT / "results/12-lens/remove_arm.json").read_text(encoding="utf-8"))
        if r["status"] == "ok"]
A = np.array([r["seller_A"] for r in rows]); B = np.array([r["seller_B"] for r in rows])
ratio = np.array([r["after"]["B_pred_mm"] for r in rows]) / A


def stats(g):
    e = (A - 2 * g) * ratio + 2 * g - B
    a = np.abs(e)
    return e, dict(g=g, median_abs=round(float(np.median(a)), 2), worst=round(float(a.max()), 2),
                   within1=int((a <= 1).sum()), within05=int((a <= 0.5).sum()), too_big=int((e > 0).sum()),
                   mean=round(float(e.mean()), 2))

out = {"n": len(rows), "no_groove": stats(0.0)[1], "groove_0.5": stats(0.5)[1]}
e05, _ = stats(0.5)
out["per_spec_g0.5"] = {r["product"]: round(float(x), 2) for r, x in zip(rows, e05)}
sweep = [stats(g)[1] for g in np.round(np.arange(0, 3.01, 0.25), 2)]
out["pattern_only_sweep"] = sweep
(ROOT / "results/12-lens/groove_test.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
print("no groove ", out["no_groove"]); print("groove 0.5", out["groove_0.5"])
for s in sweep: print("  sweep", s)
for k, v in out["per_spec_g0.5"].items(): print(f"  {k[:30]:30s} {v:6.2f}")
