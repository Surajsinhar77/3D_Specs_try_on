"""r22: the webcam's focal length from the bank card's rectangle (planar-target calibration).

Usage: python calib_f.py OUT.json EDGES_JSON [EDGES_JSON ...]

Model: pinhole, principal point at the picture centre (640, 360), square pixels, no skew, no lens
distortion (all ASSUMED). Card = 85.60 x 53.98 mm rectangle (ISO/IEC 7810 ID-1, ASSUMED for this
card). Corners from card_edges.py (line crossings: TL, TR, BR, BL).

Three estimates:
 1. per photo, closed form from the plane-to-image homography (orthogonality and equal length
    of the card's two axes); each gives f^2, which can be negative or huge when the card faces the
    camera (no information) - reported as is;
 2. all photos together: for each f from 300 to 3000 px, every photo's pose by solvePnP (IPPE), and
    the summed squared corner reprojection error; the minimum and the range where the sum rises by
    3.84 * sigma^2 (95% for one unknown, sigma = corner position noise, from the edge fits);
 3. the same leaving one photo out each time (spread).
"""
import json
import sys

import cv2
import numpy as np

W, H = 85.60, 53.98
CX, CY = 640.0, 360.0
OBJ = np.array([[0, 0, 0], [W, 0, 0], [W, H, 0], [0, H, 0]], np.float64)


def corner_sigma(info):
    # 1-sigma position of a corner: combine the two lines' offset and angle errors at the corner
    s = []
    for side in info["sides"].values():
        if side is None:
            continue
        lever = 0.5 * np.mean(info["side_lengths_px"])
        s.append(np.hypot(side["sigma_offset_px"], side["sigma_angle_rad"] * lever))
    return float(np.sqrt(2) * np.median(s))


def f_closed(img_pts):
    Hm, _ = cv2.findHomography(OBJ[:, :2], img_pts)
    Hm = Hm.copy()
    Hm[0] -= CX * Hm[2]
    Hm[1] -= CY * Hm[2]
    h1, h2 = Hm[:, 0], Hm[:, 1]
    out = {}
    den1 = h1[2] * h2[2]
    out["f_from_orthogonality"] = float(np.sqrt(-(h1[0] * h2[0] + h1[1] * h2[1]) / den1)) if den1 != 0 and -(h1[0] * h2[0] + h1[1] * h2[1]) / den1 > 0 else None
    den2 = h1[2] ** 2 - h2[2] ** 2
    v = -(h1[0] ** 2 + h1[1] ** 2 - h2[0] ** 2 - h2[1] ** 2) / den2 if den2 != 0 else -1
    out["f_from_equal_length"] = float(np.sqrt(v)) if v > 0 else None
    return out


def sse_at(f, sets):
    K = np.array([[f, 0, CX], [0, f, CY], [0, 0, 1]], np.float64)
    tot = 0.0
    per = []
    for p in sets:
        ok, rv, tv = cv2.solvePnP(OBJ, p, K, None, flags=cv2.SOLVEPNP_IPPE)
        proj, _ = cv2.projectPoints(OBJ, rv, tv, K, None)
        e = float(np.sum((proj[:, 0, :] - p) ** 2))
        per.append(e)
        tot += e
    return tot, per


def profile(sets, fs):
    return np.array([sse_at(f, sets)[0] for f in fs])


def interval(fs, sse, sigma):
    chi = sse / sigma ** 2
    k = int(np.argmin(chi))
    ok = chi <= chi[k] + 3.84
    return float(fs[k]), float(fs[ok].min()), float(fs[ok].max()), bool(ok[0] or ok[-1])


def main():
    out = sys.argv[1]
    infos = [json.load(open(p, encoding="utf-8")) for p in sys.argv[2:]]
    sets = [np.array(i["corners_px"], np.float64) for i in infos]
    names = [i["photo"][-21:] for i in infos]
    sig = float(np.median([corner_sigma(i) for i in infos]))
    fs = np.arange(300.0, 3000.0 + 1e-9, 5.0)
    sse = profile(sets, fs)
    best, lo, hi, at_edge = interval(fs, sse, sig)
    res = {"assumptions": "principal point (640,360), square pixels, no skew, no distortion; card 85.60 x 53.98 mm (ID-1) assumed",
           "photos": names, "corner_sigma_px": sig,
           "per_photo_closed_form": {n: f_closed(p) for n, p in zip(names, sets)},
           "joint": {"f_best_px": best, "f_95_low_px": lo, "f_95_high_px": hi, "interval_reaches_search_edge": at_edge,
                     "rms_reproj_px_at_best": float(np.sqrt(sse[int(np.argmin(sse))] / (4 * len(sets)))),
                     "sse_profile_every_100px": {int(f): float(s) for f, s in zip(fs, sse) if int(f) % 100 == 0}},
           "leave_one_out": {}}
    for k in range(len(sets)):
        sub = [s for j, s in enumerate(sets) if j != k]
        if not sub:
            continue
        b, l2, h2, e2 = interval(fs, profile(sub, fs), sig)
        res["leave_one_out"][names[k]] = {"f_best_px": b, "f_95_low_px": l2, "f_95_high_px": h2, "reaches_edge": e2}
    # card aspect ratio check at the best f (rectified side lengths)
    K = np.array([[best, 0, CX], [0, best, CY], [0, 0, 1]])
    tilts = {}
    for n, p in zip(names, sets):
        ok, rv, tv = cv2.solvePnP(OBJ, p, K, None, flags=cv2.SOLVEPNP_IPPE)
        R, _ = cv2.Rodrigues(rv)
        tilts[n] = {"card_tilt_deg_from_facing_camera": float(np.degrees(np.arccos(abs(R[2, 2])))),
                    "card_distance_mm": float(tv[2, 0])}
    res["poses_at_best_f"] = tilts
    with open(out, "w", encoding="utf-8") as f:
        json.dump(res, f, indent=1)
    print(json.dumps({k: res[k] for k in ("photos", "corner_sigma_px", "per_photo_closed_form", "joint", "leave_one_out", "poses_at_best_f")}, indent=1)[:3500])


if __name__ == "__main__":
    main()
