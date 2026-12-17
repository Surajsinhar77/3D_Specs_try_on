"""Experiment P1 (2026-12-15): physics (mass) model of the frame, no new pixel-to-mm.
 mass = rho x (A_front x t_front + 2 x A_temple_side x d_temple) + m_metal
Inputs (all from data or sources, none hand-typed per spec):
- A_front (mm^2): area of the front outer outline (front-29.json, mm via the lens anchor) minus the 2 visible lens
  openings (lens-29 outlines scaled to A - 2 inset_h by B - 2 inset_v from front-29 checks 12/12b).
- A_temple_side (mm^2): temple length L x temple height h (temple-29.json; h may include the far temple, 15-temple.md 14).
- rho: acetate 1.28-1.34 g/cm3 (Guidechem; Eastman); 'Plastic' 1.01-1.20 (Guidechem range for TR-90/PA/PC).
- t_front 5-8 mm and d_temple 3-4.5 mm: Mazzucchelli MIDO 2024 product sheets (fronts 6-8, some 5-6; temples ~4, some 3).
- m_metal: hinges + rivets + temple wire cores: 1.5-3.0 g (JUDGEMENT; no source found; written as a range).
- seller weight (frame only, without lenses: EyeBuyDirect statement).
Output: predicted mass range vs seller weight per EyeBuyDirect spec (Zenni fronts are photo-cut: area not measurable).
Read-only."""
import json, re, pathlib
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
F = {r["spec"]: r for r in json.loads((ROOT / "results/13-front/front-29.json").read_text(encoding="utf-8"))["records"]}
Lz = {r["spec"]: r for r in json.loads((ROOT / "results/12-lens/lens-29.json").read_text(encoding="utf-8"))["records"]}
T = {r["spec"]: r for r in json.loads((ROOT / "results/15-temple/temple-29.json").read_text(encoding="utf-8"))["records"]}
RHO = {"acetate": (1.28, 1.34), "plastic": (1.01, 1.20)}


def area(P):
    P = np.asarray(P, float); x, y = P[:, 0], P[:, 1]
    return 0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))


rows = []
for spec, f in F.items():
    if not isinstance(f["outer_outline_mm"]["value"], list) or f["front_width"]["value"] == "not measurable (photo cut)" \
            or f["front_height"]["value"] == "not measurable (photo cut)":
        continue
    lr = Lz[spec]; s = json.loads((pathlib.Path(lr["folder"]) / "sizes.json").read_text(encoding="utf-8"))
    mat = (s.get("page_text_lines") or {}).get("Material") or (s.get("frame_design_as_written") or {}).get("Material") or ""
    wtxt = (s.get("listed_sizes_mm") or {}).get("Weight (g)") or (s.get("frame_design_as_written") or {}).get("Weight") or ""
    m = re.search(r"\d+(\.\d+)?", str(wtxt))
    if not m:
        continue
    W = float(m.group(0))
    A, B = lr["lens_width"]["value"], lr["lens_height"]["value"]
    ih = f["checks"]["12_groove_inset_horizontal"]["value_mm_per_side"]; iv = f["checks"]["12b_groove_inset_vertical"]["value_mm_per_side"]
    lens_area = sum(area([(u * (A - 2 * ih), v * (B - 2 * iv)) for u, v in lr["lens_shape"][k]["value"]])
                    for k in ("right_lens_outline_uv", "left_lens_outline_uv"))
    A_front = area(f["outer_outline_mm"]["value"]) - lens_area
    t = T[spec]; L = t["temple_length_L"]["value"]; h = t["right"]["temple_height"]["value"]
    A_temple = L * h
    kind = "acetate" if "acetate" in mat.lower() else "plastic"
    lo = RHO[kind][0] * (A_front * 5.0 + 2 * A_temple * 3.0) / 1000 + 1.5
    hi = RHO[kind][1] * (A_front * 8.0 + 2 * A_temple * 4.5) / 1000 + 3.0
    mid = sum(RHO[kind]) / 2 * (A_front * 6.5 + 2 * A_temple * 4.0) / 1000 + 2.25
    rows.append((spec, mat, W, A_front, A_temple, lo, mid, hi))
    print(f"{spec[-12:]:12s} {mat[:14]:14s} seller {W:4.0f} g | front solid area {A_front:6.0f} mm2, temple side {A_temple:5.0f} mm2 "
          f"| predicted {lo:4.1f}..{hi:4.1f} g (mid {mid:4.1f}) | {'INSIDE' if lo <= W <= hi else 'OUTSIDE'}  mid/seller {mid / W:.2f}")
ins = sum(lo <= W <= hi for _, _, W, _, _, lo, _, hi in rows)
print(f"seller weight inside the predicted range: {ins} of {len(rows)}; median mid/seller "
      f"{np.median([mid / W for _, _, W, _, _, _, mid, _ in rows]):.2f}")
