"""Item 5, route B (alternative): a small parametric frame fitted to the outlines of the 12 BUILD
views (r21's top judgement, never built before). CPU only: NumPy, OpenCV, SciPy (Powell).

Model (object frame, mm; +Y up, front faces +Z, +X = wearer's left, origin = bridge centre):
  front: two lens openings mirrored about x = 0, centred at (+-cx, 0). Opening edge
    r(th) = r0 + a2 cos2th + a3 cos3th + b1 sin th + b2 sin2th + b3 sin3th   (th from the temple side)
    rim band from r(th) to r(th) + w, front depth t (z from -t to 0); face form: each half turned by
    phi about the vertical axis at x = 0 (temple sides go back).
  bridge: bar between the inner rim edges, centre height yb, height hb, depth t.
  temples (each side free: one may be folded): from the hinge point (outer rim edge, height yh),
    segment 1 of length L1 with yaw (opening, outward +) and pitch, segment 2 of length L2 bent down
    by drop; cross-section th_h x th_w (shared).
Pose: "up" is known (frame stands upright, item 2): world = Rz(psi) Rx(tx) Ry(ty) (axes map) p/mm + T.
The scale (mm per render unit) is GIVEN from the truth alignment (doc P.2), as for route A.
Loss per view: mean truncated mask distance at the model's projected points + mean truncated distance
from each mask pixel to the nearest projected model point (both in px, cap 15 px).
Stages: (0) T from the least-squares meeting point of the mask-centroid rays; (1) yaw grid of 12, pose
only; (2) temple yaw grid per side {-90, -45, 0, +15} deg; (3) Powell on pose + front + temples;
(4) Powell on everything. No input set by eye. Held-out views are never read.

Usage: python route_b_parts.py NAME [SEED]
Writes results/05-routes/route_b/<NAME>/<NAME>.glb, params.json, run.json; log logs/05-route-b-<NAME>.log
"""
import json
import os
import sys
import time

import cv2
import numpy as np
from scipy.optimize import minimize

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import common as C  # noqa: E402

CAP = 15.0
NAMES = ["psi", "tx", "ty", "Tx", "Ty", "Tz",
         "cx", "r0", "a2", "a3", "b1", "b2", "b3", "w", "t", "phi", "yb", "hb", "yh",
         "yawL", "pitchL", "L1L", "dropL", "L2L", "yawR", "pitchR", "L1R", "dropR", "L2R", "th_h", "th_w"]
# generic adult starting shape (JUDGEMENT, not from the truth): A about 46, DBL about 19
DEFAULT = dict(psi=0.0, tx=0.0, ty=0.0, Tx=0.0, Ty=0.0, Tz=0.0,
               cx=32.0, r0=22.0, a2=0.0, a3=0.0, b1=0.0, b2=0.0, b3=0.0, w=4.0, t=5.0, phi=np.radians(5), yb=8.0, hb=4.0, yh=8.0,
               yawL=np.radians(5), pitchL=0.0, L1L=100.0, dropL=np.radians(30), L2L=30.0,
               yawR=np.radians(5), pitchR=0.0, L1R=100.0, dropR=np.radians(30), L2R=30.0, th_h=4.0, th_w=2.5, LhL=10.0, LhR=10.0)
# Powell works on scaled variables: x = (p - default) / step
STEP = dict(psi=0.3, tx=0.05, ty=0.05, Tx=0.01, Ty=0.01, Tz=0.01, cx=3, r0=3, a2=1.5, a3=1, b1=1.5, b2=1, b3=1, w=1, t=1.5,
            phi=0.05, yb=3, hb=1.5, yh=3, yawL=0.3, pitchL=0.1, L1L=10, dropL=0.3, L2L=8, yawR=0.3, pitchR=0.1, L1R=10, dropR=0.3,
            L2R=8, th_h=1, th_w=0.7, LhL=3, LhR=3)
NTH = 360


def rot(axis, a):
    c, s = np.cos(a), np.sin(a)
    if axis == "x":
        return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
    if axis == "y":
        return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])


