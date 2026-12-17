"""Hinge exploration (not the build): on each EyeBuyDirect side photo, show
- background-coloured holes enclosed by the frame (lens openings seen through the frame), each with an id,
- metal candidates (grey, low saturation, mid-bright, touching dark frame pixels).
Writes results/14-hinge/explore/<spec>_side_explore.jpg and a contact sheet. Read-only on the data."""
import json, pathlib
import cv2
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "results/14-hinge/explore"
OUT.mkdir(parents=True, exist_ok=True)


def side_photo(sz):
    j = json.loads(sz.read_text(encoding="utf-8"))
    p = [x for x in j["photos"] if x["view"] == "side"][0]
    return j["product_name"], sz.parent / p["file"]


def analyse(path):
    img = cv2.imread(str(path)); H, W = img.shape[:2]
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    border = np.concatenate([img[0], img[-1], img[:, 0], img[:, -1]])
    bg = np.median(border, axis=0)
    dist = np.linalg.norm(img.astype(float) - bg, axis=2)
    dark = (g < 110).astype(np.uint8)
    # front end: the end where the dark object is tallest
    colh = dark.sum(axis=0)
    left_front = colh[: W // 3].max() >= colh[-W // 3:].max()
    # holes: not dark, not connected to the border through non-dark pixels
    nd = (1 - dark).astype(np.uint8)
    n, lab, st, cen = cv2.connectedComponentsWithStats(nd, 4)
    holes = []
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if x == 0 or y == 0 or x + w >= W or y + h >= H:
            continue
        if a < 0.0008 * H * W:
            continue
        holes.append((i, x, y, w, h, a))
    # metal: low saturation, mid-bright, not background, near dark pixels
    near_dark = cv2.dilate(dark, np.ones((9, 9), np.uint8))
    metal = ((hsv[:, :, 1] < 70) & (hsv[:, :, 2] > 110) & (dist > 18) & (near_dark > 0)).astype(np.uint8)
    metal = cv2.morphologyEx(metal, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    m, mlab, mst, _ = cv2.connectedComponentsWithStats(metal, 8)
    ov = img.copy()
    for (i, x, y, w, h, a) in holes:
        ov[lab == i] = (0.5 * ov[lab == i] + 0.5 * np.array([0, 200, 0])).astype(np.uint8)
        cv2.rectangle(ov, (x, y), (x + w, y + h), (0, 150, 0), 2)
        cv2.putText(ov, f"h{i}", (x, y + 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 120, 0), 2)
    for k in range(1, m):
        x, y, w, h, a = mst[k]
        if a < 150:
            continue
        cv2.rectangle(ov, (x, y), (x + w, y + h), (0, 0, 255), 2)
        cv2.putText(ov, f"m{k}:{a}", (x, max(30, y - 5)), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
    return ov, left_front


tiles = []
for sz in sorted((ROOT / "data").glob("shop-frames*/eyebuydirect/*/sizes.json")):
    name, path = side_photo(sz)
    ov, lf = analyse(path)
    W = ov.shape[1]; cw = int(W * 0.45)
    crop = ov[:, :cw] if lf else ov[:, W - cw:]
    cv2.imwrite(str(OUT / f"{name}_side_explore.jpg"), ov)
    t = cv2.resize(crop, (720, int(crop.shape[0] * 720 / crop.shape[1])))
    cv2.putText(t, name, (8, 40), cv2.FONT_HERSHEY_SIMPLEX, 1.3, (255, 0, 0), 3)
    tiles.append(t)
h = max(t.shape[0] for t in tiles)
tiles = [np.vstack([t, np.full((h - t.shape[0], 720, 3), 255, np.uint8)]) for t in tiles]
for s in range(0, len(tiles), 6):
    part = tiles[s:s + 6] + [np.full((h, 720, 3), 255, np.uint8)] * (6 - len(tiles[s:s + 6]))
    cv2.imwrite(str(OUT / f"sheet_{s // 6 + 1}.jpg"), np.vstack([np.hstack(part[0:3]), np.hstack(part[3:6])]))
print("done", len(tiles))
