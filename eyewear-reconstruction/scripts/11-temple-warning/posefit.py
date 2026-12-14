"""Item 11: pinhole side camera fitted to the front outline (protocol P.2), and back-projection of the
temple traces onto the temple planes.

Model coordinates (item 8 / item 10): X right in the front photo (= wearer's left), Y up, Z toward the
front (front surface Z = +2.5 mm), temples toward -Z. mm.
Camera parameters p = [yaw, pitch, roll (rad), log D (mm), log f (px), cx, cy (px)].
side = +1: camera on the +X side (front at the LEFT of the side photo); side = -1: on the -X side.
"""
import math

import cv2
import numpy as np
from scipy.optimize import minimize

TRUNC = 15.0     # px, robust truncation of the edge distance (P.2)
UP = np.array([0.0, 1.0, 0.0])


def outline_points(mf, opens, s, u0, v0, z_front, n_total=600):
    """Outer outline of the front mask + both opening outlines, as 3D points (mm) at Z = z_front."""
    conts = []
    c, _ = cv2.findContours(mf.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    conts.append(max(c, key=len)[:, 0, :])
    for k in ("L", "R"):
        c, _ = cv2.findContours(opens[k].astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        conts.append(max(c, key=len)[:, 0, :])
    tot = sum(len(q) for q in conts)
    pts = []
    for q in conts:
        n = max(20, int(round(n_total * len(q) / tot)))
        idx = np.linspace(0, len(q) - 1, n).astype(int)
        pts.append(q[idx])
    uv = np.vstack(pts).astype(float)
    X = (uv[:, 0] - u0) * s
    Y = (v0 - uv[:, 1]) * s
    return np.c_[X, Y, np.full(len(X), z_front)]


def edge_dt(m):
    e = (m > 0).astype(np.uint8) - cv2.erode((m > 0).astype(np.uint8), np.ones((3, 3), np.uint8))
    return cv2.distanceTransform((e == 0).astype(np.uint8), cv2.DIST_L2, 5)


class Cam:
    def __init__(self, p, side, target):
        self.p = np.asarray(p, float)
        yaw, pitch, roll, lD, lf, cx, cy = self.p[:7]
        self.side, self.target = side, np.asarray(target, float)
        d = np.array([side * math.cos(pitch) * math.cos(yaw), math.sin(pitch), math.cos(pitch) * math.sin(yaw)])
        self.D, self.f, self.cx, self.cy, self.roll = math.exp(lD), math.exp(lf), cx, cy, roll
        self.P = self.target + self.D * d
        self.w = -d
        r = np.cross(self.w, UP)
        self.r = r / np.linalg.norm(r)
        self.up = np.cross(self.r, self.w)
        self.cr, self.sr = math.cos(roll), math.sin(roll)

    def project(self, X):
        d = X - self.P
        zc = d @ self.w
        up_ = self.f * (d @ self.r) / zc
        vp_ = -self.f * (d @ self.up) / zc
        u = self.cx + self.cr * up_ - self.sr * vp_
        v = self.cy + self.sr * up_ + self.cr * vp_
        return np.c_[u, v], zc

    def backproject_to_plane_x(self, uv, xp):
        du = uv[:, 0] - self.cx
        dv = uv[:, 1] - self.cy
        up_ = self.cr * du + self.sr * dv
        vp_ = -self.sr * du + self.cr * dv
        ray = (up_[:, None] / self.f) * self.r[None, :] - (vp_[:, None] / self.f) * self.up[None, :] + self.w[None, :]
        t = (xp - self.P[0]) / ray[:, 0]
        return self.P[None, :] + t[:, None] * ray


def cost(p, X, dt, side, target):
    cam = Cam(p, side, target)
    uv, zc = cam.project(X)
    if np.any(zc <= 1.0):
        return 1e6
    h, w = dt.shape
    u = np.clip(np.round(uv[:, 0]).astype(int), 0, w - 1)
    v = np.clip(np.round(uv[:, 1]).astype(int), 0, h - 1)
    d = dt[v, u]
    outside = (uv[:, 0] < 0) | (uv[:, 0] >= w) | (uv[:, 1] < 0) | (uv[:, 1] >= h)
    d = np.where(outside, TRUNC, np.minimum(d, TRUNC))
    return float(d.mean())


def fit(X, dt, side, p_band, u_front, v_mid, seed_p=None, maxiter=4000):
    """Grid start + Nelder-Mead. Returns (best params, cost, target)."""
    target = np.array([0.0, float(np.mean(X[:, 1])), 0.0])
    if seed_p is not None:
        res = minimize(cost, seed_p, args=(X, dt, side, target), method="Nelder-Mead",
                       options={"maxiter": maxiter, "xatol": 1e-4, "fatol": 1e-3})
        return res.x, float(res.fun), target
    best = (1e9, None)
    for D in (250.0, 400.0, 650.0, 1000.0, 1800.0, 3000.0):
        f = p_band * D
        for yaw_d in range(-40, 41, 5):
            for pitch_d in (-10, -3, 4, 11, 18, 25):
                p = [math.radians(yaw_d), math.radians(pitch_d), 0.0, math.log(D), math.log(f), 0.0, 0.0]
                cam = Cam(p, side, target)
                uv, zc = cam.project(X)
                if np.any(zc <= 1.0):
                    continue
                # image shift: the projected front's extreme column on the front side = the side mask's
                # front end; vertical centre = the near-rim band centre
                if side > 0:
                    p[5] = u_front - uv[:, 0].min()
                else:
                    p[5] = u_front - uv[:, 0].max()
                p[6] = v_mid - (uv[:, 1].min() + uv[:, 1].max()) / 2.0
                c = cost(p, X, dt, side, target)
                if c < best[0]:
                    best = (c, p)
    res = minimize(cost, best[1], args=(X, dt, side, target), method="Nelder-Mead",
                   options={"maxiter": maxiter, "xatol": 1e-4, "fatol": 1e-3})
    return res.x, float(res.fun), target


# ------------------------------------------------------------------ try 2: silhouette IoU (P.2, D2)
def outline_polys(mf, opens, s, u0, v0, z_front, step=4):
    """Ordered polygons (3D, mm): [outer, opening L, opening R]."""
    polys = []
    srcs = [mf] + [opens[k] for k in ("L", "R")]
    for src in srcs:
        c, _ = cv2.findContours(src.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        q = max(c, key=len)[:, 0, :][::step].astype(float)
        polys.append(np.c_[(q[:, 0] - u0) * s, (v0 - q[:, 1]) * s, np.full(len(q), z_front)])
    return polys


class Sil:
    """Front-zone silhouette of the side photo (temples removed), downscaled by K."""
    K = 0.25

    def __init__(self, zone_mask):
        self.full = zone_mask
        self.small = cv2.resize(zone_mask.astype(np.uint8), None, fx=self.K, fy=self.K, interpolation=cv2.INTER_AREA) > 0
        self.h, self.w = self.small.shape

    def render(self, cam, polys):
        if isinstance(polys, RingCloud):
            return polys.render(cam, self)
        img = np.zeros((self.h, self.w), np.uint8)
        pts = []
        for P in polys:
            uv, zc = cam.project(P)
            if np.any(zc <= 1.0):
                return None
            pts.append(np.round(uv * self.K * 4).astype(np.int32))
        cv2.fillPoly(img, [pts[0]], 1, shift=2)
        cv2.fillPoly(img, pts[1:], 0, shift=2)
        return img > 0

    def col_counts(self, cam, polys):
        r = self.render(cam, polys)
        if r is None:
            return None
        inter = (r & self.small).sum(0).astype(float)
        union = (r | self.small).sum(0).astype(float)
        return inter, union


class RingCloud:
    """Idea 2 try 2 (D5): the front ring (frame minus openings, front photo) as 3D points on a 0.8 mm grid,
    rendered by splatting (points -> small canvas -> dilation by the projected grid size), so the near
    rim drawn over the far opening stays filled (a filled outline minus openings cannot do that)."""
    GRID = 0.8

    def __init__(self, ring, s, u0, v0, z_front):
        stp = max(1, int(round(self.GRID / s)))
        ys, xs = np.nonzero(ring[::stp, ::stp])
        xs, ys = xs * stp, ys * stp
        self.P = np.c_[(xs - u0) * s, (ys * 0 + v0 - ys) * s, np.full(len(xs), z_front)]
        self.omega = 0.0

    def with_wrap(self, omega):
        r = RingCloud.__new__(RingCloud)
        r.P = self.P.copy()
        r.P[:, 2] = self.P[:, 2] - np.abs(self.P[:, 0]) * math.tan(omega)
        r.omega = omega
        return r

    def render(self, cam, sil):
        uv, zc = cam.project(self.P)
        if np.any(zc <= 1.0):
            return None
        k = sil.K
        u = np.round(uv[:, 0] * k).astype(int)
        v = np.round(uv[:, 1] * k).astype(int)
        ok = (u >= 0) & (u < sil.w) & (v >= 0) & (v < sil.h)
        img = np.zeros((sil.h, sil.w), np.uint8)
        img[v[ok], u[ok]] = 1
        rad = max(1, int(math.ceil(cam.f / float(np.median(zc)) * self.GRID * k * 0.75)))
        img = cv2.dilate(img, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * rad + 1, 2 * rad + 1)))
        # points outside the canvas count as false positives
        self.outside = int((~ok).sum())
        return img > 0


def wrapped(polys, omega):
    """Try 3 (D3): front wrap as a shear, Z = Z0 - |X| tan(omega) (each half bent back by omega)."""
    if isinstance(polys, RingCloud):
        return polys.with_wrap(omega)
    t = math.tan(omega)
    out = []
    for P in polys:
        Q = P.copy()
        Q[:, 2] = P[:, 2] - np.abs(P[:, 0]) * t
        out.append(Q)
    return out


def iou_cost(p, polys, sil, side, target, wcols=None):
    if len(p) > 7:
        if not (0.0 <= p[7] <= math.radians(30)):
            return 1.0
        polys = wrapped(polys, p[7])
    cc = sil.col_counts(Cam(p, side, target), polys)
    if cc is None:
        return 1.0
    inter, union = cc
    if wcols is not None:
        inter, union = inter * wcols, union * wcols
    u = union.sum()
    return 1.0 if u <= 0 else 1.0 - inter.sum() / u


def fit_iou(polys, sil, side, p_band, u_front, v_mid, seed_p=None, wcols=None, maxiter=3000):
    allp = polys.P if isinstance(polys, RingCloud) else np.vstack(polys)
    target = np.array([0.0, float(np.mean(allp[:, 1])), 0.0])
    if seed_p is not None:
        res = minimize(iou_cost, seed_p, args=(polys, sil, side, target, wcols), method="Nelder-Mead",
                       options={"maxiter": maxiter, "xatol": 1e-4, "fatol": 1e-5})
        return res.x, float(res.fun), target
    best = (2.0, None)
    for om_d in (0.0, 8.0, 16.0):
        wq = wrapped(polys, math.radians(om_d))
        wp = wq.P if isinstance(wq, RingCloud) else np.vstack(wq)
        for D in (250.0, 400.0, 650.0, 1000.0, 1800.0, 3000.0):
            f = p_band * D
            for yaw_d in range(-40, 41, 4):
                for pitch_d in range(-10, 26, 5):
                    p = [math.radians(yaw_d), math.radians(pitch_d), 0.0, math.log(D), math.log(f), 0.0, 0.0,
                         math.radians(om_d)]
                    uv, zc = Cam(p, side, target).project(wp)
                    if np.any(zc <= 1.0):
                        continue
                    p[5] = u_front - (uv[:, 0].min() if side > 0 else uv[:, 0].max())
                    p[6] = v_mid - (uv[:, 1].min() + uv[:, 1].max()) / 2.0
                    c = iou_cost(p, polys, sil, side, target)
                    if c < best[0]:
                        best = (c, p)
    res = minimize(iou_cost, best[1], args=(polys, sil, side, target, None), method="Nelder-Mead",
                   options={"maxiter": maxiter, "xatol": 1e-4, "fatol": 1e-5})
    return res.x, float(res.fun), target


# ------------------------------------------------------------------ idea 2 (D4): + mirror-twin temple tips
TIP_W = 0.01     # cost per mm of tip mismatch (JUDGEMENT, written in D4 before the run)


def tip_mismatch(cam, tips, side, xT):
    a = cam.backproject_to_plane_x(tips[0:1], side * xT)[0]
    b = cam.backproject_to_plane_x(tips[1:2], -side * xT)[0]
    return abs(a[1] - b[1]) + abs(a[2] - b[2])


def cost2(p, polys, sil, side, target, tips, xT, wcols=None):
    c = iou_cost(p, polys, sil, side, target, wcols)
    if c >= 1.0:
        return 1.0 + 1.0
    return c + TIP_W * tip_mismatch(Cam(p, side, target), tips, side, xT)


def fit2(polys, sil, side, p_band, u_front, v_mid, tips, xT, seed_p=None, wcols=None, maxiter=3000):
    allp = polys.P if isinstance(polys, RingCloud) else np.vstack(polys)
    target = np.array([0.0, float(np.mean(allp[:, 1])), 0.0])
    if seed_p is None:
        best = (9.0, None)
        for om_d in (0.0, 8.0, 16.0):
            wq = wrapped(polys, math.radians(om_d))
            wp = wq.P if isinstance(wq, RingCloud) else np.vstack(wq)
            for D in (250.0, 400.0, 650.0, 1000.0, 1800.0, 3000.0):
                f = p_band * D
                for yaw_d in range(-40, 41, 4):
                    for pitch_d in range(-10, 26, 5):
                        p = [math.radians(yaw_d), math.radians(pitch_d), 0.0, math.log(D), math.log(f), 0.0, 0.0,
                             math.radians(om_d)]
                        uv, zc = Cam(p, side, target).project(wp)
                        if np.any(zc <= 1.0):
                            continue
                        p[5] = u_front - (uv[:, 0].min() if side > 0 else uv[:, 0].max())
                        p[6] = v_mid - (uv[:, 1].min() + uv[:, 1].max()) / 2.0
                        c = cost2(p, polys, sil, side, target, tips, xT)
                        if c < best[0]:
                            best = (c, p)
        seed_p = best[1]
    res = minimize(cost2, seed_p, args=(polys, sil, side, target, tips, xT, wcols), method="Nelder-Mead",
                   options={"maxiter": maxiter, "xatol": 1e-4, "fatol": 1e-5})
    iou_part = iou_cost(res.x, polys, sil, side, target)
    tipmm = tip_mismatch(Cam(res.x, side, target), tips, side, xT)
    return res.x, float(res.fun), target, float(iou_part), float(tipmm)


def iso_length(P3, z_hinge):
    """P3: 3D trace points ordered from the tip end toward the front. ISO length from the hinge plane
    Z = z_hinge to the tip end: points behind the hinge plane, plus a straight piece in the trace's
    plane from the hinge plane to the frontmost such point."""
    q = P3[::-1]                      # front first
    keep = q[:, 2] < z_hinge - 0.5
    if keep.sum() < 5:
        return None, None
    q = q[keep]
    q = q[::max(1, len(q) // 120)]    # try 3 (D3): same subsampling as item 10's GLB path (per-column jitter)
    hinge = np.array([q[0, 0], q[0, 1], z_hinge])
    path = np.vstack([hinge, q])
    return float(np.linalg.norm(np.diff(path, axis=0), axis=1).sum()), path