def edge_r(p, th):
    return (p["r0"] + p["a2"] * np.cos(2 * th) + p["a3"] * np.cos(3 * th) + p["b1"] * np.sin(th)
            + p["b2"] * np.sin(2 * th) + p["b3"] * np.sin(3 * th))


def lens_xy(p, side, th, extra):
    """Points of one side's rim curve at radius r(th) + extra. side = +1 left (x > 0), -1 right."""
    r = np.maximum(edge_r(p, th), 3.0) + extra
    return np.c_[side * (p["cx"] + r * np.cos(th)), r * np.sin(th)]


def face_form(P, side, p):
    R = rot("y", -side * p["phi"])
    return P @ R.T


def temple_path(p, side):
    k = "L" if side > 0 else "R"
    th0 = 0.0
    h = lens_xy(p, side, np.array([th0]), max(p["w"], 0.5))[0]
    start = np.array([h[0], p["yh"], -p["t"] / 2])
    start = face_form(start[None], side, p)[0]
    lug = None
    if MODE["v"] == "v3":       # try 3: a hinge lug goes straight back before the temple turns
        lug = start + np.array([0.0, 0.0, -max(p["Lh" + k], 0.5)])
        start, first = lug, start
    yaw, pitch = p["yaw" + k], p["pitch" + k]
    # direction: -Z turned outward by yaw (about Y) and down by pitch
    d1 = np.array([side * np.sin(yaw) * np.cos(pitch), -np.sin(pitch), -np.cos(yaw) * np.cos(pitch)])
    mid = start + max(p["L1" + k], 5) * d1
    dr = np.radians(0) + p["drop" + k]
    d2 = np.array([d1[0] * np.cos(dr), d1[1] * np.cos(dr) - np.sin(dr), d1[2] * np.cos(dr)])
    d2 /= np.linalg.norm(d2)
    end = mid + max(p["L2" + k], 1) * d2
    if lug is not None:
        return np.vstack([first, start, mid, end])
    return np.vstack([start, mid, end])


def frame_points(p, dense=1.0):
    pts = []
    nth = int(NTH * dense)
    th = np.linspace(0, 2 * np.pi, nth, endpoint=False)
    w, t = max(p["w"], 0.5), max(p["t"], 0.5)
    for side in (1, -1):
        for s in np.linspace(0, w, 4):
            xy = lens_xy(p, side, th, s)
            for z in np.linspace(-t, 0, 3):
                pts.append(face_form(np.c_[xy, np.full(len(xy), z)], side, p))
    # bridge
    xl = lens_xy(p, 1, np.array([np.pi]), 0)[0][0]
    xs = np.linspace(-xl, xl, max(int(abs(2 * xl) * 2 * dense), 4))
    for yy in np.linspace(p["yb"] - p["hb"] / 2, p["yb"] + p["hb"] / 2, 3):
        for z in np.linspace(-t, 0, 3):
            pts.append(np.c_[xs, np.full(len(xs), yy), np.full(len(xs), z)])
    # temples
    for side in (1, -1):
        path = temple_path(p, side)
        for a, b in zip(range(len(path) - 1), range(1, len(path))):
            n = max(int(np.linalg.norm(path[b] - path[a]) * 2.5 * dense), 4)
            u = np.linspace(0, 1, n)[:, None]
            line = path[a] + u * (path[b] - path[a])
            for dy in (-p["th_h"] / 2, 0, p["th_h"] / 2):
                for dx in (-p["th_w"] / 2, p["th_w"] / 2):
                    pts.append(line + np.array([dx, dy, 0]))
    return np.vstack(pts)


AXES = np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]], float)   # object (x, y, z) -> Blender: y up = Blender Z, z front = Blender X


def to_world(P_mm, p, mm):
    R = rot("z", p["psi"]) @ rot("x", p["tx"]) @ rot("y", p["ty"])
    return (P_mm @ AXES.T) @ R.T / mm + np.array([p["Tx"], p["Ty"], p["Tz"]])


