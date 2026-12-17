"""Summary of bend_iso.json: ISO ratio on clean true side views (tip whole, fit sane), the old-vs-ISO change, and a
scale sanity test: mm/px = seller length / (l1 + l2) px, then temple band height in mm (should be a few mm)."""
import json, pathlib, statistics as st

ROOT = pathlib.Path(__file__).resolve().parents[2]
R = json.loads((ROOT / "results/15-temple/checks/bend_iso/bend_iso.json").read_text(encoding="utf-8"))
L = {}
for sz in (ROOT / "data").glob("shop-frames*/*/*/sizes.json"):
    j = json.loads(sz.read_text(encoding="utf-8"))
    s = j.get("listed_sizes_mm") or {}
    t = s.get("Arm Width (temple length; EyeBuyDirect's own label)") or float(j["listed_sizes_as_written"]["Temple Length"].split()[0])
    L[j["product_id"]] = float(t)
clean = [r for r in R if r["view"] == "true side" and not r["tip_cut"]
         and r["temples"]["single"].get("fit_sane")]
for r in clean:
    v = r["temples"]["single"]; mmpx = L[r["product_id"]] / (v["l1_px"] + v["l2_px"])
    print(r["product_id"], "r_iso", v["r_iso"], "r_old", v["r_old"], "L", L[r["product_id"]], "l1 mm", round(v["l1_px"] * mmpx, 1),
          "l2 mm", round(v["l2_px"] * mmpx, 1), "band mm", round(v["band_px"] * mmpx, 1), "tip angle", v["tip_axis_angle_deg"])
ri = [r["temples"]["single"]["r_iso"] for r in clean]
print("n", len(ri), "r_iso median", round(st.median(ri), 3), "range", min(ri), max(ri))
ang = [r["temples"]["single"]["tip_axis_angle_deg"] for r in clean]
print("tip axis angle median", st.median(ang), "range", min(ang), max(ang))
bad = [(r["product_id"], k) for r in R for k, v in r["temples"].items() if v.get("fit_sane") is False]
print("fits flagged broken:", bad)
