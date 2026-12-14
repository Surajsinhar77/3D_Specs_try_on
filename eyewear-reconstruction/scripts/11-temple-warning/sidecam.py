"""Item 11: side photo with a pinhole (perspective) camera instead of item 10's orthographic one.

Used by build11.py. Reuses item 10's segmentation and near-temple trace (build.side_analysis,
imported unchanged) and adds:
  - a trace of the FAR temple (the second temple seen in the side photo);
  - per-column run heights of both temples;
  - the depth ratio of the two temples (far / near apparent size) from their heights and from the
    vertical size of their drops, the camera distance from that ratio and the known temple
    separation (from the front photo), and the perspective-corrected scale at each temple;
  - the ISO temple length of the near temple and an independent estimate from the far temple.
Rules and thresholds: research/11-temple-warning.md section P.2 (written before judging).
"""
import os
import sys

import cv2
import numpy as np
from scipy import ndimage

HERE = os.path.dirname(os.path.abspath(__file__))
B10 = os.path.join(os.path.dirname(HERE), "10-shop-build")
sys.path.insert(0, B10)
import build as b10  # noqa: E402  (item 10, unchanged)


def run_containing(col, v):
    rs = b10.runs_of(col)
    if not rs:
        return None
    best = min(rs, key=lambda q: 0 if q.min() <= v <= q.max() else min(abs(q.min() - v), abs(q.max() - v)))
    return best


def heights_along(m, pts):
    """Run height (px) of the run holding the trace centre, per trace point (trace in pixel coords)."""
    out = []
    for u, v in pts:
        ui = int(round(u))
        if not (0 <= ui < m.shape[1]):
            out.append(np.nan)
            continue
        r = run_containing(m[:, ui], v)
        out.append(np.nan if r is None else float(r.max() - r.min() + 1))
    return np.array(out)


def trace_far(img, m, core, near_pts, front_at_left, x0, x1, P):
    """Trace the far temple: remove the near temple's runs (along its trace, 3 px margin), then start
    at the lowest core pixel of the remaining frame pixels in the tip-side 15% of the mask's width, and
    follow the run nearest the previous centre toward the front, with item 10's stop rules."""
    h, w = m.shape
    m2 = m.copy()
    for u, v in near_pts:
        ui = int(round(u))
        if not (0 <= ui < w):
            continue
        r = run_containing(m[:, ui], v)
        if r is not None:
            m2[max(0, r.min() - 3):min(h, r.max() + 4), max(0, ui - 1):ui + 2] = 0
    Wpx = x1 - x0 + 1
    tb = max(3, int(0.15 * Wpx))
    ta, tb_ = (x1 - tb + 1, x1 + 1) if front_at_left else (x0, x0 + tb)
    n_c, lab_c, st_c, _ = cv2.connectedComponentsWithStats(m2, connectivity=8)
    if n_c <= 1:
        return None, "far temple not found (nothing left after removing the near temple)", m2
    sub = (m2[:, ta:tb_] > 0) & core[:, ta:tb_]
    # keep only components that are long (at least 10% of the mask width): a temple, not a speck
    longc = np.zeros(n_c, bool)
    longc[1:] = st_c[1:, cv2.CC_STAT_WIDTH] >= 0.10 * Wpx
    sub &= longc[lab_c[:, ta:tb_]]
    vv, uu = np.nonzero(sub)
    if len(vv) == 0:
        return None, "far temple not found (no long component at the tip end)", m2
    k = int(np.argmax(vv))
    u_start, v_start = int(uu[k] + ta), float(vv[k])
    step = 1 if not front_at_left else -1
    bw = max(3, int(P["BAND"] * Wpx))
    stop_u = (x0 + bw) if front_at_left else (x1 - bw)
    jump = 10.0
    # backward to the tip end
    back, prev, u = [], v_start, u_start - step
    while 0 <= u < w:
        rs = b10.runs_of(m2[:, u])
        if not rs:
            break
        rr = min(rs, key=lambda q: abs((q.min() + q.max()) / 2 - prev))
        c = (rr.min() + rr.max()) / 2.0
        if abs(c - prev) > jump:
            break
        back.append((u, c))
        prev = c
        u -= step
    pts = list(back[::-1])
    hs, prev, gaps, u = [], None, 0, u_start
    stop = "reached the front band"
    while (u > stop_u if front_at_left else u < stop_u):
        rs = b10.runs_of(m2[:, u])
        if rs:
            ref = v_start if prev is None else prev
            rr = min(rs, key=lambda q: abs((q.min() + q.max()) / 2 - ref))
            c = (rr.min() + rr.max()) / 2.0
            hh = rr.max() - rr.min() + 1
            if prev is not None and abs(c - prev) > jump:
                gaps += 1
            elif len(hs) > P["MIN_TRACE"] and hh > 2.5 * np.median(hs):
                stop = "run merged (front)"
                break
            else:
                pts.append((u, c))
                hs.append(hh)
                prev = c
                gaps = 0
        else:
            gaps += 1
        if gaps > 20:
            stop = "lost the temple (gap)"
            break
        u += step
    if len(pts) < P["MIN_TRACE"]:
        return None, "far temple not found (trace too short)", m2
    pts = np.array(pts, float)
    pts[:, 1] = ndimage.gaussian_filter1d(ndimage.median_filter(pts[:, 1], 5), 3.0)
    # D4: tip-end extension as item 10 does for the near temple (march along the last 15 columns'
    # direction while on frame pixels), so both tips are found the same way
    kk = min(15, len(pts) - 1)
    dvec = pts[0] - pts[kk]
    dvec = dvec / max(np.linalg.norm(dvec), 1e-6)
    q, ext = pts[0].copy(), 0
    while ext < 200:
        q2 = q + dvec
        ui, vi = int(round(q2[0])), int(round(q2[1]))
        if not (0 <= ui < w and 0 <= vi < h) or m2[vi, ui] == 0:
            break
        q, ext = q2, ext + 1
    if ext > 0:
        pts = np.vstack([q[None, :], pts])
    return pts, stop, m2


def arc(pts):
    return float(np.linalg.norm(np.diff(pts, axis=0), axis=1).sum())