class Fitter:
    def __init__(self, mm):
        self.mm = mm
        self.cams = C.cameras()
        self.views = []
        for i in C.BUILD:
            m = C.mask(i)
            dt = np.minimum(cv2.distanceTransform((~m).astype(np.uint8), cv2.DIST_L2, 3), CAP)
            ys, xs = np.nonzero(m)
            self.views.append((self.cams[i], dt, xs, ys))
        self.nev = 0

    def loss_p(self, p, dense=1.0):
        self.nev += 1
        X = to_world(frame_points(p, dense), p, self.mm)
        tot = 0.0
        for cam, dt, xs, ys in self.views:
            uv, z = C.project(X, cam)
            ui = np.round(uv).astype(int)
            ok = (ui[:, 0] >= 0) & (ui[:, 0] < 512) & (ui[:, 1] >= 0) & (ui[:, 1] < 512) & (z > 0)
            a = np.where(ok, dt[np.clip(ui[:, 1], 0, 511), np.clip(ui[:, 0], 0, 511)], CAP).mean()
            img = np.ones((512, 512), np.uint8)
            img[ui[ok, 1], ui[ok, 0]] = 0
            dp = np.minimum(cv2.distanceTransform(img, cv2.DIST_L2, 3), CAP)
            b = dp[ys, xs].mean()
            tot += a + b
        return float(tot / len(self.views))


def centroid_rays_point(cams):
    A = np.zeros((3, 3))
    b = np.zeros(3)
    for i in C.BUILD:
        m = C.mask(i)
        ys, xs = np.nonzero(m)
        u, v = xs.mean(), ys.mean()
        cam = cams[i]
        d = cam["R"].T @ np.linalg.solve(cam["K"], np.array([u, v, 1.0]))
        d /= np.linalg.norm(d)
        P = np.eye(3) - np.outer(d, d)
        A += P
        b += P @ cam["center"]
    return np.linalg.solve(A, b)


# try 2 (v2) only: physical ranges for a real frame (JUDGEMENT, typical frames, not from the truth)
BOUNDS_V2 = dict(th_w=(1.5, 6.0), th_h=(2.0, 8.0), w=(1.5, 8.0), t=(2.0, 8.0), r0=(12.0, 30.0), hb=(1.5, 8.0),
                 L1L=(40.0, 130.0), L1R=(40.0, 130.0), L2L=(5.0, 50.0), L2R=(5.0, 50.0),
                 LhL=(0.5, 25.0), LhR=(0.5, 25.0))
MODE = {"v": "v1", "temple_box": {}}


def clip(q):
    if MODE["v"] in ("v2", "v3"):
        for k, (lo, hi) in BOUNDS_V2.items():
            q[k] = float(np.clip(q[k], lo, hi))
        for k, (lo, hi) in MODE["temple_box"].items():
            q[k] = float(np.clip(q[k], lo, hi))
    return q


def optimise(F, p, keys, maxfev, dense=1.0):
    x0 = np.zeros(len(keys))

    def unpack(x):
        q = dict(p)
        for k, xi in zip(keys, x):
            q[k] = p[k] + xi * STEP[k]
        return clip(q)

    res = minimize(lambda x: F.loss_p(unpack(x), dense), x0, method="Powell",
                   options={"maxfev": maxfev, "xtol": 1e-3, "ftol": 1e-4})
    return unpack(res.x), float(res.fun)


def tri_mesh_rim(p, side, nth=128):
    th = np.linspace(0, 2 * np.pi, nth, endpoint=False)
    w, t = max(p["w"], 0.5), max(p["t"], 0.5)
    ring = []
    for s, z in ((0, 0), (w, 0), (w, -t), (0, -t)):   # inner-front, outer-front, outer-back, inner-back
        xy = lens_xy(p, side, th, s)
        ring.append(face_form(np.c_[xy, np.full(nth, z)], side, p))
    V = np.vstack(ring)
    T = []
    for k in range(4):
        a, b = k, (k + 1) % 4
        for j in range(nth):
            j2 = (j + 1) % nth
            i00, i01, i10, i11 = a * nth + j, a * nth + j2, b * nth + j, b * nth + j2
            T += [[i00, i10, i11], [i00, i11, i01]]
    T = np.array(T)
    if side < 0:
        T = T[:, ::-1]
    return V, T


