"""Small mesh-building helpers (numpy only) shared by the ground-truth generator and by the
methods' own mesh writers. Nothing here knows any frame's parameters.

Conventions: metres in files; these helpers work in whatever unit they are given.
+Y up, the frame's front faces +Z, arms go toward -Z, +X is the wearer's left.
"""
import numpy as np


def ring_strip(a, b, closed=True, flip=False):
    """Triangles joining two index rows a and b (same length)."""
    n = len(a)
    m = n if closed else n - 1
    tris = []
    for i in range(m):
        j = (i + 1) % n
        if flip:
            tris += [[a[i], b[j], b[i]], [a[i], a[j], b[j]]]
        else:
            tris += [[a[i], b[i], b[j]], [a[i], b[j], a[j]]]
    return np.array(tris, dtype=np.int64)


def polygon_area2(c):
    x, y = c[:, 0], c[:, 1]
    return 0.5 * np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y)


def offset_curve(c, d):
    """Offset a closed 2D curve (counter-clockwise) outward by d (negative = inward)."""
    if polygon_area2(c) < 0:
        c = c[::-1]
    t = np.roll(c, -1, axis=0) - np.roll(c, 1, axis=0)
    t /= np.linalg.norm(t, axis=1, keepdims=True)
    nrm = np.stack([t[:, 1], -t[:, 0]], axis=1)   # outward for CCW
    d = np.broadcast_to(np.asarray(d, dtype=float), (len(c),))
    return c + nrm * d[:, None]


def extruded_ring(inner, outer, z0, z1):
    """Closed solid between two closed 2D curves (same point count, same orientation),
    from z0 (back) to z1 (front). Returns (V, T)."""
    n = len(inner)
    V = np.vstack([np.c_[inner, np.full(n, z1)], np.c_[outer, np.full(n, z1)],
                   np.c_[inner, np.full(n, z0)], np.c_[outer, np.full(n, z0)]])
    i1, o1, i0, o0 = (np.arange(n) + k * n for k in range(4))
    T = np.vstack([ring_strip(o1, i1), ring_strip(i0, o0), ring_strip(i1, i0), ring_strip(o0, o1)])
    return V, fix_orientation(V, T)


def extruded_disc(outline, z_front_fn, thickness):
    """Closed solid from a star-shaped 2D outline; front surface z = z_front_fn(x, y), back
    surface thickness behind it. Fan-triangulated from the centroid. Returns (V, T)."""
    n = len(outline)
    cen = outline.mean(0)
    rings = []
    # 3 concentric rings + centre so the curved faces are smooth enough
    fr = [1.0, 0.66, 0.33]
    pts = [cen + (outline - cen) * f for f in fr]
    V = []
    for side in (0, 1):
        for p in pts:
            z = z_front_fn(p[:, 0], p[:, 1]) - (thickness if side else 0.0)
            V.append(np.c_[p, z])
        zc = z_front_fn(np.array([cen[0]]), np.array([cen[1]]))[0] - (thickness if side else 0.0)
        V.append(np.array([[cen[0], cen[1], zc]]))
    V = np.vstack(V)
    per = 3 * n + 1
    T = []
    for side in (0, 1):
        base = side * per
        r = [base + k * n + np.arange(n) for k in range(3)]
        c = base + 3 * n
        T.append(ring_strip(r[0], r[1]))
        T.append(ring_strip(r[1], r[2]))
        fan = np.array([[r[2][i], r[2][(i + 1) % n], c] for i in range(n)])
        T.append(fan)
    # side wall between outer rings
    T.append(ring_strip(np.arange(n), per + np.arange(n)))
    return V, fix_orientation(V, np.vstack(T))


def frames_along(path):
    """Parallel-transport frames (tangent, normal, binormal) along a 3D polyline."""
    t = np.gradient(path, axis=0)
    t /= np.linalg.norm(t, axis=1, keepdims=True)
    ref = np.array([0.0, 1.0, 0.0]) if abs(t[0, 1]) < 0.9 else np.array([1.0, 0.0, 0.0])
    n0 = ref - t[0] * np.dot(ref, t[0])
    n0 /= np.linalg.norm(n0)
    N = [n0]
    for i in range(1, len(path)):
        n = N[-1] - t[i] * np.dot(N[-1], t[i])
        n /= np.linalg.norm(n)
        N.append(n)
    N = np.array(N)
    B = np.cross(t, N)
    return t, N, B


