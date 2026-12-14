"""Stage 4 measuring tools: read rig video frames, find where the camera picture lies on a
screen recording, find the glasses on it, and project head points for any pose.

Coordinates: "rig" pixel coordinates have (0,0) at the top-left CORNER of the top-left pixel
(pixel centres at .5), as in the ground truth. OpenCV uses pixel centres at integers; the
conversions are done here and nowhere else.
"""
import math
import os
import sys

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from rig_tools import decode, read_meta, read_truth  # noqa: E402

PROJECT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
VIDEOS = os.path.join(PROJECT, "results", "rig", "videos")
W, H, NFRAMES, FPS = 640, 480, 1050, 30.0


# ---------------------------------------------------------------- video frames
class Y4M:
    def __init__(self, path):
        self.f = open(path, "rb")
        header = self.f.readline()
        if not header.startswith(b"YUV4MPEG2"):
            raise ValueError(f"not a y4m file: {path}")
        self.start = len(header)
        self.frame_bytes = W * H * 3 // 2
        self.f.seek(self.start)
        tag = self.f.readline()
        self.tag_len = len(tag)          # "FRAME\n"

    def read(self, n):
        self.f.seek(self.start + n * (self.tag_len + self.frame_bytes) + self.tag_len)
        buf = np.frombuffer(self.f.read(self.frame_bytes), dtype=np.uint8)
        return cv2.cvtColor(buf.reshape(H * 3 // 2, W), cv2.COLOR_YUV2BGR_I420)


class Video:
    """One rig video: frames, truth, code layout, background."""

    def __init__(self, name):
        self.name = name
        d = os.path.join(VIDEOS, name)
        self.meta = read_meta(d)
        self.layout = self.meta["code"]["layout"]
        rows = read_truth(os.path.join(d, f"{name}-truth.csv"))
        self.rows = rows
        self.y4m = Y4M(os.path.join(d, f"{name}.y4m"))
        self.background = cv2.imread(os.path.join(d, "background.png"))
        keys = ["yaw_deg", "pitch_deg", "roll_deg", "pivot_x", "pivot_y", "pivot_z", "eye_dist_px",
                "eye_r_px", "eye_r_py", "eye_l_px", "eye_l_py", "bridge_px", "bridge_py",
                "eye_r_visible", "eye_l_visible"]
        self.t = {k: np.array([r[k] for r in rows]) for k in keys}
        self.segment = [r["segment"] for r in rows]
        self.focal = self.meta["camera"]["focal_px"]
        self.landmarks = {k: np.array(v) for k, v in self.meta["landmarks_units"].items()}
        self.pivot = np.array(self.meta["pose_conventions"]["pivot_units"])

    def frame(self, n):
        return self.y4m.read(int(n) % NFRAMES)


# ---------------------------------------------------------------- mapping source -> screen
class Affine:
    """Source rig pixel -> screen rig pixel: screen = M[:, :2] @ src + M[:, 2]. A mirrored
    picture has a negative M[0, 0]."""

    def __init__(self, M):
        self.M = np.asarray(M, dtype=float)
        self.Minv = cv2.invertAffineTransform(self.M)
        self.sx = math.hypot(self.M[0, 0], self.M[1, 0])
        self.sy = math.hypot(self.M[0, 1], self.M[1, 1])
        self.scale = math.sqrt(abs(np.linalg.det(self.M[:, :2])))
        self.mirrored = np.linalg.det(self.M[:, :2]) < 0

    def __call__(self, x, y):
        return (self.M[0, 0] * x + self.M[0, 1] * y + self.M[0, 2],
                self.M[1, 0] * x + self.M[1, 1] * y + self.M[1, 2])

    def inverse(self, X, Y):
        m = self.Minv
        return m[0, 0] * X + m[0, 1] * Y + m[0, 2], m[1, 0] * X + m[1, 1] * Y + m[1, 2]

    def cv_matrix(self, shift=(0, 0)):
        """The same map for OpenCV (pixel centres at integers), screen shifted by -shift."""
        A = self.M[:, :2]
        t = A @ np.array([0.5, 0.5]) + self.M[:, 2] - 0.5 - np.array(shift, dtype=float)
        return np.hstack([A, t[:, None]])

    def to_json(self):
        return {"M": self.M.round(5).tolist(), "scale": round(self.scale, 4), "mirrored": bool(self.mirrored)}


_sift = None


def register(screen_bgr, video, min_inliers=25, source=None):
    """Find where the camera picture lies on a screenshot, from the room behind the head
    (or from `source`, a camera frame, when given). Returns (Affine or None, info). Tries
    the picture as delivered and mirrored."""
    global _sift
    if _sift is None:
        _sift = cv2.SIFT_create(nfeatures=4000)
    g_scr = cv2.cvtColor(screen_bgr, cv2.COLOR_BGR2GRAY)
    k2, d2 = _sift.detectAndCompute(g_scr, None)
    best = (None, {"inliers": 0})
    if d2 is None:
        return best
    matcher = cv2.BFMatcher(cv2.NORM_L2)
    base = video.background if source is None else source
    for mirrored in (False, True):
        bg = base[:, ::-1] if mirrored else base
        g_bg = cv2.cvtColor(np.ascontiguousarray(bg), cv2.COLOR_BGR2GRAY)
        k1, d1 = _sift.detectAndCompute(g_bg, None)
        if d1 is None:
            continue
        pairs = matcher.knnMatch(d1, d2, k=2)
        good = [m for m, n in (p for p in pairs if len(p) == 2) if m.distance < 0.75 * n.distance]
        if len(good) < min_inliers:
            continue
        src = np.float32([k1[m.queryIdx].pt for m in good])
        dst = np.float32([k2[m.trainIdx].pt for m in good])
        A, inl = cv2.estimateAffine2D(src, dst, method=cv2.RANSAC, ransacReprojThreshold=2.0, maxIters=5000, confidence=0.999)
        if A is None:
            continue
        n_in = int(inl.sum())
        if n_in > best[1]["inliers"]:
            # A works on OpenCV coordinates of the (maybe flipped) background
            A_rig = A.copy()
            # cv -> rig: screen_rig = A[:, :2] @ (src_rig - .5) + A[:, 2] + .5
            A_rig[:, 2] = A[:, 2] + 0.5 - A[:, :2] @ np.array([0.5, 0.5])
            if mirrored:  # flipped background x_f = W - x (rig coordinates)
                F = np.array([[-1.0, 0, W], [0, 1.0, 0]])
                A_rig = np.hstack([A_rig[:, :2] @ F[:, :2], (A_rig[:, :2] @ F[:, 2] + A_rig[:, 2])[:, None]])
            res = np.linalg.norm((src[inl.ravel() == 1] @ A[:, :2].T + A[:, 2]) - dst[inl.ravel() == 1], axis=1)
            best = (Affine(A_rig), {"inliers": n_in, "matches": len(good), "mirrored": mirrored,
                                    "residual_px_median": float(np.median(res))})
    if best[1]["inliers"] < min_inliers:
        return None, best[1]
    return best


def refine(screen_bgr, src_bgr, aff, iterations=100):
    """Sharpen a mapping with OpenCV's ECC image alignment between the screen and the camera
    frame that is shown on it (pixels that differ a lot, such as glasses or buttons, are left
    out). Returns (Affine, correlation)."""
    hs, ws = screen_bgr.shape[:2]
    xs, ys = zip(*[aff(x, y) for x in (0, W) for y in (0, H)])
    x0, x1 = max(0, int(min(xs)) + 2), min(ws, int(max(xs)) - 2)
    y0, y1 = max(0, int(min(ys)) + 2), min(hs, int(max(ys)) - 2)
    tmpl = cv2.cvtColor(screen_bgr[y0:y1, x0:x1], cv2.COLOR_BGR2GRAY).astype(np.float32)
    src = cv2.cvtColor(src_bgr, cv2.COLOR_BGR2GRAY).astype(np.float32)
    warped = cv2.warpAffine(src, aff.cv_matrix((x0, y0)), (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR)
    agree = (np.abs(warped - tmpl) < 30).astype(np.uint8)
    # ECC: template = the camera frame, input = the screen crop; the warp maps camera
    # pixels (cv) to screen-crop pixels (cv); the mask marks usable screen pixels
    fwd0 = aff.cv_matrix((x0, y0)).astype(np.float32)
    criteria = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, iterations, 1e-6)
    try:
        cc, fwd = cv2.findTransformECC(src, tmpl, fwd0, cv2.MOTION_AFFINE, criteria, agree, 3)
    except cv2.error as error:
        print("ECC failed:", str(error).strip().splitlines()[-1][:200])
        return aff, None
    A = fwd[:, :2].astype(float)
    t = fwd[:, 2] + np.array([x0, y0]) + 0.5 - A @ np.array([0.5, 0.5])
    return Affine(np.hstack([A, t[:, None]])), float(cc)


class CodeMapping:
    """Adapter so that rig_tools.decode can read the code through an Affine map."""

    def __init__(self, aff):
        self.aff = aff
        self.sx, self.sy = aff.sx, aff.sy

    def __call__(self, x, y):
        return self.aff(x, y)


def decode_frame(gray, aff, layout):
    n, copies = decode(gray, CodeMapping(aff), layout)
    return n, {k: v[1] for k, v in copies.items()}


# ---------------------------------------------------------------- head pose and projection
def rot_yxz(x, y, z):
    """three.js Euler order 'YXZ': R = Ry(y) @ Rx(x) @ Rz(z). Arrays of angles in radians."""
    cx, sx, cy, sy, cz, sz = np.cos(x), np.sin(x), np.cos(y), np.sin(y), np.cos(z), np.sin(z)
    one, zero = np.ones_like(x), np.zeros_like(x)
    Rx = np.stack([np.stack([one, zero, zero], -1), np.stack([zero, cx, -sx], -1), np.stack([zero, sx, cx], -1)], -2)
    Ry = np.stack([np.stack([cy, zero, sy], -1), np.stack([zero, one, zero], -1), np.stack([-sy, zero, cy], -1)], -2)
    Rz = np.stack([np.stack([cz, -sz, zero], -1), np.stack([sz, cz, zero], -1), np.stack([zero, zero, one], -1)], -2)
    return Ry @ Rx @ Rz


def pose_at(video, f):
    """Pose at (possibly fractional) frame numbers f: linear between frames, wrapping at the end."""
    f = np.asarray(f, dtype=float) % NFRAMES
    i0 = np.floor(f).astype(int)
    i1 = (i0 + 1) % NFRAMES
    a = f - i0
    out = {}
    for k in ("yaw_deg", "pitch_deg", "roll_deg", "pivot_x", "pivot_y", "pivot_z"):
        v = video.t[k]
        out[k] = v[i0] * (1 - a) + v[i1] * a
    return out


def project(video, f, points):
    """Pixel positions of head points (model units, shape (n, 3) or (3,)) at frame(s) f."""
    p = pose_at(video, f)
    D = math.pi / 180
    R = rot_yxz(-p["pitch_deg"] * D, p["yaw_deg"] * D, p["roll_deg"] * D)
    pw = np.stack([p["pivot_x"], p["pivot_y"], p["pivot_z"]], -1)
    pts = np.asarray(points, dtype=float)
    if pts.ndim == 1:
        pts = np.broadcast_to(pts, pw.shape)
    world = np.einsum("nij,nj->ni", R, pts - video.pivot) + pw
    fx = video.focal
    px = W / 2 + fx * world[:, 0] / (-world[:, 2])
    py = H / 2 - fx * world[:, 1] / (-world[:, 2])
    return np.stack([px, py], -1)


# ---------------------------------------------------------------- glasses on a screenshot
def find_glasses(screen_bgr, src_bgr, aff, row, ui_mask=None, debug=False):
    """Glasses pixels near the eyes = where the screen differs from the camera frame shown.
    Returns dict: present (bool), area (in units of S^2), lenses: list of (x, y) screen
    centroids of the two lens openings (or fewer), threshold used, roi."""
    s = aff.scale
    yaw = math.radians(row["yaw_deg"])
    S_src = row["eye_dist_px"] / max(math.cos(yaw), 0.5)     # face size ~ frontal eye distance
    S = S_src * s
    mx = (row["eye_r_px"] + row["eye_l_px"]) / 2
    my = (row["eye_r_py"] + row["eye_l_py"]) / 2
    corners = [aff(mx + dx * S_src, my + dy * S_src) for dx in (-ROI_X, ROI_X) for dy in (-ROI_Y, ROI_Y)]
    xs = [c[0] for c in corners]
    ys = [c[1] for c in corners]
    hs, ws = screen_bgr.shape[:2]
    x0, x1 = max(0, int(min(xs))), min(ws, int(max(xs)) + 1)
    y0, y1 = max(0, int(min(ys))), min(hs, int(max(ys)) + 1)
    out = {"present": False, "area": 0.0, "lenses": [], "roi": (x0, y0, x1, y1), "S": S}
    if x1 - x0 < 10 or y1 - y0 < 10:
        out["why"] = "eyes outside the shown picture"
        return out
    shown = screen_bgr[y0:y1, x0:x1]
    expected = cv2.warpAffine(src_bgr, aff.cv_matrix((x0, y0)), (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR,
                              borderMode=cv2.BORDER_REPLICATE)
    a = cv2.GaussianBlur(shown, (3, 3), 0)
    b = cv2.GaussianBlur(expected, (3, 3), 0)
    # Smooth brightness changes made by the page (a dimmed "searching" screen, colour
    # handling) are taken out: brightness ratio screen/expected, median over a window of
    # half a face size (thin glasses rims cover too little of it to move the median).
    ga = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY).astype(np.float32)
    gb = cv2.cvtColor(b, cv2.COLOR_BGR2GRAY).astype(np.float32)
    ratio = np.clip((ga + 8) / (gb + 8) * 100, 0, 255).astype(np.uint8)
    km = int(min(max(0.5 * S, 15), 99)) | 1
    gain = cv2.medianBlur(ratio, km).astype(np.float32) / 100
    gain[np.abs(gain - 1) < 0.06] = 1.0      # only clear changes (a dimmed screen), not noise
    b = np.clip(b.astype(np.float32) * gain[:, :, None], 0, 255)
    d = np.abs(a.astype(np.float32) - b).max(axis=2).astype(np.uint8)
    thr, _ = cv2.threshold(d, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    thr = float(min(max(thr, THR_MIN), THR_MAX))
    mask = (d > thr).astype(np.uint8)
    if ui_mask is not None:
        mask &= (ui_mask[y0:y1, x0:x1] == 0).astype(np.uint8)
    k = max(3, int(round(0.03 * S)) | 1)
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k)))
    n, lab, stats, _ = cv2.connectedComponentsWithStats(mask, connectivity=8)
    keep = np.zeros(n, dtype=bool)
    keep[1:] = stats[1:, cv2.CC_STAT_AREA] >= 0.002 * S * S
    mask = keep[lab].astype(np.uint8)
    area = float(mask.sum()) / (S * S)
    out.update(area=area, threshold=thr)
    if area >= PRESENT_AREA:
        ex, ey = aff(mx, my)
        lenses = lens_centres(mask, S, centre=(ex - x0 - 0.5, ey - y0 - 0.5))
        out["lenses"] = [(x + x0 + 0.5, y + y0 + 0.5) for x, y, _ in lenses]   # back to rig coordinates
        out["lens_scores"] = [round(sc, 3) for _, _, sc in lenses]
    # shown = glasses pixels near the eyes AND at least one lens opening of a plausible size
    out["present"] = area >= PRESENT_AREA and len(out["lenses"]) >= 1
    if debug:
        out["mask"] = mask
        out["diff"] = d
    return out


