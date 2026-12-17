"""Dependency review (2026-12-15): zoom (3x) on the temple STRAIGHT part (35-60 % of the object length, the columns the
temple step used for band_px) in the true side photo of each measured spec, to see by eye whether the band is one
temple or two overlapping temples. Writes results/16-temple-tip/checks/straight_zoom.jpg."""
import json, pathlib
import cv2, numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
I = json.loads((ROOT / "results/15-temple/checks/bend_iso/bend_iso.json").read_text(encoding="utf-8"))
T = json.loads((ROOT / "results/15-temple/temple-29.json").read_text(encoding="utf-8"))
tiles = []
for b in I:
    if b["product_id"] not in T["measured_set"]:
        continue
    img = cv2.imread(b["photo"]); H, W = img.shape[:2]
    if b["flipped"]:
        img = img[:, ::-1].copy()
    bg = np.median(np.concatenate([img[0], img[-1], img[:, 0], img[:, -1]]), axis=0)
    obj = np.linalg.norm(img.astype(float) - bg, axis=2) > 60
    xs = np.nonzero(obj.any(axis=0))[0]; x0, x1 = xs.min(), xs.max(); L = x1 - x0
    xa, xb = x0 + int(0.40 * L), x0 + int(0.55 * L)
    ys = np.nonzero(obj[:, xa:xb].any(axis=1))[0]
    c = img[max(0, ys.min() - 15):min(H, ys.max() + 15), xa:xb]
    c = cv2.resize(c, None, fx=3, fy=3, interpolation=cv2.INTER_CUBIC)
    s = min(900 / c.shape[1], 300 / c.shape[0]); c = cv2.resize(c, (int(c.shape[1] * s), int(c.shape[0] * s)))
    t = np.full((300, 900, 3), 255, np.uint8); t[:c.shape[0], :c.shape[1]] = c
    band = b["temples"]["single"]["band_px"]
    cv2.putText(t, f'{b["product_id"]} band {band:.0f}px', (6, 26), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
    tiles.append(t)
cv2.imwrite(str(ROOT / "results/16-temple-tip/checks/straight_zoom.jpg"), np.vstack(tiles))
print(len(tiles))
