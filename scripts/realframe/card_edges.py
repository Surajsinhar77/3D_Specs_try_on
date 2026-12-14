"""r22: the bank card's straight edges, refined to sub-pixel from short segments set by eye.

Usage: python card_edges.py SIDES.json OUT_DIR [PHOTO_NUMBER ...]

Why: the automatic card finder (card_detect.py, run 01:0x) failed: the glasses, fingers and arms
cover the card, so the card's colour region does not give its outline (SEEN on the overlays).
So each visible edge is given by eye as a segment ON a clear part of that edge (SIDES.json,
recorded); the script then finds the strongest grey-level step within +-SEARCH px of the
segment, every 1 px along it, fits a straight line (points over 2.5 sigma dropped, 3 rounds) and
reports the line's residual (px). Corners = crossings of neighbouring lines (needs all 4 sides).

SIDES.json: {"session_dir": ..., "search_px": 6, "photos": {"009": {"top": [x0,y0,x1,y1],
"right": [...], "bottom": [...], "left": [...]}, ...}}  (a missing side is left out)
Writes OUT_DIR/edges_<N>.json and OUT_DIR/edges_<N>_overlay.png.
"""
import json
import os
import sys

import cv2
import numpy as np
from scipy import ndimage

ORDER = ("top", "right", "bottom", "left")


def tls(pts):
    c = pts.mean(0)
    _, _, vt = np.linalg.svd(pts - c)
    d = vt[0]
    return c, d, np.array([-d[1], d[0]])


def refine(grey, seg, search):
    p = np.array(seg[:2], float)
    q = np.array(seg[2:], float)
    d = q - p
    L = np.linalg.norm(d)
    d /= L
    n = np.array([-d[1], d[0]])
    ss = np.arange(-search, search + 1e-9, 0.25)
    pts, strength = [], []
    for t in np.arange(0, L + 1e-9, 1.0):
        base = p + d * t
        P = base[None, :] + ss[:, None] * n[None, :]
        prof = ndimage.map_coordinates(grey, [P[:, 1], P[:, 0]], order=1, mode="nearest")
        der = np.gradient(prof, 0.25)
        k = int(np.argmax(np.abs(der)))
        if k == 0 or k == len(ss) - 1 or abs(der[k]) < 2.0:
            continue
        y0, y1, y2 = abs(der[k - 1]), abs(der[k]), abs(der[k + 1])
        den = y0 - 2 * y1 + y2
        off = 0.5 * (y0 - y2) / den if den != 0 else 0.0
        pts.append(base + n * (ss[k] + off * 0.25))
        strength.append(float(abs(der[k])))
    pts = np.array(pts)
    if len(pts) < 8:
        return None
    keep = np.ones(len(pts), bool)
    for _ in range(3):
        c, dd, nn = tls(pts[keep])
        r = (pts - c) @ nn
        sig = max(np.std(r[keep]), 0.25)
        keep = np.abs(r) < 2.5 * sig
    c, dd, nn = tls(pts[keep])
    r = (pts[keep] - c) @ nn
    # angle uncertainty of the fitted line (1 sigma), from the residual and the spread along it
    along = (pts[keep] - c) @ dd
    sig_r = float(np.sqrt(np.sum(r ** 2) / max(len(r) - 2, 1)))
    sig_ang = sig_r / max(float(np.sqrt(np.sum(along ** 2))), 1e-6)
    return {"c": c, "d": dd, "n": nn, "rms_px": float(np.sqrt(np.mean(r ** 2))), "sigma_offset_px": sig_r / np.sqrt(keep.sum()),
            "sigma_angle_rad": sig_ang, "n_used": int(keep.sum()), "n_tried": int(np.floor(L) + 1), "pts": pts[keep],
            "median_step": float(np.median(np.array(strength)[keep]))}


def cross(a, b):
    A = np.array([a["d"], -b["d"]]).T
    t = np.linalg.solve(A, b["c"] - a["c"])
    return a["c"] + t[0] * a["d"]


def run_one(num, sides_cfg, session_dir, search, out_dir):
    path = os.path.join(session_dir, f"{num}_card-scale.jpg")
    img = cv2.imread(path)
    grey = cv2.GaussianBlur(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32), (0, 0), 0.8)
    res = {}
    for s in ORDER:
        if s in sides_cfg:
            res[s] = refine(grey, sides_cfg[s], search)
    info = {"photo": path, "segments_by_eye": sides_cfg, "search_px": search,
            "sides": {s: (None if r is None else {k: (v.tolist() if isinstance(v, np.ndarray) and k != "pts" else v)
                                                for k, v in r.items() if k != "pts"}) for s, r in res.items()}}
    corners = None
    if all(res.get(s) is not None for s in ORDER):
        corners = np.array([cross(res["left"], res["top"]), cross(res["top"], res["right"]),
                            cross(res["right"], res["bottom"]), cross(res["bottom"], res["left"])])
        info["corners_px"] = corners.tolist()          # TL, TR, BR, BL
        info["side_lengths_px"] = [float(np.linalg.norm(corners[(k + 1) % 4] - corners[k])) for k in range(4)]
        info["status"] = "ok: 4 sides"
    else:
        info["status"] = "partial: sides found " + ",".join(s for s in ORDER if res.get(s) is not None)
    # overlay
    allp = np.vstack([np.array(sides_cfg[s]).reshape(2, 2) for s in sides_cfg])
    x0, y0 = np.maximum(allp.min(0).astype(int) - 25, 0)
    x1, y1 = np.minimum(allp.max(0).astype(int) + 25, [img.shape[1], img.shape[0]])
    sc = 3
    crop = cv2.resize(img[y0:y1, x0:x1], None, fx=sc, fy=sc, interpolation=cv2.INTER_CUBIC)
    for s, r in res.items():
        if r is None:
            continue
        for pt in r["pts"]:
            cv2.circle(crop, (int((pt[0] - x0) * sc), int((pt[1] - y0) * sc)), 1, (0, 255, 255), -1)
        a = r["c"] - r["d"] * 400
        b = r["c"] + r["d"] * 400
        cv2.line(crop, (int((a[0] - x0) * sc), int((a[1] - y0) * sc)), (int((b[0] - x0) * sc), int((b[1] - y0) * sc)), (0, 0, 255), 1, cv2.LINE_AA)
    if corners is not None:
        for k, c in enumerate(corners):
            cv2.circle(crop, (int((c[0] - x0) * sc), int((c[1] - y0) * sc)), 4, (255, 0, 0), 2)
    cv2.imwrite(os.path.join(out_dir, f"edges_{num}_overlay.png"), crop)
    with open(os.path.join(out_dir, f"edges_{num}.json"), "w", encoding="utf-8") as f:
        json.dump(info, f, indent=1)
    print(num, info["status"], {s: (None if r is None else (round(r["rms_px"], 2), r["n_used"], r["n_tried"])) for s, r in res.items()},
          "corners", None if corners is None else np.round(corners, 1).tolist())


def main():
    cfg = json.load(open(sys.argv[1], encoding="utf-8"))
    out = sys.argv[2]
    os.makedirs(out, exist_ok=True)
    nums = sys.argv[3:] or sorted(cfg["photos"].keys())
    for num in nums:
        run_one(num, cfg["photos"][num], cfg["session_dir"], cfg.get("search_px", 6), out)


if __name__ == "__main__":
    main()
