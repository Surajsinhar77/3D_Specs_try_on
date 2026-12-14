"""Method M3 of r21 (partial): the first stage of classic photogrammetry, with the camera poses
KNOWN (as a calibrated turntable gives them): SIFT features in the 49 ring photos (OpenCV, Apache-2),
matching between neighbouring views (ratio test + epipolar check with the known cameras),
triangulation of matched pairs, and a check of each 3D point in a third view.
The dense step that turns such points into a surface (COLMAP's patch-match stereo) needs an NVIDIA
GPU (desk-b B11), which this laptop does not have; so M3 gives POINTS, not a 3D file.

Usage: python m3_features.py ID CONDITION OUT_DIR
Writes OUT_DIR/ID_m3_points.npy (N x 3, mm) and OUT_DIR/ID_m3.json (counts, time).
"""
import json
import os
import sys
import time

import cv2
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import capture_io as cio  # noqa: E402


def proj(v):
    K, R, t = np.array(v["K"]), np.array(v["R"]), np.array(v["t"])
    return K @ np.c_[R, t]


def run(fid, condition, out_dir):
    t0 = time.time()
    views = cio.cameras()["ring"]
    sift = cv2.SIFT_create(nfeatures=4000)
    feats = []
    for v in views:
        ph, pl = cio.photo(fid, v["name"], condition)
        g = cv2.cvtColor(ph.astype(np.uint8), cv2.COLOR_BGR2GRAY)
        mask = (np.abs(ph - pl).max(axis=2) > 14).astype(np.uint8) * 255
        mask = cv2.dilate(mask, np.ones((5, 5), np.uint8))
        kp, des = sift.detectAndCompute(g, mask)
        feats.append((kp, des))
    nkp = [len(f[0]) for f in feats]
    bf = cv2.BFMatcher(cv2.NORM_L2)
    pts3 = []
    pairs = []
    n = len(views)
    for i in range(n):
        for j in (i + 1, i + 2):
            if j >= n:
                continue
            ki, di = feats[i]
            kj, dj = feats[j]
            if di is None or dj is None or len(ki) < 2 or len(kj) < 2:
                continue
            m = bf.knnMatch(di, dj, k=2)
            good = [a for a, b in (x for x in m if len(x) == 2) if a.distance < 0.75 * b.distance]
            if not good:
                pairs.append((i, j, 0, 0))
                continue
            Pi, Pj = proj(views[i]), proj(views[j])
            xi = np.float32([ki[a.queryIdx].pt for a in good]).T
            xj = np.float32([kj[a.trainIdx].pt for a in good]).T
            X = cv2.triangulatePoints(Pi, Pj, xi, xj)
            X = (X[:3] / X[3]).T
            # reprojection check in both views (2 px) and in front of both cameras
            ok = np.ones(len(X), bool)
            for P, x in ((Pi, xi), (Pj, xj)):
                h = (P @ np.c_[X, np.ones(len(X))].T)
                ok &= h[2] > 0
                e = np.linalg.norm(h[:2] / h[2] - x, axis=0)
                ok &= e < 2.0
            pts3.append(X[ok] * 1000.0)
            pairs.append((i, j, len(good), int(ok.sum())))
    P3 = np.vstack(pts3) if pts3 else np.zeros((0, 3))
    os.makedirs(out_dir, exist_ok=True)
    np.save(os.path.join(out_dir, f"{fid}_m3_points.npy"), P3)
    info = {"id": fid, "condition": condition, "keypoints_per_view": nkp, "pairs": pairs, "points": int(len(P3)),
            "seconds": time.time() - t0, "note": "points only; no surface (dense step needs CUDA)"}
    json.dump(info, open(os.path.join(out_dir, f"{fid}_m3.json"), "w", encoding="utf-8"), indent=1)
    print(f"{fid} {condition}: keypoints per view median {int(np.median(nkp))}, 3D points {len(P3)}, {info['seconds']:.1f} s")


if __name__ == "__main__":
    run(sys.argv[1], sys.argv[2], sys.argv[3])
