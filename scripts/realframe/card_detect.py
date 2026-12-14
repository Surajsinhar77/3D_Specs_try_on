"""r22: find the bank card's four straight edges in a card photo, to sub-pixel precision.

Usage: python card_detect.py SEEDS.json OUT_DIR [PHOTO_NUMBER ...]

SEEDS.json (inputs set by eye, recorded): {"session_dir": ..., "photos": {"009": {"seed": [x, y],
"roi": [x0, y0, x1, y1], "tol": 14}, ...}}

Steps per photo (all automatic after the seed):
 1. Card region: pixels connected to the seed whose Lab colour is within `tol` of the seed's
    median colour (inside the ROI), cleaned, holes filled (the frame's wires lie on the card).
 2. Four sides: the region's outline simplified to a quadrilateral.
 3. Each side: outline points near that side (away from the rounded corners) -> RANSAC line.
 4. Sub-pixel: along the line every 1.5 px, the strongest grey-level step across the line
    (within +-6 px) -> robust straight-line fit (points over 2.5 sigma dropped, 3 rounds).
 5. Corners = crossings of neighbouring lines (sharp corners of the rectangle, so the card's
    rounded corners do not matter). Order: clockwise from the corner nearest the picture's top left,
    starting with a long side.
Writes OUT_DIR/card_<N>.json (corners, per-side residual RMS in px, points used) and
OUT_DIR/card_<N>_overlay.png (enlarged crop with the fitted lines, for checking by eye).
"""
import json
import os
import sys

import cv2
import numpy as np
from scipy import ndimage


