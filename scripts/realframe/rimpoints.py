"""r22: rim edge points on a card-plane picture (rectified, 10 px per mm), and the two-lens shape fit.

ray_points2: like card_ref.ray_points, but a ray does not stop at the first dark thing that is not
a thin line (an arm, a finger): it goes on outward and takes the first THIN dark line (0.4 to
3.0 mm wide, at least 15 grey levels darker than the light before it, light again after it).

fit_two_lenses: one lens shape S0 (from build photo #2's clean lens, picture px) placed twice on the
card plane: picture-right lens = A S0 + cR, picture-left lens = A M S0 + cL (M = left-right mirror;
see the research file for why this order fits a back view), A = any 2x2 matrix (turn, scale, and
stretch, which undoes photo #2's tilt). 8 numbers, fitted to the rim points with a robust loss
(soft L1, 0.3 mm); residual = distance to the nearest point of either lens curve.
"""
import math

import numpy as np
from scipy import ndimage
from scipy.optimize import least_squares
from scipy.spatial import cKDTree

PPM = 10.0


def ray_points2(R, c, rmin=8.0, rmax=34.0, step_deg=0.5):
    inner, outer = [], []
    rs = np.arange(rmin * PPM, rmax * PPM, 0.5)
    n2 = int(2.0 * PPM / 0.5)
    for a in np.arange(0, 360, step_deg):
        u = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
        P = c[None, :] + rs[:, None] * u[None, :]
        prof = ndimage.map_coordinates(R, [P[:, 1], P[:, 0]], order=1, mode="constant", cval=np.nan)
        if np.isnan(prof).all():
            continue
        prof = ndimage.uniform_filter1d(np.nan_to_num(prof, nan=0.0), 3)
        i = n2
        found = None
        while i < len(prof) - 4 and found is None:
            light = np.max(prof[i - n2:i])
            if light < 60 or light - prof[i] < 15:
                i += 1
                continue
            seg = light - prof[i:i + int(4.0 * PPM / 0.5)]
            k_bot = int(np.argmax(seg[: int(3.0 * PPM / 0.5)])) if len(seg) > 2 else 0
            half = 0.5 * seg[k_bot]
            pre = np.nonzero(seg[:k_bot + 1] >= half)[0]
            post = np.nonzero(seg[k_bot:] < half)[0]
            if len(pre) == 0 or len(post) == 0:
                i += max(int(1.0 * PPM / 0.5), 1)
                continue
            k_in, k_out = pre[0], k_bot + post[0]
            width_mm = (k_out - k_in) * 0.5 / PPM
            after = prof[i + k_out: i + k_out + int(1.5 * PPM / 0.5)]
            if 0.4 <= width_mm <= 3.0 and len(after) and np.max(after) >= light - half:
                j = i + k_in
                d0 = light - prof[j - 1]
                d1 = light - prof[j]
                frac = (half - d0) / (d1 - d0) if d1 != d0 else 0.0
                r_in = rs[j - 1] + 0.5 * float(np.clip(frac, 0, 1))
                found = (c + u * r_in, c + u * rs[i + k_out])
            else:
                i += max(k_out, 1)      # skip past this dark thing and keep looking
        if found is not None:
            inner.append(found[0])
            outer.append(found[1])
    return np.array(inner), np.array(outer)


def place(params, S0):
    a11, a12, a21, a22, cLx, cLy, cRx, cRy = params
    A = np.array([[a11, a12], [a21, a22]])
    M = np.diag([-1.0, 1.0])
    right = S0 @ A.T + [cRx, cRy]
    left = (S0 @ M.T) @ A.T + [cLx, cLy]
    return left, right, A


def fit_two_lenses(S0, pts, x0, f_scale=0.3, dense=720):
    # resample S0 densely by angle (closed curve)
    def res(p):
        left, right, _ = place(p, S0)
        tree = cKDTree(np.vstack([left, right]))
        d, _ = tree.query(pts)
        return d

    r = least_squares(res, x0, loss="soft_l1", f_scale=f_scale, x_scale=[0.005, 0.005, 0.005, 0.005, 1, 1, 1, 1])
    return r.x, res(r.x)


def place_sym(params, S0):
    """v6: picture-left lens = A S0 + cL; picture-right lens = its mirror image across the
    perpendicular bisector of cL-cR (the frame's own symmetry line on the card plane)."""
    a11, a12, a21, a22, cLx, cLy, cRx, cRy = params
    A = np.array([[a11, a12], [a21, a22]])
    cL, cR = np.array([cLx, cLy]), np.array([cRx, cRy])
    left = S0 @ A.T + cL
    n = (cR - cL) / max(np.linalg.norm(cR - cL), 1e-9)
    m = (cL + cR) / 2
    right = left - 2 * ((left - m) @ n)[:, None] * n[None, :]
    return left, right, A


