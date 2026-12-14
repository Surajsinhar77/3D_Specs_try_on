"""Checker v9: independent re-measure of r21 judging results (geometry only).

Does NOT import scripts/frame3d/measure.py or glb_io.py. Written from r21's protocol text (P.6):
- both surfaces sampled by area (N points each, fixed seed);
- rigid fit of the reconstruction to the true model: trimmed ICP, rotation + shift only, no scaling,
  pairs at 5 mm or more ignored, 30 rounds, starting from the file's own placement;
- distances: point to surface. Two ways: (a) "sampled" = nearest point of a dense surface sample
  (as r21 describes), (b) "exact" = exact point-to-triangle distance over the triangles of the
  k nearest dense samples;
- Chamfer = mean of the two average distances (mm); H95 = 95th percentile of all distances in both
  directions; max; F-score at 0.5 and 1 mm (precision = recon points within tau of the true surface,
  recall = true points within tau of the recon surface);
- protocol change 2: true points inside ANOTHER closed (watertight) part of the true model are
  left out of the recall side. Inside test: ray parity along (almost) +z (a tiny shear breaks ties).
  Reported with and without this rule.

Usage: python remeasure_v9.py TRUE.glb RECON.glb [N] [DENSE]
"""
import json
import struct
import sys
import time

import numpy as np
from scipy.spatial import cKDTree

COMP = {5120: np.int8, 5121: np.uint8, 5122: np.int16, 5123: np.uint16, 5125: np.uint32, 5126: np.float32}
NC = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}


def node_mat(n):
    if "matrix" in n:
        return np.array(n["matrix"], float).reshape(4, 4).T
    t = np.array(n.get("translation", [0, 0, 0]), float)
    x, y, z, w = n.get("rotation", [0, 0, 0, 1])
    s = np.array(n.get("scale", [1, 1, 1]), float)
    R = np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
                  [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
                  [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])
    M = np.eye(4)
    M[:3, :3] = R @ np.diag(s)
    M[:3, 3] = t
    return M


def accessor(gj, buf, i):
    a = gj["accessors"][i]
    bv = gj["bufferViews"][a["bufferView"]]
    dt = np.dtype(COMP[a["componentType"]])
    n = NC[a["type"]]
    off = bv.get("byteOffset", 0) + a.get("byteOffset", 0)
    stride = bv.get("byteStride", 0) or dt.itemsize * n
    if stride == dt.itemsize * n:
        out = np.frombuffer(buf, dtype=dt, count=a["count"] * n, offset=off).reshape(-1, n).astype(float)
    else:
        raw = np.frombuffer(buf, dtype=np.uint8, count=stride * a["count"], offset=off).reshape(-1, stride)
        out = raw[:, :dt.itemsize * n].copy().view(dt).reshape(-1, n).astype(float)
    if a.get("normalized"):
        out = np.maximum(out / np.iinfo(dt).max, -1.0)
    return out


def read_glb(path):
    data = open(path, "rb").read()
    magic, ver, length = struct.unpack_from("<4sII", data, 0)
    assert magic == b"glTF" and ver == 2
    pos, gj, buf = 12, None, b""
    while pos < length:
        clen, ctype = struct.unpack_from("<II", data, pos)
        chunk = data[pos + 8:pos + 8 + clen]
        if ctype == 0x4E4F534A:
            gj = json.loads(chunk)
        elif ctype == 0x004E4942:
            buf = chunk
        pos += 8 + clen
    parts = []

    def visit(ni, P):
        n = gj["nodes"][ni]
        M = P @ node_mat(n)
        if "mesh" in n:
            for prim in gj["meshes"][n["mesh"]]["primitives"]:
                assert prim.get("mode", 4) == 4
                v = accessor(gj, buf, prim["attributes"]["POSITION"])
                v = v @ M[:3, :3].T + M[:3, 3]
                f = accessor(gj, buf, prim["indices"]).astype(np.int64).reshape(-1, 3) if "indices" in prim \
                    else np.arange(len(v)).reshape(-1, 3)
                parts.append((n.get("name", str(ni)), v * 1000.0, f))   # metres -> mm
        for c in n.get("children", []):
            visit(c, M)

    for ni in gj["scenes"][gj.get("scene", 0)]["nodes"]:
        visit(ni, np.eye(4))
    return parts


def merge(parts):
    V, F, lab, off = [], [], [], 0
    for i, (name, v, f) in enumerate(parts):
        V.append(v)
        F.append(f + off)
        lab.append(np.full(len(f), i))
        off += len(v)
    return np.vstack(V), np.vstack(F), np.concatenate(lab)


def sample(V, F, n, rng):
    tri = V[F]
    area = 0.5 * np.linalg.norm(np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]), axis=1)
    idx = rng.choice(len(F), size=n, p=area / area.sum())
    u, v = rng.random(n), rng.random(n)
    m = u + v > 1
    u[m], v[m] = 1 - u[m], 1 - v[m]
    t = tri[idx]
    pts = t[:, 0] + u[:, None] * (t[:, 1] - t[:, 0]) + v[:, None] * (t[:, 2] - t[:, 0])
    return pts, idx, area.sum()


