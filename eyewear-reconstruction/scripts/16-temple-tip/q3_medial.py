"""Experiment E2 (2026-12-15): near temple in the three-quarter photo by MEDIAL AXIS width.
Rules (fixed before the run):
- Object = colour distance to background > 60, small holes closed (5 px).
- Front cut: x_cut = the rightmost column whose object height > 0.5 x the tallest column (the front); the near temple
  = the connected object part right of x_cut that contains the rightmost object pixel.
- Skeleton (skimage.morphology.skeletonize); width at a skeleton pixel = 2 x distance transform (perpendicular to the
  band in the image, any direction).
- Order: the skeleton's longest path, from its end nearest the rightmost pixel (the tip) to the other end (root).
- Per point: path length from the root (px), width (px).
Writes overlays results/16-temple-tip/e2/<spec>.jpg and e2.json. Read-only on the data."""
import json, pathlib
import cv2, numpy as np
from skimage.morphology import skeletonize
from scipy.sparse.csgraph import dijkstra
from scipy.sparse import coo_matrix

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "results/16-temple-tip/e2"; OUT.mkdir(parents=True, exist_ok=True)


def longest_path(sk):
    ys, xs = np.nonzero(sk); n = len(ys)
    if n < 10:
        return None
    idx = -np.ones(sk.shape, int); idx[ys, xs] = np.arange(n)
    r, c, w = [], [], []
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            if dy == dx == 0:
                continue
            yy, xx = ys + dy, xs + dx
            ok = (yy >= 0) & (xx >= 0) & (yy < sk.shape[0]) & (xx < sk.shape[1])
            j = np.full(n, -1); j[ok] = idx[yy[ok], xx[ok]]
            m = j >= 0
            r += list(np.nonzero(m)[0]); c += list(j[m]); w += [np.hypot(dy, dx)] * int(m.sum())
    G = coo_matrix((w, (r, c)), shape=(n, n)).tocsr()
    start = int(np.argmax(xs))                       # tip end = rightmost skeleton pixel
    d, pred = dijkstra(G, indices=start, return_predecessors=True)
    d[np.isinf(d)] = -1; end = int(np.argmax(d))
    path = [end]
    while path[-1] != start:
        p = pred[path[-1]]
        if p < 0:
            break
        path.append(p)
    return np.stack([xs[path], ys[path]], 1), d[path]   # from root (end) to tip (start)


res = []
for sz in sorted((ROOT / "data").glob("shop-frames*/*/*/sizes.json")):
    j = json.loads(sz.read_text(encoding="utf-8"))
    ph = [x for x in j["photos"] if x["view"] == "three-quarter"]
    if not ph:
        continue
    img = cv2.imread(str(sz.parent / ph[0]["file"])); H, W = img.shape[:2]
    bg = np.median(np.concatenate([img[0], img[-1], img[:, 0], img[:, -1]]), axis=0)
    obj = (np.linalg.norm(img.astype(float) - bg, axis=2) > 60).astype(np.uint8)
    obj = cv2.morphologyEx(obj, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    # v1 and v2 cut the front by column height (both failed, SEEN); v3 keeps the whole object and cuts by the
    # skeleton junction below.
    x_cut = -1
    part = obj.copy()
    n, lab, st, _ = cv2.connectedComponentsWithStats(part, 8)
    if n < 2:
        res.append({"spec": j["product_name"], "status": "no temple right of the front"}); continue
    ys, xs = np.nonzero(part); k = lab[ys[np.argmax(xs)], xs[np.argmax(xs)]]
    temple = (lab == k).astype(np.uint8)
    dt = cv2.distanceTransform(temple, cv2.DIST_L2, 5)
    sk = skeletonize(temple > 0)
    lp = longest_path(sk)
    if lp is None:
        res.append({"spec": j["product_name"], "status": "skeleton too small"}); continue
    P, dist = lp
    # v3 (2026-12-15): the front cut by column height failed twice (v1 cut on the drop; v2 kept the whole front, SEEN).
    # New rule by SHAPE: walk the longest skeleton path from the tip; stop at the first junction whose side branch
    # (skeleton minus the path) is longer than 3 x the median width so far -> there the temple meets the front.
    Pt = P[::-1]                                      # from the tip
    rest = sk.copy(); rest[Pt[:, 1], Pt[:, 0]] = False
    nl, lab2, st2, _ = cv2.connectedComponentsWithStats(rest.astype(np.uint8), 8)
    widths_so_far, cut = [], len(Pt)
    for i, (x, y) in enumerate(Pt):
        widths_so_far.append(2 * dt[y, x])
        if i < 20:
            continue
        nb = lab2[max(0, y - 1):y + 2, max(0, x - 1):x + 2].ravel()
        big = [l for l in set(nb) if l > 0 and st2[l, 4] > 3 * np.median(widths_so_far)]
        if big:
            cut = i; break
    Pt = Pt[:cut]
    P = Pt[::-1]                                      # root (junction) -> tip
    D = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(P, axis=0).T))])
    width = 2 * dt[P[:, 1], P[:, 0]]
    temple = np.zeros_like(temple)                    # draw only the cut temple path region
    for (x, y), wd in zip(P, width):
        cv2.circle(temple, (int(x), int(y)), max(1, int(wd / 2)), 1, -1)
    ov = img.copy(); ov[temple > 0] = (0.6 * ov[temple > 0] + 0.4 * np.array([0, 255, 255])).astype(np.uint8)
    for (x, y), wd in zip(P[::8], width[::8]):
        cv2.circle(ov, (int(x), int(y)), max(1, int(wd / 2)), (0, 0, 255), 1)
    cv2.imwrite(str(OUT / (j["product_name"].replace(" ", "_").replace("#", "") + ".jpg")), ov)
    res.append({"spec": j["product_name"], "product_id": j["product_id"], "tip_touches_right_border": bool(xs.max() >= W - 3),
                "x_cut": x_cut, "path_px": round(float(D[-1]), 1),
                "s_px": [round(float(v), 1) for v in D], "width_px": [round(float(v), 1) for v in width],
                "xy": P.tolist()})
(OUT / "e2.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
for r in res:
    if "width_px" in r:
        w = np.array(r["width_px"]); print(f'{r["spec"][-14:]:14s} path {r["path_px"]:7.0f} px  width median {np.median(w):5.1f} '
                                           f'root-30% {np.median(w[:max(1, len(w) * 3 // 10)]):5.1f} last-20% {np.median(w[-max(1, len(w) // 5):]):5.1f}')
    else:
        print(r["spec"], r["status"])
