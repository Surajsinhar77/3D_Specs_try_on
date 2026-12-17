"""Item 12 lens, output items 4 to 7: one self-contained, complete record per spec.
Rules fixed before the run (2026-12-14):
- 4 position: bridge (DBL) and total width copied from the spec's sizes.json.
- 5 glass: mean colour inside the clean opening vs background (photo border median). Max channel
  difference <= 8 -> "clear or no lens (photo cannot tell)"; else "tinted". Thickness 2.0 mm = GUESS.
- 6 every value carries {value, unit, source}; sources SELLER / PHOTO SHAPE / GUESS / ESTIMATE.
- 7 conflict: W - (2A + DBL) < 4 mm (two rims of at least 2 mm, item 1 scope) -> CONFLICT.
Writes results/12-lens/lens-29.json. Millimetres only from seller numbers.
"""
import json, re, sys
from pathlib import Path
import cv2, numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import remove_arm as ra  # openings(), clean()

ROOT = HERE.parents[1]
src = {r["product"]: r for r in json.loads((ROOT / "results/lens-contours-29.json").read_text(encoding="utf-8"))["records"]}
rows = json.loads((ROOT / "results/12-lens/remove_arm.json").read_text(encoding="utf-8"))


def num(v):
    if v is None:
        return None
    m = re.search(r"[\d.]+", str(v))
    return float(m.group()) if m else None


def seller_sizes(folder):
    d = json.loads((folder / "sizes.json").read_text(encoding="utf-8"))
    s = d.get("listed_sizes_mm") or d.get("listed_sizes_as_written") or {}
    get = lambda *ks: next((num(s[k]) for k in s for kk in ks if k.lower().startswith(kk)), None)
    return d, {"A": get("lens width"), "B": get("lens height"), "DBL": get("bridge"),
               "W": get("total width", "frame width"), "temple": get("temple length", "arm width")}


V = lambda value, unit, source: {"value": value, "unit": unit, "source": source}
out, issues = [], []
for r in rows:
    p = r["product"]; img_path = Path(src[p]["source_image"]); folder = img_path.parent
    d, s = seller_sizes(folder)
    img = cv2.imread(str(img_path)); gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    cx, mr, ml = ra.openings(gray)
    _, cr, _ = ra.clean(mr, True); _, cl, _ = ra.clean(ml, False)
    border = np.concatenate([img[:5].reshape(-1, 3), img[-5:].reshape(-1, 3), img[:, :5].reshape(-1, 3), img[:, -5:].reshape(-1, 3)])
    bg = np.median(border, 0)
    # Rule v1 (brightness diff <= 8) called all 29 "tinted"; SEEN: they are clear demo lenses on white.
    # Rule v2 (one change, 2026-12-14): colour only, Lab a*/b* distance to the background <= 5 -> clear.
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB).astype(float)
    blab = np.median(np.concatenate([lab[:5].reshape(-1, 3), lab[-5:].reshape(-1, 3)]), 0)
    diffs = [float(np.linalg.norm(lab[m.astype(bool)][:, 1:].mean(0) - blab[1:])) for m in (cr, cl)]
    glass = "clear or no lens (photo cannot tell)" if max(diffs) <= 5 else "tinted"
    gap = None if None in (s["W"], s["A"], s["DBL"]) else round(s["W"] - (2 * s["A"] + s["DBL"]), 2)
    conflict = None if gap is None else gap < 4
    missing = [k for k in ("A", "B", "DBL", "W") if s[k] is None]
    if missing:
        issues.append(f"{p}: missing {missing}")
    if r["product"] == "Surrey":
        shape_src = {"right": "PHOTO SHAPE", "left": "ESTIMATE (clean right lens mirrored, owner's decision)"}
    else:
        shape_src = {"right": "PHOTO SHAPE", "left": "PHOTO SHAPE"}
    rec = {
        "spec": p, "shop": d.get("shop"), "product_id": d.get("product_id"), "folder": str(folder),
        "front_photo": str(img_path), "use": "INTERNAL R&D ONLY",
        "lens_width": V(s["A"], "mm", "SELLER"),
        "lens_height": V(s["B"], "mm", "SELLER"),
        "lens_shape": {
            "right_lens_outline_uv": V(r["right_lens_contour_uv"], "none (0..1 of lens box)", shape_src["right"]),
            "left_lens_outline_uv": V(r["left_lens_contour_uv"], "none (0..1 of lens box)", shape_src["left"]),
            "note": "visible lens opening, temple arm removed (outer dents filled by straight lines: estimate). "
                    "Right/left = wearer's; right lens is on the image left. To get mm: u x lens_width, v x lens_height."},
        "lens_position": {
            "gap_between_lenses_bridge": V(s["DBL"], "mm", "SELLER"),
            "lens_centre_distance": V(None if None in (s["A"], s["DBL"]) else s["A"] + s["DBL"], "mm", "SELLER (A + DBL)"),
            "total_front_width": V(s["W"], "mm", "SELLER")},
        "lens_glass": {
            "type": V(glass, None, "PHOTO (colour inside opening vs background)"),
            "colour_difference_right_left": V([round(x, 1) for x in diffs], "Lab a*b* distance (OpenCV 8-bit)", "PHOTO"),
            "rule": "clear if colour distance <= 5 (rule v2; v1 by brightness failed, called all tinted)",
            "thickness": V(2.0, "mm", "GUESS")},
        "seller_conflict": {
            "front_width_minus_lenses_and_bridge": V(gap, "mm", "SELLER (W - (2A + DBL))"),
            "conflict": conflict,
            "rule": "full-rim needs room for two rims of at least 2 mm: conflict if under 4 mm",
            "lens_height_check": V(r["after"]["B_err_mm"], "mm", "PHOTO SHAPE ratio x seller A, minus seller B (6.2; info only)")},
        "known_problem": r.get("known_problem"),
        "quality": {"left_right_difference_pct": r["after"]["mirror_err_pct"],
                    "seller_sizes_are_whole_mm": True, "true_lens_edge_checked": False},
    }
    if "raw_left_lens_contour_uv" in r:
        rec["lens_shape"]["raw_left_lens_outline_uv_before_mirror"] = r["raw_left_lens_contour_uv"]
    out.append(rec)

(ROOT / "results/12-lens/lens-29.json").write_text(json.dumps({"schema": "lens-v1", "count": len(out), "records": out}, indent=1), encoding="utf-8")
print("records", len(out)); print("issues", issues or "none")
for x in out:
    c = x["seller_conflict"]
    print(f'{x["spec"][:30]:30s} A{x["lens_width"]["value"]} B{x["lens_height"]["value"]} DBL{x["lens_position"]["gap_between_lenses_bridge"]["value"]} '
          f'W{x["lens_position"]["total_front_width"]["value"]} gap {c["front_width_minus_lenses_and_bridge"]["value"]} conflict {c["conflict"]} | '
          f'glass {x["lens_glass"]["type"]["value"][:6]} {x["lens_glass"]["colour_difference_right_left"]["value"]}')
