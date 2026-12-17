"""Rule 6 (16-temple-tip.md 14): which side-to-side temple thickness d is consistent with the seller weights?
For each acetate EyeBuyDirect spec (15), d in 2.5..5.0 mm, metal 1.5 / 2.25 / 3.0 g:
 implied front effective thickness t_front = (W - metal - 2 rho A_temple d) / (rho A_front)
plausible if 3 <= t_front <= 8 mm (8 = thickest front sheet, Mazzucchelli; 3 = thin limit, JUDGEMENT; bevels make the
effective value smaller than the sheet). A_temple uses the corrected single-arm height (GUESS median for these specs,
corrected_height.json) x L. Writes d_sensitivity.json."""
import json, re, pathlib
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
F = {r["spec"]: r for r in json.loads((ROOT / "results/13-front/front-29.json").read_text(encoding="utf-8"))["records"]}
Lz = {r["spec"]: r for r in json.loads((ROOT / "results/12-lens/lens-29.json").read_text(encoding="utf-8"))["records"]}
T = {r["spec"]: r for r in json.loads((ROOT / "results/15-temple/temple-29.json").read_text(encoding="utf-8"))["records"]}
CH = json.loads((ROOT / "results/16-temple-tip/corrected_height.json").read_text(encoding="utf-8"))
RHO = 1.31


def area(P):
    P = np.asarray(P, float); x, y = P[:, 0], P[:, 1]
    return 0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))


rows = []
for spec, f in F.items():
    if not isinstance(f["outer_outline_mm"]["value"], list) or "not measurable" in str(f["front_width"]["value"]) \
            or "not measurable" in str(f["front_height"]["value"]):
        continue
    lr = Lz[spec]; s = json.loads((pathlib.Path(lr["folder"]) / "sizes.json").read_text(encoding="utf-8"))
    if ((s.get("page_text_lines") or {}).get("Material") or "").strip().lower() != "acetate":
        continue
    W = float(re.search(r"\d+(\.\d+)?", str(s["listed_sizes_mm"]["Weight (g)"])).group(0))
    A, B = lr["lens_width"]["value"], lr["lens_height"]["value"]
    ih = f["checks"]["12_groove_inset_horizontal"]["value_mm_per_side"]; iv = f["checks"]["12b_groove_inset_vertical"]["value_mm_per_side"]
    la = sum(area([(u * (A - 2 * ih), v * (B - 2 * iv)) for u, v in lr["lens_shape"][k]["value"]]) for k in ("right_lens_outline_uv", "left_lens_outline_uv"))
    Af = area(f["outer_outline_mm"]["value"]) - la
    h = (CH["measured"].get(spec) or {}).get("value") or CH["guess_median_mm"]
    At = T[spec]["temple_length_L"]["value"] * h
    rows.append((spec, W, Af, At))
res = {}
print("d (mm) | specs with a plausible front thickness (3-8 mm), for metal 1.5 / 2.25 / 3.0 g | median implied front t (metal 2.25)")
for d in (2.5, 3.0, 3.5, 4.0, 4.5, 5.0):
    counts, med = [], None
    for metal in (1.5, 2.25, 3.0):
        tf = [(W - metal - 2 * RHO * At * d / 1000) / (RHO * Af / 1000) for _, W, Af, At in rows]
        counts.append(int(sum(3 <= t <= 8 for t in tf)))
        if metal == 2.25:
            med = float(np.median(tf))
    res[str(d)] = {"plausible_counts_metal_1.5_2.25_3.0": counts, "n": len(rows), "median_front_t_mm_metal_2.25": round(med, 2)}
    print(f"  {d:3.1f}  | {counts[0]:2d} / {counts[1]:2d} / {counts[2]:2d} of {len(rows)} | {med:.2f}")
(ROOT / "results/16-temple-tip/d_sensitivity.json").write_text(json.dumps({"rule": "16-temple-tip.md 14 rule 6", "results": res}, indent=1), encoding="utf-8")
