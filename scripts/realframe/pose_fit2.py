"""r22 pose fit v2 (method change after 5 failed tries of pose_fit.py on build photos #2 and #9):
fit the copy's FRONT (its two lens outlines, a flat curve, measured on card #9) to the inner rim
points of the two lens openings in the photo, as in the card fits that worked; then measure the
whole copy's silhouette at that pose.

Usage: python pose_fit2.py GLB FRONT_TEMPLATE.json MASK_DIR PHOTO_DIR OUT_DIR F_PX PHOTO_NUMBER [...]

Per photo:
 1. lens openings: the photo's frame pixels + hands, closed with a 31 px disc, holes that are round
    (build_frame.openings); rim points by rays from each opening's centre on the frame mask
    (build_frame.rays_inner). Fewer than two openings -> "pose not found" (counted as a failure).
 2. front pose (6 numbers, focal length fixed): 50 starts (pitch and yaw -60..60 by 30 degrees, front
    or back), the turn in the picture from the two centres, the depth from their distance; graduated
    robust least squares (loss scale 15 -> 5 -> 1.5 px); residual = distance from each rim point to the
    nearest point of the projected lens outlines. Best = most rim points within 2 px.
 3. the copy is mirror-symmetric, so 4 poses give the same lens outlines (as found, turned to face the
    other way, upside down, both); the one whose WHOLE copy best matches the photo's frame mask
    (symmetric truncated chamfer in the compared region) is kept.
 4. measures and sheet as pose_fit.py (IoU, IoU with 2 px tolerance, mean edge distance, components).
"""
import csv
import json
import math
import os
import sys
import time

import cv2
import numpy as np
from scipy.optimize import least_squares
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import pose_fit as pf  # noqa: E402
from build_frame import openings, rays_inner  # noqa: E402
from segment import load_masks  # noqa: E402


