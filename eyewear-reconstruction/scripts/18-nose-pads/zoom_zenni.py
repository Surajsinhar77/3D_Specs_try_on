"""Kept evidence script (2026-12-16; moved from work/ because the record cites its pictures): full-resolution crops (no resizing) for the 3 remaining by-eye checks:
the 8 Zenni front bridges, #4444921's close-up from behind, and #4444921's pad centroids from detector.json."""
import json, pathlib
import cv2

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "results/18-nose-pads/evidence/zoom"
OUT.mkdir(parents=True, exist_ok=True)
det = {r["product_id"]: r for r in json.loads((ROOT / "results/18-nose-pads/evidence/detector.json").read_text(encoding="utf-8"))["rows"]}
for sz in sorted((ROOT / "data/shop-frames/zenni").glob("*/sizes.json")):
    s = json.loads(sz.read_text(encoding="utf-8")); pid = str(s["product_id"])
    for p in s.get("photos") or s.get("images") or []:
        v = p.get("view", "")
        if v == "front":
            img = cv2.imread(str(sz.parent / p["file"])); H, W = img.shape[:2]
            x0, x1, y0, y1 = int(.36 * W), int(.64 * W), int(.15 * H), int(.85 * H)
            crop = img[y0:y1, x0:x1].copy()
            if pid in det:
                for side in ("right", "left"):
                    if det[pid][side]:
                        cx, cy = det[pid][side]["centroid_px"]
                        cv2.circle(crop, (int(cx - x0), int(cy - y0)), 6, (0, 0, 255), 1)
            cv2.imwrite(str(OUT / f"{pid}-front-bridge.png"), crop)
            print(pid, "front", W, H, "crop", crop.shape[1], crop.shape[0])
        elif "from behind" in v:
            img = cv2.imread(str(sz.parent / p["file"])); H, W = img.shape[:2]
            cv2.imwrite(str(OUT / f"{pid}-behind.png"), img)
            print(pid, "behind", W, H)