ROI_X, ROI_Y = 2.0, 1.3            # search area around the true eye mid-point, in units of S
#                                   (was 1.5 x 1.0 until 02:17: lagging glasses fell outside it)
THR_MIN, THR_MAX = 25.0, 60.0      # grey levels: the diff threshold is Otsu's, kept inside these
PRESENT_AREA = 0.04                # glasses pixels near the eyes, in units of S^2, to count as shown
LENS_REACH = 1.4                   # a lens opening must lie within this many S of the true eye mid-point
#  (02:47: brightness correction, opening size 0.45 S max, LENS_REACH and the pair rule added
#   after Fittingbox's dimmed "searching" screen was counted as glasses; see r6 section 4)
RAYS = 32
ANGLES = np.linspace(0, 2 * np.pi, RAYS, endpoint=False)


def _cast(mask, cx, cy, rmax, step=0.5):
    """First mask pixel along RAYS rays from (cx, cy) (OpenCV coordinates); NaN where none
    within rmax. Returns radii."""
    h, w = mask.shape
    r = np.arange(1.0, rmax, step)
    xs = cx + np.cos(ANGLES)[:, None] * r[None, :]
    ys = cy + np.sin(ANGLES)[:, None] * r[None, :]
    xi = np.clip(np.round(xs).astype(int), 0, w - 1)
    yi = np.clip(np.round(ys).astype(int), 0, h - 1)
    inside = (xs >= 0) & (xs <= w - 1) & (ys >= 0) & (ys <= h - 1)
    hit = (mask[yi, xi] > 0) & inside
    first = np.where(hit.any(axis=1), hit.argmax(axis=1), -1)
    radii = np.where(first >= 0, r[np.maximum(first, 0)], np.nan)
    return radii