def pt_tri_dist(P, A, B, C):
    """Exact distance from points P to triangles (A, B, C), all (n, 3). Ericson's method."""
    ab, ac, ap = B - A, C - A, P - A
    d1, d2 = (ab * ap).sum(1), (ac * ap).sum(1)
    bp = P - B
    d3, d4 = (ab * bp).sum(1), (ac * bp).sum(1)
    cp = P - C
    d5, d6 = (ab * cp).sum(1), (ac * cp).sum(1)
    va = d3 * d6 - d5 * d4
    vb = d5 * d2 - d1 * d6
    vc = d1 * d4 - d3 * d2
    den = va + vb + vc
    den = np.where(np.abs(den) < 1e-30, 1e-30, den)
    v = vb / den
    w = vc / den
    Q = A + ab * v[:, None] + ac * w[:, None]                      # inside face
    # regions
    c1 = (d1 <= 0) & (d2 <= 0)
    Q[c1] = A[c1]
    c2 = (d3 >= 0) & (d4 <= d3)
    Q[c2] = B[c2]
    c3 = (d6 >= 0) & (d5 <= d6)
    Q[c3] = C[c3]
    c4 = (vc <= 0) & (d1 >= 0) & (d3 <= 0) & ~c1 & ~c2 & ~c3
    t = d1[c4] / np.where(np.abs(d1[c4] - d3[c4]) < 1e-30, 1e-30, d1[c4] - d3[c4])
    Q[c4] = A[c4] + ab[c4] * t[:, None]
    c5 = (vb <= 0) & (d2 >= 0) & (d6 <= 0) & ~c1 & ~c2 & ~c3 & ~c4
    t = d2[c5] / np.where(np.abs(d2[c5] - d6[c5]) < 1e-30, 1e-30, d2[c5] - d6[c5])
    Q[c5] = A[c5] + ac[c5] * t[:, None]
    c6 = (va <= 0) & ((d4 - d3) >= 0) & ((d5 - d6) >= 0) & ~c1 & ~c2 & ~c3 & ~c4 & ~c5
    num = (d4 - d3)[c6]
    t = num / np.where(np.abs(num + (d5 - d6)[c6]) < 1e-30, 1e-30, num + (d5 - d6)[c6])
    Q[c6] = B[c6] + (C[c6] - B[c6]) * t[:, None]
    return np.linalg.norm(P - Q, axis=1)


class Surface:
    def __init__(self, V, F, dense, rng):
        self.V, self.F = V, F
        self.dpts, self.didx, self.area = sample(V, F, dense, rng)
        self.tree = cKDTree(self.dpts)

    def dist_sampled(self, P, bound=np.inf):
        d, _ = self.tree.query(P, k=1, distance_upper_bound=bound)
        return d

    def dist_exact(self, P, k=8, chunk=50000):
        out = np.empty(len(P))
        for s in range(0, len(P), chunk):
            p = P[s:s + chunk]
            _, nn = self.tree.query(p, k=k)
            tri = self.didx[nn]                       # (m, k) triangle ids
            best = np.full(len(p), np.inf)
            for j in range(k):
                f = self.F[tri[:, j]]
                d = pt_tri_dist(p, self.V[f[:, 0]], self.V[f[:, 1]], self.V[f[:, 2]])
                best = np.minimum(best, d)
            out[s:s + chunk] = best
        return out


def kabsch(src, dst):
    cs, cd = src.mean(0), dst.mean(0)
    H = (src - cs).T @ (dst - cd)
    U, S, Vt = np.linalg.svd(H)
    D = np.eye(3)
    D[2, 2] = np.sign(np.linalg.det(Vt.T @ U.T))
    R = Vt.T @ D @ U.T
    return R, cd - R @ cs


def icp(src, gt_surface, rounds=30, trim=5.0):
    R_all, t_all = np.eye(3), np.zeros(3)
    cur = src.copy()
    for _ in range(rounds):
        d, j = gt_surface.tree.query(cur, k=1, distance_upper_bound=trim)
        keep = d < trim
        if keep.sum() < 10:
            break
        R, t = kabsch(cur[keep], gt_surface.dpts[j[keep]])
        cur = cur @ R.T + t
        R_all, t_all = R @ R_all, R @ t_all + t
    return R_all, t_all


