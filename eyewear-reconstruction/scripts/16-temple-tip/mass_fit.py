"""Experiment P2 (2026-12-15): let the seller weights decide. Acetate EyeBuyDirect specs (material 'Acetate' only):
 W = a x (rho x A_front) / 1000 + c       (rho = 1.31 g/cm3, middle of 1.28-1.34)
a = effective front thickness (mm); c = temples + metal (g), nearly constant because temple side areas are nearly
equal across specs. Least squares; leave-one-out prediction error as the check. Then c -> temple effective thickness
for an assumed metal mass range (1.5 to 3.0 g, JUDGEMENT): d_eff = (c - metal) / (2 x rho x A_temple_side) x 1000."""
import json, re, pathlib
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
exec_globals = {}
src = (ROOT / "scripts/16-temple-tip/mass_model.py").read_text(encoding="utf-8")
F = {r["spec"]: r for r in json.loads((ROOT / "results/13-front/front-29.json").read_text(encoding="utf-8"))["records"]}
Lz = {r["spec"]: r for r in json.loads((ROOT / "results/12-lens/lens-29.json").read_text(encoding="utf-8"))["records"]}
T = {r["spec"]: r for r in json.loads((ROOT / "results/15-temple/temple-29.json").read_text(encoding="utf-8"))["records"]}


def area(P):
    P = np.asarray(P, float); x, y = P[:, 0], P[:, 1]
    return 0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))


rows = []
for spec, f in F.items():
    if not isinstance(f["outer_outline_mm"]["value"], list) or "not measurable" in str(f["front_width"]["value"]) \
            or "not measurable" in str(f["front_height"]["value"]):
        continue
    lr = Lz[spec]; s = json.loads((pathlib.Path(lr["folder"]) / "sizes.json").read_text(encoding="utf-8"))
    mat = (s.get("page_text_lines") or {}).get("Material") or ""
    if mat.strip().lower() != "acetate":
        continue
    W = float(re.search(r"\d+(\.\d+)?", str(s["listed_sizes_mm"]["Weight (g)"])).group(0))
    A, B = lr["lens_width"]["value"], lr["lens_height"]["value"]
    ih = f["checks"]["12_groove_inset_horizontal"]["value_mm_per_side"]; iv = f["checks"]["12b_groove_inset_vertical"]["value_mm_per_side"]
    la = sum(area([(u * (A - 2 * ih), v * (B - 2 * iv)) for u, v in lr["lens_shape"][k]["value"]]) for k in ("right_lens_outline_uv", "left_lens_outline_uv"))
    Af = area(f["outer_outline_mm"]["value"]) - la
    t = T[spec]; At = t["temple_length_L"]["value"] * t["right"]["temple_height"]["value"]
    rows.append((spec, W, Af, At))
rho = 1.31
X = np.array([[rho * r[2] / 1000, 1.0] for r in rows]); y = np.array([r[1] for r in rows])
(a, c), *_ = np.linalg.lstsq(X, y, rcond=None)
pred = X @ np.array([a, c]); res = y - pred
loo = []
for i in range(len(rows)):
    m = np.ones(len(rows), bool); m[i] = False
    (ai, ci), *_ = np.linalg.lstsq(X[m], y[m], rcond=None); loo.append(y[i] - (X[i] @ np.array([ai, ci])))
print(f"n = {len(rows)} acetate specs | a (effective front thickness) = {a:.2f} mm | c (temples + metal) = {c:.2f} g")
print(f"fit residual: median |res| {np.median(np.abs(res)):.2f} g, max {np.max(np.abs(res)):.2f} g; "
      f"leave-one-out: median |err| {np.median(np.abs(loo)):.2f} g, max {np.max(np.abs(loo)):.2f} g")
print("corr(seller weight, front solid area) =", round(float(np.corrcoef(y, [r[2] for r in rows])[0, 1]), 3))
At_med = float(np.median([r[3] for r in rows]))
for metal in (1.5, 2.25, 3.0):
    d = (c - metal) / (2 * rho * At_med) * 1000
    print(f"  metal {metal:4.2f} g -> temple effective side-to-side thickness d_eff = {d:.2f} mm (temple side area {At_med:.0f} mm2)")
for r, p, e in zip(rows, pred, res):
    print(f"  {r[0][:10]:10s} seller {r[1]:4.0f} predicted {p:5.1f} residual {e:+5.1f}")
