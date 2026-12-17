"""Review test (2026-12-15): is each hinge pivot (x, y) outside the real 2D lens outline, not just the lens box?
Lens outline in the front frame: x = cx - A/2 + u*A, y = cy + B/2 - v*B (u right = wearer's left = +x; v down).
Two sizes: (a) seller A x B (the lens in the groove, the larger one); (b) the visible opening (A - 2*inset_h,
B - 2*inset_v from front-29 checks 12/12b). Signed distance in mm: > 0 = outside the lens. Read-only."""
import json, pathlib
import cv2, numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
L = {r["spec"]: r for r in json.loads((ROOT / "results/12-lens/lens-29.json").read_text(encoding="utf-8"))["records"]}
F = {r["spec"]: r for r in json.loads((ROOT / "results/13-front/front-29.json").read_text(encoding="utf-8"))["records"]}
Hg = json.loads((ROOT / "results/14-hinge/hinge-29.json").read_text(encoding="utf-8"))["records"]
K = 100.0  # mm -> integer grid for cv2 (0.01 mm)


def poly(spec, side, w, h):
    uv = L[spec]["lens_shape"][f"{side}_lens_outline_uv"]["value"]
    cx, cy = F[spec]["lens_centres_mm"][side]
    pts = [((cx - w / 2 + u * w) * K, (cy + h / 2 - v * h) * K) for u, v in uv]
    return np.array(pts, np.float32).reshape(-1, 1, 2)


rows = []
for x in Hg:
    s = x["spec"]; A = L[s]["lens_width"]["value"]; B = L[s]["lens_height"]["value"]
    ih = F[s]["checks"]["12_groove_inset_horizontal"]["value_mm_per_side"]; iv = F[s]["checks"]["12b_groove_inset_vertical"]["value_mm_per_side"]
    for side in ("right", "left"):
        p = (x[side]["pivot_x"]["value"] * K, x[side]["pivot_y"]["value"] * K)
        d_seller = cv2.pointPolygonTest(poly(s, side, A, B), p, True) / K * -1        # + = outside
        d_vis = cv2.pointPolygonTest(poly(s, side, A - 2 * ih, B - 2 * iv), p, True) / K * -1
        box_margin = abs(x[side]["pivot_x"]["value"]) - (abs(F[s]["lens_centres_mm"][side][0]) + A / 2)
        rows.append((s, side, round(box_margin, 2), round(d_seller, 2), round(d_vis, 2)))
out = sorted(rows, key=lambda r: r[3])
print("spec | side | margin to lens BOX edge (x only) | distance outside seller-size lens OUTLINE | outside visible opening")
for r in out[:10]:
    print(r)
print("inside seller-size outline:", sum(1 for r in rows if r[3] <= 0), "of", len(rows),
      "| inside visible opening:", sum(1 for r in rows if r[4] <= 0), "| min distance outside seller outline:", min(r[3] for r in rows))
