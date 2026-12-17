"""Kept evidence script (2026-12-16, owner's "yes do the 3 corrections", correction 2): full-resolution bridge crops of
the 21 EyeBuyDirect inside views (from behind), so the "no pad arms" look is judged at full zoom (mistake 41), not on
sheet thumbnails. No resizing: pixels are the photo's own. INTERNAL R&D ONLY (shop photos).
Crop box (fraction of the photo, same for all 21; set by looking at sheet-ebd-inside.jpg where the bridge sits in the
upper middle): x 0.38-0.62, y 0.10-0.60.
Output: results/18-nose-pads/evidence/zoom/<product_id>-inside-bridge.png and a list zoom/index.json.
"""
import json, pathlib
import cv2

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "results/18-nose-pads/evidence/zoom"
X0, X1, Y0, Y1 = 0.38, 0.62, 0.10, 0.60
OUT.mkdir(parents=True, exist_ok=True)
index = []
for sz in sorted((ROOT / "data").glob("shop-frames*/eyebuydirect/*/sizes.json")):
    s = json.loads(sz.read_text(encoding="utf-8"))
    ph = next((p for p in s.get("photos") or [] if p.get("view", "").startswith("inside")), None)
    if ph is None:
        index.append({"product": s["product_name"], "error": "no inside view"}); continue
    img = cv2.imread(str(sz.parent / ph["file"])); H, W = img.shape[:2]
    crop = img[int(Y0 * H):int(Y1 * H), int(X0 * W):int(X1 * W)]
    name = f"{s['product_id']}-inside-bridge.png"
    cv2.imwrite(str(OUT / name), crop)
    index.append({"product": s["product_name"], "product_id": str(s["product_id"]), "photo": ph["file"],
                  "photo_px": [W, H], "crop_px": [crop.shape[1], crop.shape[0]], "file": name})
(OUT / "index.json").write_text(json.dumps(index, indent=1), encoding="utf-8")
for i in index:
    print(i)
