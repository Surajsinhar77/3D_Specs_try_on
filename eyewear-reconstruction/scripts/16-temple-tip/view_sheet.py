"""Contact sheet of one photo view for all specs (arg: view name prefix, e.g. 'three-quarter' or 'other (try-on cut-out, three-quarter')."""
import json, sys, pathlib
import cv2, numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "results/16-temple-tip/checks"; OUT.mkdir(parents=True, exist_ok=True)
want = sys.argv[1]; tag = sys.argv[2]
tiles = []
for sz in sorted((ROOT / "data").glob("shop-frames*/*/*/sizes.json")):
    j = json.loads(sz.read_text(encoding="utf-8"))
    ph = [x for x in j["photos"] if x["view"].startswith(want)]
    if not ph:
        continue
    img = cv2.imread(str(sz.parent / ph[0]["file"]), cv2.IMREAD_UNCHANGED)
    if img is None:
        continue
    if img.ndim == 3 and img.shape[2] == 4:   # RGBA: show on white
        a = img[:, :, 3:4] / 255.0; img = (img[:, :, :3] * a + 255 * (1 - a)).astype(np.uint8)
    s = min(800 / img.shape[1], 400 / img.shape[0]); r = cv2.resize(img, (int(img.shape[1] * s), int(img.shape[0] * s)))
    t = np.full((400, 800, 3), 255, np.uint8); t[:r.shape[0], :r.shape[1]] = r
    cv2.putText(t, j["product_name"][-14:], (6, 28), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 255), 2)
    tiles.append(t)
tiles += [np.full((400, 800, 3), 255, np.uint8)] * ((-len(tiles)) % 3)
for k in range(0, len(tiles), 15):
    part = tiles[k:k + 15]; part += [np.full((400, 800, 3), 255, np.uint8)] * ((-len(part)) % 3)
    cv2.imwrite(str(OUT / f"{tag}_{k // 15 + 1}.jpg"), np.vstack([np.hstack(part[i:i + 3]) for i in range(0, len(part), 3)]))
print(len(tiles))