def tube(path, rx, ry=None, closed=False, segments=16, up=None):
    """Tube along a 3D polyline with an elliptical cross-section (rx along the frame's
    'side' axis, ry along 'up'). If up is given (a 3D vector), the cross-section's ry axis is
    kept as close to it as possible (for flat arms). Open tubes get flat end caps."""
    ry = rx if ry is None else ry
    path = np.asarray(path, dtype=float)
    if up is not None:
        t = np.gradient(path, axis=0) if not closed else (np.roll(path, -1, 0) - np.roll(path, 1, 0))
        t /= np.linalg.norm(t, axis=1, keepdims=True)
        u = np.asarray(up, dtype=float)
        N = u[None, :] - t * (t @ u)[:, None]
        N /= np.linalg.norm(N, axis=1, keepdims=True)
        S = np.cross(t, N)
    else:
        if closed:
            ext = np.vstack([path[-1:], path, path[:1]])
            _, N, S = frames_along(ext)
            N, S = N[1:-1], S[1:-1]
        else:
            _, N, S = frames_along(path)
    rx = np.broadcast_to(np.asarray(rx, dtype=float), (len(path),))
    ry = np.broadcast_to(np.asarray(ry, dtype=float), (len(path),))
    ang = np.linspace(0, 2 * np.pi, segments, endpoint=False)
    V = []
    for i, p in enumerate(path):
        ring = p[None, :] + np.outer(np.cos(ang) * rx[i], S[i]) + np.outer(np.sin(ang) * ry[i], N[i])
        V.append(ring)
    V = np.vstack(V)
    T = []
    m = len(path)
    for i in range(m - 1 + (1 if closed else 0)):
        a = (i % m) * segments + np.arange(segments)
        b = ((i + 1) % m) * segments + np.arange(segments)
        T.append(ring_strip(a, b))
    if not closed:
        c0 = len(V)
        c1 = len(V) + 1
        V = np.vstack([V, path[0], path[-1]])
        a = np.arange(segments)
        b = (m - 1) * segments + np.arange(segments)
        T.append(np.array([[a[(k + 1) % segments], a[k], c0] for k in range(segments)]))
        T.append(np.array([[b[k], b[(k + 1) % segments], c1] for k in range(segments)]))
    T = np.vstack(T)
    return V, fix_orientation(V, T)


def box(center, size, rot=None):
    c = np.asarray(center, float)
    s = np.asarray(size, float) / 2
    corners = np.array([[x, y, z] for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)], float) * s
    if rot is not None:
        corners = corners @ np.asarray(rot).T
    V = corners + c
    T = np.array([[0, 1, 3], [0, 3, 2], [4, 6, 7], [4, 7, 5], [0, 4, 5], [0, 5, 1],
                  [2, 3, 7], [2, 7, 6], [0, 2, 6], [0, 6, 4], [1, 5, 7], [1, 7, 3]])
    return V, fix_orientation(V, T)


def ellipsoid(center, radii, rot=None, nu=24, nv=12):
    u = np.linspace(0, 2 * np.pi, nu, endpoint=False)
    v = np.linspace(0, np.pi, nv + 1)[1:-1]
    pts = [[0, 0, 1]]
    for vv in v:
        for uu in u:
            pts.append([np.sin(vv) * np.cos(uu), np.sin(vv) * np.sin(uu), np.cos(vv)])
    pts.append([0, 0, -1])
    P = np.array(pts) * np.asarray(radii, float)
    if rot is not None:
        P = P @ np.asarray(rot).T
    P += np.asarray(center, float)
    T = []
    for k in range(nu):
        T.append([0, 1 + k, 1 + (k + 1) % nu])
    for r in range(len(v) - 1):
        a = 1 + r * nu + np.arange(nu)
        b = 1 + (r + 1) * nu + np.arange(nu)
        T += ring_strip(a, b).tolist()
    last = len(P) - 1
    a = 1 + (len(v) - 1) * nu + np.arange(nu)
    for k in range(nu):
        T.append([a[(k + 1) % nu], a[k], last])
    return P, fix_orientation(P, np.array(T))