def box_sweep(path, hw, hh):
    """Rectangular bar along a polyline (corners offset in x and y)."""
    V = []
    for q in path:
        for dx, dy in ((-hw, -hh), (hw, -hh), (hw, hh), (-hw, hh)):
            V.append(q + np.array([dx, dy, 0]))
    V = np.array(V)
    T = []
    for s in range(len(path) - 1):
        for k in range(4):
            a, b = s * 4 + k, s * 4 + (k + 1) % 4
            c, d = a + 4, b + 4
            T += [[a, b, d], [a, d, c]]
    n = len(path) - 1
    T += [[0, 2, 1], [0, 3, 2], [n * 4, n * 4 + 1, n * 4 + 2], [n * 4, n * 4 + 2, n * 4 + 3]]
    return V, np.array(T)


def build_mesh(p):
    parts = []
    for side, nm in ((1, "rim_L"), (-1, "rim_R")):
        parts.append((nm, *tri_mesh_rim(p, side)))
    xl = lens_xy(p, 1, np.array([np.pi]), 0)[0][0] + 0.5
    t = max(p["t"], 0.5)
    parts.append(("bridge", *box_sweep(np.array([[-xl, p["yb"], -t / 2], [xl, p["yb"], -t / 2]]), 0.0001, p["hb"] / 2)))
    # bridge as a box: sweep along x needs offsets in y and z, so build it directly
    xb = np.array([-xl, xl])
    yb0, yb1 = p["yb"] - p["hb"] / 2, p["yb"] + p["hb"] / 2
    Vb = np.array([[x, y, z] for x in xb for y in (yb0, yb1) for z in (-t, 0)])
    Tb = np.array([[0, 1, 3], [0, 3, 2], [4, 6, 7], [4, 7, 5], [0, 4, 5], [0, 5, 1], [2, 3, 7], [2, 7, 6], [0, 2, 6], [0, 6, 4], [1, 5, 7], [1, 7, 3]])
    parts[-1] = ("bridge", Vb, Tb)
    for side, nm in ((1, "temple_L"), (-1, "temple_R")):
        parts.append((nm, *box_sweep(temple_path(p, side), p["th_w"] / 2, p["th_h"] / 2)))
    return parts


