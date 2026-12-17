"""Part 8 look, step 1 (2026-12-16, owner's "yes" to the corrected output, 20-look.md 8): one picture per frame for the
full-size by-eye look (finish, opacity, pattern, visible metal parts other than rivets/screws, two-tone layers).
Top: the front photo's wearer-right half of the frame box, NOT resized. Bottom: the side photo, scaled to the same
width (labelled). Output: results/20-look/evidence/zoom/<product_id>-look.png. INTERNAL R&D ONLY (shop photos)."""
import json, pathlib
import cv2, numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "results/20-look/evidence/zoom"; OUT.mkdir(parents=True, exist_ok=True)
sizes = {}
for sz in (ROOT / "data").glob("shop-frames*/*/*/sizes.json"):
    j = json.loads(sz.read_text(encoding="utf-8")); sizes[j["product_name"]] = (j, sz.parent)
for f in json.loads((ROOT / "results/13-front/front-29.json").read_text(encoding="utf-8"))["records"]:
    s, d = sizes[f["spec"]]
    img = cv2.imread(f["front_photo"]); g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    ys, xs = np.nonzero(g <= 180)
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    top = img[max(0, y0 - 10):y1 + 10, max(0, x0 - 10):(x0 + x1) // 2]
    side = next((p for p in s.get("photos") or [] if p.get("view") == "side"), None)
    sim = cv2.imread(str(d / side["file"])) if side else np.full((100, top.shape[1], 3), 255, np.uint8)
    sim = cv2.resize(sim, (top.shape[1], max(1, int(sim.shape[0] * top.shape[1] / sim.shape[1]))))
    cv2.putText(sim, "side view, scaled", (6, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 0, 0), 2)
    cv2.putText(top, f"{s['product_id']} front, not resized", (6, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 0, 0), 2)
    cv2.imwrite(str(OUT / f"{s['product_id']}-look.png"), np.vstack([top, sim]))
    print(s["product_id"], f["spec"], top.shape[1], "x", top.shape[0] + sim.shape[0])