def inside_parity(P, V, F, shear=(1.3e-4, 0.7e-4)):
    """Ray parity along (almost) +z: count crossings of the ray from each point with triangles."""
    sx, sy = shear
    Vs = V.copy()
    Vs[:, 0] -= sx * Vs[:, 2]
    Vs[:, 1] -= sy * Vs[:, 2]
    Ps = P.copy()
    Ps[:, 0] -= sx * Ps[:, 2]
    Ps[:, 1] -= sy * Ps[:, 2]
    tri = Vs[F]
    lo, hi = tri.min(1), tri.max(1)
    cnt = np.zeros(len(P), dtype=np.int64)
    # keep only points inside the part's bounding box in x, y and below its top in z
    for s in range(0, len(F), 256):
        t = tri[s:s + 256]
        l, h = lo[s:s + 256], hi[s:s + 256]
        cand = np.where((Ps[:, 0] >= l[:, 0].min()) & (Ps[:, 0] <= h[:, 0].max()) &
                        (Ps[:, 1] >= l[:, 1].min()) & (Ps[:, 1] <= h[:, 1].max()) &
                        (Ps[:, 2] <= h[:, 2].max()))[0]
        if len(cand) == 0:
            continue
        p = Ps[cand]
        x, y = p[:, 0][:, None], p[:, 1][:, None]
        a, b, c = t[:, 0], t[:, 1], t[:, 2]
        # 2D barycentric
        v0x, v0y = (c[:, 0] - a[:, 0])[None], (c[:, 1] - a[:, 1])[None]
        v1x, v1y = (b[:, 0] - a[:, 0])[None], (b[:, 1] - a[:, 1])[None]
        v2x, v2y = x - a[:, 0][None], y - a[:, 1][None]
        den = v0x * v1y - v1x * v0y
        den = np.where(np.abs(den) < 1e-18, np.nan, den)
        u = (v2x * v1y - v1x * v2y) / den
        v = (v0x * v2y - v2x * v0y) / den
        hit = (u >= 0) & (v >= 0) & (u + v <= 1)
        zt = a[:, 2][None] + u * (c[:, 2] - a[:, 2])[None] + v * (b[:, 2] - a[:, 2])[None]
        hit &= zt > p[:, 2][:, None]
        cnt[cand] += hit.sum(1)
    return cnt % 2 == 1


def watertight(F):
    e = np.sort(np.vstack([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]), axis=1)
    _, c = np.unique(e, axis=0, return_counts=True)
    return bool(np.all(c == 2))


def weld(v, f, tol=1e-6):
    q = np.round(v / tol).astype(np.int64)
    _, inv = np.unique(q, axis=0, return_inverse=True)
    return inv.reshape(-1)[f]


def main():
    true_path, rec_path = sys.argv[1], sys.argv[2]
    N = int(sys.argv[3]) if len(sys.argv) > 3 else 200000
    DENSE = int(sys.argv[4]) if len(sys.argv) > 4 else 1500000
    rng = np.random.default_rng(9)
    t0 = time.time()
    gparts = read_glb(true_path)
    rparts = read_glb(rec_path)
    gV, gF, glab = merge(gparts)
    rV, rF, _ = merge(rparts)
    gS = Surface(gV, gF, DENSE, rng)
    rS = Surface(rV, rF, DENSE, rng)
    gp, gidx, _ = sample(gV, gF, N, rng)
    rp, _, _ = sample(rV, rF, N, rng)
    # hidden true points (change 2)
    hidden = np.zeros(N, bool)
    gpart_of = glab[gidx]
    closed = []
    for i, (name, v, f) in enumerate(gparts):
        if watertight(weld(v, f)):
            closed.append(i)
    for i in closed:
        name, v, f = gparts[i]
        others = np.where(gpart_of != i)[0]
        if len(others):
            hidden[others[inside_parity(gp[others], v, f)]] = True
    # rigid fit
    R, t = icp(rp, gS)
    rot_deg = np.degrees(np.arccos(np.clip((np.trace(R) - 1) / 2, -1, 1)))
    rpf = rp @ R.T + t
    rVf = rV @ R.T + t
    rSf = Surface(rVf, rF, DENSE, np.random.default_rng(10))
    res = {"true": true_path, "recon": rec_path, "N": N, "dense": DENSE,
           "true_parts": [p[0] for p in gparts], "closed_true_parts": [gparts[i][0] for i in closed],
           "hidden_share": round(float(hidden.mean()), 4),
           "fit_rotation_deg": round(float(rot_deg), 3), "fit_shift_mm": [round(float(x), 3) for x in t]}
    for mode in ("sampled", "exact"):
        if mode == "sampled":
            d_r2g = gS.dist_sampled(rpf)
            d_g2r = rSf.dist_sampled(gp)
        else:
            d_r2g = gS.dist_exact(rpf)
            d_g2r = rSf.dist_exact(gp)
        for rule, mask in (("hidden_left_out_of_recall", ~hidden), ("all_true_points", np.ones(N, bool))):
            g = d_g2r[mask]
            out = {}
            out["chamfer_mm"] = round(float((d_r2g.mean() + g.mean()) / 2), 4)
            out["chamfer_mm_all_true_in_mean"] = round(float((d_r2g.mean() + d_g2r.mean()) / 2), 4)
            allc = np.concatenate([d_r2g, g])
            out["h95_mm"] = round(float(np.percentile(allc, 95)), 4)
            out["max_mm"] = round(float(allc.max()), 4)
            for tau in (0.5, 1.0):
                P = float((d_r2g < tau).mean())
                Rc = float((g < tau).mean())
                out[f"precision_{tau}"] = round(P, 4)
                out[f"recall_{tau}"] = round(Rc, 4)
                out[f"fscore_{tau}"] = round(2 * P * Rc / (P + Rc), 4) if P + Rc > 0 else 0.0
            res[f"{mode}/{rule}"] = out
    res["seconds"] = round(time.time() - t0, 1)
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
