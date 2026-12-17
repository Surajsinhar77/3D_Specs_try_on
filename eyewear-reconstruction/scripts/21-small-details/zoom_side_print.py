"""Part 9 data check, step 3 (2026-12-17): full-size strips of the SIDE photo's upper band, where the far temple's
INNER side shows (printed model name, size string, colour code, shop logo, hinge barrel / screw), for a by-eye check
of what is visible and readable. Not resized. Band: from 40 px above the topmost frame pixel (grey <= 180) down to
22 % of the image height below it, full width. Output: results/21-small-details/evidence/side-print/<product_id>.png
and sheets of 4 strips (sheet-<n>.png, same scale, shown with the product id and the seller size string).
INTERNAL R&D ONLY (shop photos)."""
import json, pathlib
import cv2, numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "results/21-small-details/evidence/side-print"; OUT.mkdir(parents=True, exist_ok=True)
sizes = {}
for sz in (ROOT / "data").glob("shop-frames*/*/*/sizes.json"):
    j = json.loads(sz.read_text(encoding="utf-8")); sizes[j["product_name"]] = (j, sz.parent)
strips, index = [], []
for f in json.loads((ROOT / "results/13-front/front-29.json").read_text(encoding="utf-8"))["records"]:
    s, d = sizes[f["spec"]]
    side = next(p for p in s["photos"] if p["view"] == "side")
    img = cv2.imread(str(d / side["file"])); h, w = img.shape[:2]
    ys = np.nonzero((cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) <= 180).any(axis=1))[0]
    y0 = max(0, int(ys.min()) - 40); y1 = min(h, int(ys.min()) + int(0.22 * h))
    strip = img[y0:y1].copy()
    cv2.imwrite(str(OUT / f"{s['product_id']}.png"), strip)
    lab = strip.copy() if w == 2400 else cv2.copyMakeBorder(strip, 0, 0, 0, 2400 - w, cv2.BORDER_CONSTANT, value=(255, 255, 255))
    lab = cv2.copyMakeBorder(lab, 36, 0, 0, 0, cv2.BORDER_CONSTANT, value=(255, 255, 255))
    cv2.putText(lab, f"{s['product_id']}  {s['shop']}  seller size {s.get('size_string')}  (side photo {w}x{h}, rows {y0}-{y1}, not resized)",
                (6, 26), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 0, 0), 2)
    strips.append(lab); index.append({"product_id": s["product_id"], "spec": f["spec"], "shop": s["shop"], "file": side["file"],
                                      "pixels": f"{w}x{h}", "rows": [y0, y1], "seller_size_string": s.get("size_string")})
for i in range(0, len(strips), 4):
    cv2.imwrite(str(OUT / f"sheet-{i // 4 + 1}.png"), np.vstack(strips[i:i + 4]))
(OUT / "index.json").write_text(json.dumps(index, indent=1), encoding="utf-8")
print(len(strips), "strips,", (len(strips) + 3) // 4, "sheets")