def region_from_seed(img, seed, roi, tol):
    x0, y0, x1, y1 = roi
    sub = img[y0:y1, x0:x1]
    lab = cv2.cvtColor(cv2.GaussianBlur(sub, (5, 5), 1.2), cv2.COLOR_BGR2Lab).astype(np.float32)
    sx, sy = seed[0] - x0, seed[1] - y0
    ref = np.median(lab[sy - 3:sy + 4, sx - 3:sx + 4].reshape(-1, 3), axis=0)
    d = np.linalg.norm(lab - ref[None, None, :], axis=2)
    m = (d < tol).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, lab_cc = cv2.connectedComponents(m, connectivity=4)
    k = lab_cc[sy, sx]
    if k == 0:
        raise RuntimeError("seed not inside the colour region")
    reg = (lab_cc == k).astype(np.uint8)
    reg = cv2.morphologyEx(reg, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
    reg = ndimage.binary_fill_holes(reg).astype(np.uint8)
    full = np.zeros(img.shape[:2], np.uint8)
    full[y0:y1, x0:x1] = reg
    return full


def quad_from_region(reg):
    cs, _ = cv2.findContours(reg, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    c = max(cs, key=cv2.contourArea)
    hull = cv2.convexHull(c)
    peri = cv2.arcLength(hull, True)
    quad = None
    for eps in np.linspace(0.01, 0.15, 60):
        ap = cv2.approxPolyDP(hull, eps * peri, True)
        if len(ap) == 4:
            quad = ap[:, 0, :].astype(np.float64)
            break
    if quad is None:
        r = cv2.minAreaRect(c)
        quad = cv2.boxPoints(r).astype(np.float64)
    return quad, c[:, 0, :].astype(np.float64)


def fit_line_tls(pts):
    c = pts.mean(0)
    u, s, vt = np.linalg.svd(pts - c)
    d = vt[0]
    n = np.array([-d[1], d[0]])
    return c, d, n


def ransac_line(pts, thr=1.5, iters=400, rng=None):
    rng = rng or np.random.default_rng(0)
    best = None
    for _ in range(iters):
        i, j = rng.choice(len(pts), 2, replace=False)
        d = pts[j] - pts[i]
        L = np.linalg.norm(d)
        if L < 5:
            continue
        n = np.array([-d[1], d[0]]) / L
        r = np.abs((pts - pts[i]) @ n)
        inl = r < thr
        if best is None or inl.sum() > best.sum():
            best = inl
    return fit_line_tls(pts[best]), best


def subpixel_side(grey, gx, gy, c, d, n, length, centroid, end_skip=0.12, half=6.0):
    # orient n outward (away from the card's centroid)
    if np.dot(centroid - c, n) > 0:
        n = -n
    ts = np.arange(-length / 2 * (1 - 2 * end_skip), length / 2 * (1 - 2 * end_skip), 1.5)
    ss = np.arange(-half, half + 1e-9, 0.25)
    pts = []
    for t in ts:
        base = c + d * t
        P = base[None, :] + ss[:, None] * n[None, :]
        prof = ndimage.map_coordinates(grey, [P[:, 1], P[:, 0]], order=1, mode="nearest")
        der = np.gradient(prof, 0.25)
        k = int(np.argmax(np.abs(der)))
        if k == 0 or k == len(ss) - 1 or abs(der[k]) < 3.0:
            continue
        y0, y1, y2 = abs(der[k - 1]), abs(der[k]), abs(der[k + 1])
        den = y0 - 2 * y1 + y2
        off = 0.5 * (y0 - y2) / den if den != 0 else 0.0
        s_ = ss[k] + off * 0.25
        pts.append(base + n * s_)
    pts = np.array(pts)
    if len(pts) < 8:
        return None
    keep = np.ones(len(pts), bool)
    for _ in range(3):
        cc, dd, nn = fit_line_tls(pts[keep])
        r = (pts - cc) @ nn
        sig = max(np.std(r[keep]), 0.3)
        keep = np.abs(r) < 2.5 * sig
    cc, dd, nn = fit_line_tls(pts[keep])
    r = (pts[keep] - cc) @ nn
    return {"c": cc, "d": dd, "n": nn, "rms_px": float(np.sqrt(np.mean(r ** 2))), "n_used": int(keep.sum()),
            "n_found": int(len(pts)), "n_tried": int(len(ts)), "pts": pts[keep]}


def intersect(a, b):
    # a: c + t d ; b: c2 + s d2
    A = np.array([a["d"], -b["d"]]).T
    t = np.linalg.solve(A, b["c"] - a["c"])
    return a["c"] + t[0] * a["d"]


def run_one(num, cfg, session_dir, out_dir):
    path = os.path.join(session_dir, f"{num}_card-scale.jpg")
    img = cv2.imread(path)
    grey = cv2.GaussianBlur(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32), (0, 0), 1.0)
    reg = region_from_seed(img, cfg["seed"], cfg["roi"], cfg.get("tol", 14))
    quad, contour = quad_from_region(reg)
    centroid = quad.mean(0)
    sides = []
    for i in range(4):
        p, q = quad[i], quad[(i + 1) % 4]
        d = q - p
        L = np.linalg.norm(d)
        d /= L
        n = np.array([-d[1], d[0]])
        rel = contour - p
        along = rel @ d
        dist = np.abs(rel @ n)
        sel = (dist < 5) & (along > 0.12 * L) & (along < 0.88 * L)
        pts = contour[sel]
        if len(pts) < 10:
            sides.append(None)
            continue
        (c, dd, nn), _ = ransac_line(pts)
        res = subpixel_side(grey, None, None, c + dd * (((p + q) / 2 - c) @ dd), dd, nn, L, centroid)
        sides.append(res)
    info = {"photo": path, "seed": cfg["seed"], "roi": cfg["roi"], "tol": cfg.get("tol", 14),
            "region_px": int(reg.sum()), "quad_rough": quad.tolist()}
    if any(s is None for s in sides):
        info["status"] = "FAILED: a side has too few edge points"
        info["sides"] = [None if s is None else {k: v for k, v in s.items() if k not in ("pts",)} for s in sides]
        corners = None
    else:
        corners = np.array([intersect(sides[i - 1], sides[i]) for i in range(4)])
        # order clockwise (image y down) starting at the top-left-most corner
        ang = np.arctan2(corners[:, 1] - corners[:, 1].mean(), corners[:, 0] - corners[:, 0].mean())
        order = np.argsort(ang)
        corners = corners[order]
        side_list = [sides[(order[k] + 0) % 4] for k in range(4)]  # informational only
        start = int(np.argmin(corners.sum(1)))
        corners = np.roll(corners, -start, axis=0)
        lens = [np.linalg.norm(corners[(k + 1) % 4] - corners[k]) for k in range(4)]
        if lens[0] + lens[2] < lens[1] + lens[3]:
            corners = np.roll(corners, -1, axis=0)
            lens = lens[1:] + lens[:1]
        info["status"] = "ok"
        info["corners_px"] = corners.tolist()
        info["side_lengths_px"] = [float(x) for x in lens]
        info["sides"] = [{"rms_px": s["rms_px"], "n_used": s["n_used"], "n_found": s["n_found"], "n_tried": s["n_tried"],
                          "point": s["c"].tolist(), "dir": s["d"].tolist()} for s in sides]
        del side_list
    # overlay
    x0, y0, x1, y1 = cfg["roi"]
    sc = 3
    crop = cv2.resize(img[y0:y1, x0:x1], None, fx=sc, fy=sc, interpolation=cv2.INTER_CUBIC)
    rc = cv2.resize(reg[y0:y1, x0:x1], None, fx=sc, fy=sc, interpolation=cv2.INTER_NEAREST)
    cs, _ = cv2.findContours(rc, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    cv2.drawContours(crop, cs, -1, (255, 0, 255), 1)
    for s in sides:
        if s is None:
            continue
        for pt in s["pts"]:
            cv2.circle(crop, (int((pt[0] - x0) * sc), int((pt[1] - y0) * sc)), 1, (0, 255, 255), -1)
    if corners is not None:
        for k in range(4):
            a, b = corners[k], corners[(k + 1) % 4]
            cv2.line(crop, (int((a[0] - x0) * sc), int((a[1] - y0) * sc)), (int((b[0] - x0) * sc), int((b[1] - y0) * sc)), (0, 0, 255), 1, cv2.LINE_AA)
            cv2.putText(crop, str(k), (int((a[0] - x0) * sc) + 3, int((a[1] - y0) * sc) - 3), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)
    cv2.circle(crop, (int((cfg["seed"][0] - x0) * sc), int((cfg["seed"][1] - y0) * sc)), 5, (0, 255, 0), 2)
    cv2.imwrite(os.path.join(out_dir, f"card_{num}_overlay.png"), crop)
    with open(os.path.join(out_dir, f"card_{num}.json"), "w", encoding="utf-8") as f:
        json.dump(info, f, indent=1)
    rms = [round(s["rms_px"], 2) if s else None for s in sides]
    print(num, info["status"], "corners", None if corners is None else np.round(corners, 1).tolist(), "rms", rms)
    return info


def main():
    cfg = json.load(open(sys.argv[1], encoding="utf-8"))
    out = sys.argv[2]
    os.makedirs(out, exist_ok=True)
    nums = sys.argv[3:] or sorted(cfg["photos"].keys())
    for num in nums:
        try:
            run_one(num, cfg["photos"][num], cfg["session_dir"], out)
        except Exception as e:  # recorded, not hidden
            print(num, "FAILED:", repr(e))
            with open(os.path.join(out, f"card_{num}.json"), "w", encoding="utf-8") as f:
                json.dump({"photo": num, "status": f"FAILED: {e!r}", "cfg": cfg["photos"][num]}, f, indent=1)


if __name__ == "__main__":
    main()
