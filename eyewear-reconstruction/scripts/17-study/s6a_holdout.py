"""Study 17, S6-A hold-out: constants FIXED on the 29 (median groove insets 0.84 mm horizontal, 0.41 mm vertical per
side, research/17-study.md 5c) applied unchanged to a new set; also the width gap pattern; gate failures by colour.
Usage: python s6a_holdout.py RESULT.json [LOOK.json]     (reads only; prints)
"""
import json
import statistics as st
import sys

IH, IV = 0.84, 0.41
rows = json.load(open(sys.argv[1], encoding="utf-8"))
flags = json.load(open(sys.argv[2], encoding="utf-8")).get("kept_flags", {}) if len(sys.argv) > 2 else {}
for shop in ("ebd", "zenni"):
    m = [r for r in rows if r["shop"] == shop and r.get("status") == "measured" and r.get("B")]
    if not m:
        continue
    raw = [r["B_err"] for r in m]
    cor = [((r["aspect_left"] + r["aspect_right"]) / 2) * (r["A"] - 2 * IH) + 2 * IV - r["B"] for r in m]
    ab = lambda v: (st.median([abs(x) for x in v]), sorted(abs(x) for x in v)[int(0.9 * (len(v) - 1))])
    print(f"{shop} n {len(m)} | raw signed {st.median(raw):+.2f} |err| median {ab(raw)[0]:.2f} p90 {ab(raw)[1]:.2f} | "
          f"29-inset corrected signed {st.median(cor):+.2f} |err| median {ab(cor)[0]:.2f} p90 {ab(cor)[1]:.2f}")
    w = [r["W_err"] for r in m if r.get("W_err") is not None and not r.get("touches_border")]
    if w:
        print(f"   width gap (outer - seller W), photos not touching border: n {len(w)} median {st.median(w):+.2f} "
              f"min {min(w):+.2f} max {max(w):+.2f}")
    big = [(r["product_id"], r["colour"], round(c, 2)) for r, c in zip(m, cor) if abs(c) > 2]
    print("   |corrected err| > 2 mm:", big)
notm = [(r["product_id"], r.get("colour"), r.get("status"), flags.get(r["product_id"], "")) for r in rows
        if r.get("status") != "measured"]
print("not measured:", notm)