def openings2(wall0):
    """REVISED between 01:39:49 and 01:40:48 (an earlier "01:43" here was not read from the clock)
    after the first held-out run (v1) found two openings in only 2 of 28 photos
    (gaps in the rims and hands touching the lenses let the openings leak; SEEN on #4, #7, #11).
    Measuring-tool change only; the copy is not changed. Tries closing discs 31, 45, 61 px; accepts
    holes with fill >= 0.75 and length/width <= 3 (turned lenses look narrow); takes the two largest
    whose areas are within a factor 2.5 of each other."""
    h, w = wall0.shape
    for kd in (31, 45, 61):
        F = cv2.morphologyEx(wall0, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (kd, kd)))
        inv = (F == 0).astype(np.uint8)
        n, lab, st, _ = cv2.connectedComponentsWithStats(inv, connectivity=4)
        cands = []
        for k in range(1, n):
            x, y, ww, hh, a = st[k]
            if x == 0 or y == 0 or x + ww >= w or y + hh >= h or a < 1500 or a > 150000:
                continue
            from scipy import ndimage
            reg = ndimage.binary_fill_holes(lab == k).astype(np.uint8)
            cs, _ = cv2.findContours(reg, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
            c = max(cs, key=cv2.contourArea)
            if len(c) < 20:
                continue
            (ex, ey), (ew, eh), _ = cv2.fitEllipse(c)
            fill = reg.sum() / (math.pi * ew * eh / 4)
            if fill < 0.75 or max(ew, eh) / max(min(ew, eh), 1) > 3.0:
                continue
            cands.append({"area": int(reg.sum()), "contour": c[:, 0, :].astype(float), "centre": np.array([ex, ey]), "mask": reg})
        cands.sort(key=lambda d: -d["area"])
        for i in range(len(cands)):
            for j in range(i + 1, len(cands)):
                if cands[j]["area"] * 2.5 >= cands[i]["area"]:
                    return cands[i], cands[j], kd
    raise RuntimeError("two lens openings not found with closing 31, 45 or 61 px")


def front_curves(tmpl):
    L = np.array(tmpl["lens_inner_mm"]["L"])
    R = np.array(tmpl["lens_inner_mm"]["R"])
    return np.vstack([np.c_[L, np.zeros(len(L))], np.c_[R, np.zeros(len(R))]]), L.mean(0), R.mean(0)


def proj(P, x, f):
    R = Rotation.from_rotvec(x[:3]).as_matrix()
    X = P @ R.T + x[3:]
    z = np.maximum(X[:, 2], 1.0)
    return np.c_[f * X[:, 0] / z + 640.0, f * X[:, 1] / z + 360.0]


def fit_front(Pf, rim, x0, f):
    def res(x):
        d, _ = cKDTree(proj(Pf, x, f)).query(rim)
        return d
    x = np.asarray(x0, float)
    for fs in (15.0, 5.0, 1.5):
        x = least_squares(res, x, loss="soft_l1", f_scale=fs, diff_step=1e-3, max_nfev=80).x
    return x, res(x)


def main():
    glb, tmpl_path, mask_dir, photo_dir, out = sys.argv[1:6]
    f = float(sys.argv[6])
    nums = sys.argv[7:]
    os.makedirs(out, exist_ok=True)
    parts = pf.load_model(glb)
    Pf, cL3, cR3 = front_curves(json.load(open(tmpl_path, encoding="utf-8")))
    C_mm = float(np.linalg.norm(cL3 - cR3))
    summ = os.path.join(out, "summary.csv")
    new = not os.path.exists(summ)
    with open(summ, "a", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        if new:
            w.writerow(["photo", "f_px", "rim_points", "rim_within_2px", "rim_median_px", "iou", "iou_tol2px", "mean_edge_dist_px",
                        "mean_edge_dist_mm", "verdict", "seconds", "note"])
        for num in nums:
            t0 = time.time()
            name = [n for n in os.listdir(photo_dir) if n.startswith(num + "_") and n.endswith(".jpg")][0]
            stem = os.path.splitext(name)[0]
            masks = load_masks(os.path.join(mask_dir, stem + "_masks.png"))
            photo = cv2.imread(os.path.join(photo_dir, name))
            res = {"photo": name, "f_px": f}
            F = (masks["frame_all"] & ~masks["hand"]).astype(np.uint8)
            F = cv2.morphologyEx(F, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
            wall0 = ((masks["frame_all"] | masks["hand"]) > 0).astype(np.uint8)
            try:
                if os.environ.get("R22_OPENINGS", "v2") == "v1":
                    wall = cv2.morphologyEx(wall0, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 31)))
                    o1, o2 = openings(wall)
                    res["opening_close_px"] = 31
                else:
                    o1, o2, kd = openings2(wall0)
                    res["opening_close_px"] = kd
                for o in (o1, o2):
                    rays_inner(F, o)
            except Exception as e:
                res.update({"verdict": "fails (pose not found)", "note": f"two lens openings not found: {e}"})
                w.writerow([num, f, "", "", "", "", "", "", "", res["verdict"], round(time.time() - t0, 1), res["note"]])
                res["seconds"] = time.time() - t0
                json.dump(res, open(os.path.join(out, f"pose_{num}.json"), "w", encoding="utf-8"), indent=1, default=float)
                print(num, res["verdict"], flush=True)
                continue
            rim = np.vstack([o1["contour"], o2["contour"]])
            c1, c2 = o1["centre"], o2["centre"]
            dpx = float(np.linalg.norm(c2 - c1))
            z0 = f * C_mm / max(dpx, 10.0)
            roll = math.atan2(c2[1] - c1[1], c2[0] - c1[0])
            mid = (c1 + c2) / 2
            best = None
            for back in (False, True):
                for pitch in np.radians([-60, -30, 0, 30, 60]):
                    for yaw in np.radians([-60, -30, 0, 30, 60]):
                        # model +X along the picture's lens line; camera looks along +Z; the model's
                        # front faces +Z, so facing the camera needs a turn of 180 degrees about Y
                        base = Rotation.from_euler("y", math.pi if not back else 0.0)
                        Rr = Rotation.from_euler("z", roll if not back else roll + math.pi) * Rotation.from_euler("xy", [pitch, yaw]) * base
                        zz = z0 / max(math.cos(yaw), 0.3)
                        t = np.array([(mid[0] - 640.0) / f * zz, (mid[1] - 360.0) / f * zz, zz])
                        x0 = np.r_[Rr.as_rotvec(), t]
                        x, rr = fit_front(Pf, rim, x0, f)
                        n2 = int((rr < 2.0).sum())
                        if best is None or n2 > best[2]:
                            best = (x, rr, n2)
            x, rr, n2 = best
            # the 4 symmetric poses; choose by the whole copy against the photo's mask
            Rb = Rotation.from_rotvec(x[:3])
            ctr = Pf.mean(0)
            cands = []
            for sym in ("as found", "turned (Y 180)", "upside down (Z 180)", "both"):
                S = {"as found": Rotation.identity(), "turned (Y 180)": Rotation.from_euler("y", math.pi),
                     "upside down (Z 180)": Rotation.from_euler("z", math.pi), "both": Rotation.from_euler("yz", [math.pi, math.pi])}[sym]
                Rn = Rb * S
                # keep the front's centre where it was
                tn = x[3:] + Rb.apply(ctr) - Rn.apply(ctr)
                xn = np.r_[Rn.as_rotvec(), tn]
                rng = np.random.default_rng(int(num))
                P_fine, _ = pf.sample(parts, 5000, rng)
                ys, xs = np.nonzero(masks["frame"])
                mp = np.c_[xs, ys].astype(float)
                if len(mp) > 3000:
                    mp = mp[rng.choice(len(mp), 3000, replace=False)]
                c = pf.Cost(masks, f, P_fine, mp)
                c.trim = 1.0
                # trial 1 (01:34, build photo #2) chose arms hidden off the paper, because points
                # outside the compared region cost nothing. For this choice only: a model point that
                # falls outside the compared region and not on a hand costs a fixed 10 px.
                uv = proj(P_fine, xn, f)
                ui = np.round(uv).astype(int)
                H, W = masks["region"].shape
                inimg = (ui[:, 0] >= 0) & (ui[:, 0] < W) & (ui[:, 1] >= 0) & (ui[:, 1] < H)
                outside = ~inimg
                outside[inimg] = ~masks["region"][ui[inimg, 1], ui[inimg, 0]] & ~masks["hand"][ui[inimg, 1], ui[inimg, 0]]
                pen = 10.0 * float(outside.mean())
                # trial 2 (01:35, build photo #2): the penalty did not change the choice (the ASSUMED
                # arms point the wrong way in the copy's best match). Since trial 3 the choice uses only
                # how well each variant explains the PHOTO's frame pixels (photo -> copy distance);
                # the copy-to-photo half is kept in the record.
                d, _ = cKDTree(uv).query(mp, distance_upper_bound=pf.CAP)
                c2 = float(np.mean(np.minimum(d, pf.CAP)))
                cands.append((c2, sym, xn, c(xn) + pen))
            cands.sort(key=lambda q: q[0])
            cost, sym, xbest, _ = cands[0]
            m, sil = pf.measures(parts, masks, xbest, f)
            v = pf.verdict(m)
            ren = pf.render(parts, xbest, f, masks["region"].shape, pf.colour)
            pf.sheet(photo, masks, sil, ren, os.path.join(out, f"sheet_{num}.jpg"),
                     f"#{num} f={f:.0f} rims {n2}/{len(rim)}<2px IoU {m['iou']:.2f} IoU2px {m['iou_tol2px']:.2f} edge {m['mean_edge_dist_mm']:.2f} mm -> {v}")
            res.update({"rim_points": int(len(rim)), "rim_within_2px": n2, "rim_median_px": float(np.median(rr)),
                        "symmetric_choice": sym, "symmetric_photo_to_copy_px": {q[1]: float(q[0]) for q in cands},
                        "symmetric_full_cost_with_penalty": {q[1]: float(q[3]) for q in cands},
                        "pose_rotvec": xbest[:3].tolist(), "pose_t_mm": xbest[3:].tolist(), "measures": m, "verdict": v})
            res["seconds"] = time.time() - t0
            w.writerow([num, f, len(rim), n2, round(float(np.median(rr)), 2), round(m["iou"], 3), round(m["iou_tol2px"], 3),
                        round(m["mean_edge_dist_px"], 2), round(m["mean_edge_dist_mm"], 3), v, round(res["seconds"], 1), sym])
            fh.flush()
            json.dump(res, open(os.path.join(out, f"pose_{num}.json"), "w", encoding="utf-8"), indent=1, default=float)
            print(num, v, n2, "/", len(rim), round(res["seconds"], 1), "s", flush=True)


if __name__ == "__main__":
    main()
