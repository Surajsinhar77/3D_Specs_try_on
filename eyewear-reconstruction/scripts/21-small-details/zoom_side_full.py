"""Part 9 RE-INSPECTION (2026-12-17, owner's "yes fix" after his Bristol 3D comparison; docs/06-SCALE-LESSONS.md B 12).
The first side strips (zoom_side_print.py) covered only the top 22 % of each side photo (the far arm's print); the near
arm's outer side was never looked at. These pictures cover the WHOLE frame in the side photo: rows from 30 px above
the topmost to 30 px below the bottommost frame pixel (grey <= 180), full width, NOT resized. The rows are written in
index.json so every "none seen" states the area inspected.
Output: results/21-small-details/evidence/side-full/<product_id>.png, sheets side-full-sheet-<n>.png (one frame per
sheet: a 2400-px-wide photo is shown at full size only alone), index.json. INTERNAL R&D ONLY (shop photos)."""
import json, pathlib
import cv2, numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "results/21-small-details/evidence/side-full"; OUT.mkdir(parents=True, exist_ok=True)
sizes = {}
for sz in (ROOT / "data").glob("shop-frames*/*/*/sizes.json"):
    j = json.loads(sz.read_text(encoding="utf-8")); sizes[j["product_name"]] = (j, sz.parent)
index = []
for n, f in enumerate(json.loads((ROOT / "results/13-front/front-29.json").read_text(encoding="utf-8"))["records"], 1):
    s, d = sizes[f["spec"]]
    side = next(p for p in s["photos"] if p["view"] == "side")
    img = cv2.imread(str(d / side["file"])); h, w = img.shape[:2]
    ys = np.nonzero((cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) <= 180).any(axis=1))[0]
    y0, y1 = max(0, int(ys.min()) - 30), min(h, int(ys.max()) + 30)
    crop = img[y0:y1].copy(); cv2.imwrite(str(OUT / f"{s['product_id']}.png"), crop)
    lab = cv2.copyMakeBorder(crop, 36, 0, 0, 0, cv2.BORDER_CONSTANT, value=(255, 255, 255))
    cv2.putText(lab, f"{s['product_id']} side photo {side['file']} {w}x{h}, rows {y0}-{y1} (whole frame), not resized",
                (6, 26), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 0, 0), 2)
    cv2.imwrite(str(OUT / f"side-full-sheet-{n}.png"), lab)
    # the half holding the front (the column with the most frame pixels = the front rim seen edge-on), at FULL size
    cols = (cv2.cvtColor(crop, cv2.COLOR_BGR2GRAY) <= 180).sum(axis=0); fx = int(np.argmax(cols))
    half = min(w, 1300); x0 = 0 if fx < w / 2 else w - half
    fh = cv2.copyMakeBorder(crop[:, x0:x0 + half], 36, 0, 0, 0, cv2.BORDER_CONSTANT, value=(255, 255, 255))
    cv2.putText(fh, f"{s['product_id']} front half: cols {x0}-{x0 + half}, rows {y0}-{y1}, not resized",
                (6, 26), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 0, 0), 2)
    cv2.imwrite(str(OUT / f"front-half-{n}.png"), fh)
    index.append({"product_id": s["product_id"], "spec": f["spec"], "file": side["file"], "pixels": f"{w}x{h}",
                  "rows_inspected": [y0, y1], "frame_rows": [int(ys.min()), int(ys.max())], "sheet": n,
                  "front_half_cols": [x0, x0 + half]})
(OUT / "index.json").write_text(json.dumps(index, indent=1), encoding="utf-8")
print(len(index), "frames; rows per frame:", [(i["product_id"], i["rows_inspected"]) for i in index][:5], "...")