def main(name, seed=0):
    out_dir = os.path.join(C.RES, "route_b", name)
    os.makedirs(out_dir, exist_ok=True)
    LOG = os.path.join(C.ROOT, "logs", f"05-route-b-{name}.log")
    t0 = time.time()
    C.log(LOG, f"start route B {name} (mode {MODE['v']}): part model fitted to outlines, build views {C.BUILD}")
    mm = C.alignment()["mm_per_render_unit_renders"]
    F = Fitter(mm)
    p = dict(DEFAULT)
    T0 = centroid_rays_point(F.cams)
    p["Tx"], p["Ty"], p["Tz"] = T0
    C.log(LOG, f"stage 0: centroid-ray point {T0.tolist()}")
    best = None
    for k in range(12):
        q = dict(p)
        q["psi"] = k * np.pi / 6
        q, l = optimise(F, q, ["psi", "Tx", "Ty", "Tz"], 150, dense=0.5)
        C.log(LOG, f"stage 1 yaw start {k * 30:3d} deg -> psi {np.degrees(q['psi']) % 360:.1f}, loss {l:.3f}")
        if best is None or l < best[1]:
            best = (q, l)
    p = best[0]
    if MODE["v"] == "v1":
        for k in ("L", "R"):
            cand = []
            for yaw in (-90, -45, 0, 15):
                q = dict(p)
                q["yaw" + k] = np.radians(yaw)
                cand.append((F.loss_p(q, 0.5), yaw, q))
            cand.sort(key=lambda c: c[0])
            p = cand[0][2]
            C.log(LOG, f"stage 2 temple {k}: best start yaw {cand[0][1]} deg (losses {[round(c[0], 3) for c in cand]})")
    else:
        # try 2: front first (pose + front shape, temples kept), then an exhaustive grid per temple
        # (yaw -100..+30, pitch -10..+45, 5 deg steps), other temple fixed, 2 rounds; then each temple's
        # yaw and pitch stay within +-10 deg of its grid result (no drift to a shared compromise)
        p = clip(p)
        p, lf = optimise(F, p, ["psi", "tx", "ty", "Tx", "Ty", "Tz", "cx", "r0", "w", "t", "phi"], 800, dense=0.5)
        C.log(LOG, f"stage 2a front first: loss {lf:.3f}")
        for rnd in range(2):
            for k in ("L", "R"):
                bestk = None
                for yaw in range(-100, 31, 5):
                    for pitch in range(-10, 46, 5):
                        q = dict(p)
                        q["yaw" + k], q["pitch" + k] = np.radians(yaw), np.radians(pitch)
                        lk = F.loss_p(q, 0.5)
                        if bestk is None or lk < bestk[0]:
                            bestk = (lk, yaw, pitch, q)
                p = bestk[3]
                C.log(LOG, f"stage 2b round {rnd} temple {k}: yaw {bestk[1]} pitch {bestk[2]} loss {bestk[0]:.3f}")
        for k in ("L", "R"):
            for a in ("yaw", "pitch"):
                MODE["temple_box"][a + k] = (p[a + k] - np.radians(10), p[a + k] + np.radians(10))
    keys3 = ["psi", "tx", "ty", "Tx", "Ty", "Tz", "cx", "r0", "w", "t", "phi", "yb", "yh",
             "yawL", "pitchL", "L1L", "yawR", "pitchR", "L1R"] + (["LhL", "LhR"] if MODE["v"] == "v3" else [])
    p, l3 = optimise(F, p, keys3, 2500, dense=0.5)
    C.log(LOG, f"stage 3 loss {l3:.3f} (evals so far {F.nev})")
    p, l4 = optimise(F, p, NAMES + (["LhL", "LhR"] if MODE["v"] == "v3" else []), 6000, dense=1.0)
    C.log(LOG, f"stage 4 loss {l4:.3f} (evals so far {F.nev})")
    t_fit = time.time() - t0
    parts = build_mesh(p)
    mats = [{"name": "frame", "pbrMetallicRoughness": {"baseColorFactor": [0.55, 0.45, 0.75, 1], "metallicFactor": 0.0, "roughnessFactor": 0.6}}]
    gl = []
    for nm, V, T in parts:
        Vr = to_world(V, p, mm)
        gl.append({"name": nm, "positions": C.render_to_project_m(Vr), "triangles": T, "material": 0})
    path = os.path.join(out_dir, f"{name}.glb")
    size = C.write_glb(path, gl, mats, asset_note="item 5 route B: part model fitted to outlines, project axes, metres")
    secs = time.time() - t0
    mem = C.peak_mem_mb()
    pr = {k: float(v) for k, v in p.items()}
    pr_readable = dict(pr)
    for k in ("psi", "tx", "ty", "phi", "yawL", "pitchL", "dropL", "yawR", "pitchR", "dropR"):
        pr_readable[k + "_deg"] = float(np.degrees(pr[k]))
    with open(os.path.join(out_dir, "params.json"), "w", encoding="utf-8") as f:
        json.dump(pr_readable, f, indent=1)
    run = {"name": name, "mode": MODE["v"], "seconds_fit": t_fit, "seconds_total": secs, "evals": F.nev, "loss_stage3": l3, "loss_stage4": l4,
           "glb": path, "glb_bytes": size, "triangles": int(sum(len(T) for _, _, T in parts)), "peak_memory": mem}
    with open(os.path.join(out_dir, "run.json"), "w", encoding="utf-8") as f:
        json.dump(run, f, indent=1, default=float)
    C.log(LOG, f"end route B {name}: {secs:.1f} s, {size:,} bytes, {run['triangles']} triangles, peak {mem}")


if __name__ == "__main__":
    MODE["v"] = os.environ.get("ROUTE_B_MODE", "v1")
    main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 0)