def rot_y(deg):
    a = np.radians(deg)
    return np.array([[np.cos(a), 0, np.sin(a)], [0, 1, 0], [-np.sin(a), 0, np.cos(a)]])


def rot_x(deg):
    a = np.radians(deg)
    return np.array([[1, 0, 0], [0, np.cos(a), -np.sin(a)], [0, np.sin(a), np.cos(a)]])


def rot_z(deg):
    a = np.radians(deg)
    return np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1]])


def signed_volume(V, T):
    v = V[T]
    return np.sum(np.einsum("ij,ij->i", v[:, 0], np.cross(v[:, 1], v[:, 2]))) / 6.0


def fix_orientation(V, T, consistent=True):
    """Make a closed mesh's triangles consistently oriented (neighbours traverse shared edges
    in opposite directions, by a walk over the triangles) and facing outward (each connected
    piece gets a positive signed volume). consistent=False: only the overall sign is checked
    (for marching-cubes output, which is already consistent)."""
    from collections import deque
    T = np.asarray(T, dtype=np.int64).copy()
    if not consistent:
        return T if signed_volume(V, T) >= 0 else T[:, ::-1]
    edge_faces = {}
    for f, (a, b, c) in enumerate(T):
        for u, v in ((a, b), (b, c), (c, a)):
            edge_faces.setdefault((min(u, v), max(u, v)), []).append(f)
    seen = np.zeros(len(T), bool)
    comp = np.full(len(T), -1)
    ncomp = 0
    for start in range(len(T)):
        if seen[start]:
            continue
        seen[start] = True
        comp[start] = ncomp
        q = deque([start])
        while q:
            f = q.popleft()
            a, b, c = T[f]
            for u, v in ((a, b), (b, c), (c, a)):
                for g in edge_faces[(min(u, v), max(u, v))]:
                    if g == f or seen[g]:
                        continue
                    ga, gb, gc = T[g]
                    if (u, v) in ((ga, gb), (gb, gc), (gc, ga)):   # same direction -> flip g
                        T[g] = T[g][::-1]
                    seen[g] = True
                    comp[g] = ncomp
                    q.append(g)
        ncomp += 1
    for k in range(ncomp):
        sel = comp == k
        if signed_volume(V, T[sel]) < 0:
            T[sel] = T[sel][:, ::-1]
    return T


def mesh_faults(V, T, weld_tol=1e-9):
    """Count boundary edges, non-manifold edges and connected pieces after welding equal points."""
    key = np.round(V / max(weld_tol, 1e-12)).astype(np.int64) if weld_tol > 0 else V
    _, inv = np.unique(key, axis=0, return_inverse=True)
    inv = inv.reshape(-1)
    t = inv[T]
    t = t[(t[:, 0] != t[:, 1]) & (t[:, 1] != t[:, 2]) & (t[:, 0] != t[:, 2])]
    e = np.vstack([t[:, [0, 1]], t[:, [1, 2]], t[:, [2, 0]]])
    e = np.sort(e, axis=1)
    _, counts = np.unique(e, axis=0, return_counts=True)
    boundary = int(np.sum(counts == 1))
    nonmanifold = int(np.sum(counts > 2))
    # pieces: connected components of the triangles' vertex graph
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    n = int(inv.max()) + 1
    ee = np.vstack([t[:, [0, 1]], t[:, [1, 2]]])
    g = coo_matrix((np.ones(len(ee)), (ee[:, 0], ee[:, 1])), shape=(n, n))
    _, lab = connected_components(g, directed=False)
    used = np.unique(t)
    pieces = len(np.unique(lab[used]))
    return {"boundary_edges": boundary, "nonmanifold_edges": nonmanifold, "pieces": pieces,
            "watertight": boundary == 0 and nonmanifold == 0}
