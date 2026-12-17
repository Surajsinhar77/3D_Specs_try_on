"""Experiment E3 (2026-12-15): is the three-quarter (q3) medial width trustworthy? Compare, per Zenni spec measured in
the temple step, the END-REGION thickness from two independent photos:
 A) true side view (run 2 profile, perpendicular thickness, mm): the last 10 % of the drop - near the very end only
    the near temple shows (its tip reaches beyond the far temple's tip, SEEN on the run-1 overlays);
 B) q3 view: width at the last 10 % of the temple path divided by the q3 straight-part width (20-50 % of the path),
    times the temple height (mm, temple step) -> mm.
Also A's own ratio (end / temple height) vs B's ratio. Agreement within 15 % would support B (n is small: info only)."""
import json, pathlib, statistics as st

ROOT = pathlib.Path(__file__).resolve().parents[2]
A = {r["spec"]: r for r in json.loads((ROOT / "results/16-temple-tip/tip-29-INVALID-run2.json").read_text(encoding="utf-8"))["records"]}
B = {r["spec"]: r for r in json.loads((ROOT / "results/16-temple-tip/e2/e2.json").read_text(encoding="utf-8"))}
T = {r["spec"]: r for r in json.loads((ROOT / "results/15-temple/temple-29.json").read_text(encoding="utf-8"))["records"]}
for spec, a in A.items():
    prof = a["right"]["thickness_profile"]["value"]
    if not isinstance(prof, list) or spec not in B or "width_px" not in B[spec]:
        continue
    h = T[spec]["right"]["temple_height"]["value"]
    ends = [p["thickness_mm"] for p in prof if p["s_over_l2"] >= 0.90 and p["thickness_mm"]]
    if not ends:
        continue
    a_end = st.median(ends)
    w = B[spec]["width_px"]; n = len(w)
    straight = st.median(w[int(0.2 * n):int(0.5 * n)]); end = st.median(w[int(0.9 * n):])
    b_end = end / straight * h
    print(f"{spec[-14:]:14s} temple h {h:5.1f} | true-side end {a_end:5.2f} mm (ratio {a_end / h:.2f}) | "
          f"q3 end {b_end:5.2f} mm (ratio {end / straight:.2f}) | q3/true {b_end / a_end:.2f}")