def fit_sym(S0, pts, x0, f_scale=0.3):
    def res(p):
        left, right, _ = place_sym(p, S0)
        d, _ = cKDTree(np.vstack([left, right])).query(pts)
        return d
    r = least_squares(res, x0, loss="soft_l1", f_scale=f_scale, x_scale=[0.005, 0.005, 0.005, 0.005, 1, 1, 1, 1])
    return r.x, res(r.x)


def fit_sym_multistart(S0, pts, starts, scales=(3.0, 1.0, 0.3)):
    table, best = [], None
    for x0 in starts:
        p = np.asarray(x0, float)
        for fs in scales:
            p, rr = fit_sym(S0, pts, p, f_scale=fs)
        n05 = int((rr < 0.5).sum())
        table.append({"start": [float(v) for v in x0], "n_within_0p5mm": n05, "det": float(p[0] * p[3] - p[1] * p[2])})
        if best is None or n05 > best[2]:
            best = (p, rr, n05)
    return best[0], best[1], table


def aligned_matrix(params, phi2, flip):
    """v8: A = R(theta) F K R(-phi2): photo #2's lens line (angle phi2) is carried onto card #9's lens
    line (theta, from the two centres); F = the mirror decided from the photos (by eye, recorded);
    K = [[k1, sh], [0, k2]] = size and the stretch that undoes photo #2's tilt."""
    k1, k2, sh, cLx, cLy, cRx, cRy = params
    th = math.atan2(cRy - cLy, cRx - cLx)
    R = lambda a: np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])  # noqa: E731
    K = np.array([[k1, sh], [0.0, k2]])
    return R(th) @ np.diag(flip) @ K @ R(-phi2)


def place_aligned(params, S0, phi2, flip):
    A = aligned_matrix(params, phi2, flip)
    cL, cR = np.array(params[3:5]), np.array(params[5:7])
    right = S0 @ A.T + cR
    n = (cR - cL) / max(np.linalg.norm(cR - cL), 1e-9)
    m = (cL + cR) / 2
    left = right - 2 * ((right - m) @ n)[:, None] * n[None, :]
    return left, right, A


def fit_aligned(S0, pts, x0, phi2, flip, f_scale=0.3):
    def res(p):
        left, right, _ = place_aligned(p, S0, phi2, flip)
        d, _ = cKDTree(np.vstack([left, right])).query(pts)
        return d
    r = least_squares(res, x0, loss="soft_l1", f_scale=f_scale, x_scale=[0.005, 0.005, 0.005, 1, 1, 1, 1])
    return r.x, res(r.x)


def fit_aligned_multistart(S0, pts, starts, phi2, flip, scales=(3.0, 1.0, 0.3)):
    table, best = [], None
    for x0 in starts:
        p = np.asarray(x0, float)
        for fs in scales:
            p, rr = fit_aligned(S0, pts, p, phi2, flip, f_scale=fs)
        n05 = int((rr < 0.5).sum())
        table.append({"start": [float(v) for v in x0], "n_within_0p5mm": n05, "k1": float(p[0]), "k2": float(p[1]), "sh": float(p[2])})
        if best is None or n05 > best[2]:
            best = (p, rr, n05)
    return best[0], best[1], table


def fit_two_lenses_multistart(S0, pts, starts, scales=(3.0, 1.0, 0.3)):
    """Each start: robust fits with a shrinking loss scale (3 -> 1 -> 0.3 mm), so far-off starts
    can still slide onto the rims. Best = most points within 0.5 mm. Returns (params, residuals,
    table of all starts)."""
    table = []
    best = None
    for x0 in starts:
        p = np.asarray(x0, float)
        for fs in scales:
            p, rr = fit_two_lenses(S0, pts, p, f_scale=fs)
        n05 = int((rr < 0.5).sum())
        table.append({"start": [float(v) for v in x0], "n_within_0p5mm": n05, "median_inlier": float(np.median(rr[rr < 1.0])) if (rr < 1.0).any() else None})
        if best is None or n05 > best[2]:
            best = (p, rr, n05)
    return best[0], best[1], table


def dims(left, right):
    """A, B along / across the centre line; C; DBL (mm). left/right = curves in mm."""
    cl, crr = left.mean(0), right.mean(0)
    u = (cl - crr) / np.linalg.norm(cl - crr)
    p = np.array([-u[1], u[0]])
    ext = lambda cv, v: float((cv @ v).max() - (cv @ v).min())  # noqa: E731
    mid = lambda cv, v: float(((cv @ v).max() + (cv @ v).min()) / 2)  # noqa: E731
    A = [ext(left, u), ext(right, u)]
    B = [ext(left, p), ext(right, p)]
    C = abs(mid(left, u) - mid(right, u))       # distance between the two boxes' centres, along the lens line
    return {"A_left_img": A[0], "A_right_img": A[1], "B_left_img": B[0], "B_right_img": B[1], "A_mean": float(np.mean(A)),
            "B_mean": float(np.mean(B)), "C": C, "DBL": C - float(np.mean(A))}
