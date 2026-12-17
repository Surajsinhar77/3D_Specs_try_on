"""Study 17, S5: quality-gate summary of one mirror set (reads only).

Usage: python s5_summary.py SET
Reads work/17-study/mirror/<SET>/results/... (bend_iso.json, taper.json) and the print logs of shadow_check /
endcap_check. Prints: view status counts, measured side count, taper isolation pass, ratio spread.
"""
import json
import pathlib
import statistics as st
import sys

ER = pathlib.Path(__file__).resolve().parents[2]
M = ER / "work/17-study/mirror" / sys.argv[1]
iso = json.loads((M / "results/15-temple/checks/bend_iso/bend_iso.json").read_text(encoding="utf-8"))
tap = json.loads((M / "results/16-temple-tip/taper.json").read_text(encoding="utf-8"))
views = {}
for b in iso:
    views[b["view"]] = views.get(b["view"], 0) + 1
print("frames", len(iso), "side-photo view status", views,
      "tip cut", sum(b["tip_cut"] for b in iso))
sv = M / "results/17-study/side_values.json"
if sv.exists():
    s = json.loads(sv.read_text(encoding="utf-8"))
    print("measured side (true side, tip whole, fit sane):", sum(v["status"] == "measured" for v in s.values()))
spec = tap["specs"]
iso_ok = [k for k, v in spec.items() if v.get("isolation") == "passed"]
why = {}
for v in spec.values():
    if v.get("isolation") != "passed":
        why[v.get("why", "?").strip("; ") or "?"] = why.get(v.get("why", "?").strip("; ") or "?", 0) + 1
r = [v["taper_ratio"] for v in spec.values() if "taper_ratio" in v]
print("three-quarter isolation passed", len(iso_ok), "of", len(spec), "| failed reasons", why)
print("bend not found", sum("not found" in str(v.get("bend", "")) for v in spec.values()))
if r:
    q = st.quantiles(r, n=10)
    print(f"taper ratio n {len(r)} median {st.median(r):.3f} p10 {q[0]:.3f} p90 {q[-1]:.3f} min {min(r):.3f} max {max(r):.3f}")