def lens_centres(mask, S, max_lenses=2, centre=None):
    """Centres of the lens openings: points enclosed by glasses pixels in most directions;
    each refined by fitting an ellipse to the inner edge of the rim found along 32 rays.
    Works with gaps in the rim (where the frame crosses dark eyebrows). (x, y, score) in
    OpenCV coordinates of the mask. Plausibility: opening radius 0.08 to 0.45 S; within
    LENS_REACH S of `centre` (the true eye mid-point); two lenses 0.4 to 1.6 S apart."""
    dist = cv2.distanceTransform((mask == 0).astype(np.uint8), cv2.DIST_L2, 5)
    peaks = (dist == cv2.dilate(dist, np.ones((5, 5), np.uint8))) & (dist >= 0.08 * S) & (dist <= 0.45 * S)
    if centre is not None:
        yy, xx = np.mgrid[0:mask.shape[0], 0:mask.shape[1]]
        peaks &= np.hypot(xx - centre[0], yy - centre[1]) <= LENS_REACH * S
    ys, xs = np.nonzero(peaks)
    order = np.argsort(-dist[ys, xs])[:60]
    found = []
    for i in order:
        cx, cy = float(xs[i]), float(ys[i])
        if any(math.hypot(cx - fx, cy - fy) < 0.3 * S for fx, fy, _ in found):
            continue
        radii = _cast(mask, cx, cy, 0.9 * S)
        enclosed = float(np.mean(~np.isnan(radii)))
        if enclosed < 0.75:
            continue
        # rim fit, done twice: the second time the rays start from the first fitted centre,
        # so the result does not depend on the starting point
        ex, ey = cx, cy
        for _pass in range(2):
            fx0, fy0 = ex, ey
            radii = _cast(mask, fx0, fy0, 0.9 * S) if _pass else radii
            ok = ~np.isnan(radii)
            if ok.sum() < 8:
                break
            pts = np.stack([fx0 + np.cos(ANGLES[ok]) * radii[ok], fy0 + np.sin(ANGLES[ok]) * radii[ok]], -1).astype(np.float32)
            for _ in range(2):
                (ex, ey), (a, b), ang = cv2.fitEllipse(pts)
                if not (np.isfinite(ex) and np.isfinite(ey)) or a <= 0 or b <= 0:
                    ex, ey = fx0, fy0
                    break
                # distance of each point from the ellipse, roughly: |normalised radius - 1| * mean axis
                t = math.radians(ang)
                dx, dy = pts[:, 0] - ex, pts[:, 1] - ey
                u = (dx * math.cos(t) + dy * math.sin(t)) / (a / 2)
                v = (-dx * math.sin(t) + dy * math.cos(t)) / (b / 2)
                off = np.abs(np.sqrt(u * u + v * v) - 1) * (a + b) / 4
                keep = off < max(0.04 * S, 1.5)
                if keep.all() or keep.sum() < 8:
                    break
                pts = pts[keep]
            if math.hypot(ex - cx, ey - cy) > 0.3 * S:
                ex, ey = cx, cy
                break
        if any(math.hypot(ex - fx, ey - fy) < 0.3 * S for fx, fy, _ in found):
            continue
        found.append((float(ex), float(ey), enclosed * float(dist[int(ys[i]), int(xs[i])]) / S))
    found.sort(key=lambda f: -f[2])
    if len(found) < 2:
        return found
    # the best pair at a glasses-like distance; else the single best opening
    best = None
    for a in range(len(found)):
        for b in range(a + 1, len(found)):
            sep = math.hypot(found[a][0] - found[b][0], found[a][1] - found[b][1])
            if 0.4 * S <= sep <= 1.6 * S:
                sc = found[a][2] + found[b][2]
                if best is None or sc > best[0]:
                    best = (sc, [found[a], found[b]])
    return best[1] if best else found[:1]
