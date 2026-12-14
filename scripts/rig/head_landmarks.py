"""Landmarks of the head scan for the try-on rig: eye centres, nose bridge, ear rest points.

Usage (needs numpy and opencv, which `-I` hides on this PC, so run without -I):
    C:\\Python313\\python.exe head_landmarks.py

Inputs: work/downloads/leeperrysmith/LeePerrySmith.glb; the close-up renders in
results/rig/landmarks/views-2/ with their .json (pixel -> scan mapping), made by
render-views.js with jobs/views-2.json; the pixels picked by eye in jobs/eye-picks.json and
jobs/ear-picks.json.

Definitions (all in scan units; the face looks toward +z, +y is up, +x is the subject's left):
  eye corners  the two ends of each closed eye's slit, where the upper and lower lid lines
               meet. Picked BY EYE on the front close-up (jobs/eye-picks.json). Two scripted
               tracings of the slit cut the slits short and were dropped (see README).
               The 3D point is the mesh surface under the pixel (front-most hit along -z).
  eye centre   the mid-point of the two corners of that eye, in the front view, put on the
               mesh surface (the eyes are closed, so there is no pupil; this is the closed lid
               over the eye).
  bridge       the deepest point of the nose ridge between the nose tip and the brow
               (sellion), following the ridge up from the most forward point of the mesh.
  ear rest     where a glasses arm rests on the ear: the top of the ear's front attachment,
               where the free rim of the ear fades into the head. Picked BY EYE on the side
               close-ups (jobs/ear-picks.json); the 3D point is the first surface the side
               camera's ray meets. (A scripted rule that looked for the groove from above gave
               points away from the ears and was dropped.)
Writes results/rig/landmarks/landmarks.json.
"""
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from head_geometry import read_glb  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT = os.path.dirname(os.path.dirname(HERE))
MODEL = os.path.join(PROJECT, "work", "downloads", "leeperrysmith", "LeePerrySmith.glb")
OUT_DIR = os.path.join(PROJECT, "results", "rig", "landmarks")
EAR_PICKS = os.path.join(HERE, "jobs", "ear-picks.json")
EYE_PICKS = os.path.join(HERE, "jobs", "eye-picks.json")


def hits_along_axis(positions, triangles, axis, a, b):
    """Coordinates along `axis` of every hit of the line whose other two coordinates are
    (a, b), in axis order: axis 0 -> (y, z); axis 1 -> (x, z); axis 2 -> (x, y)."""
    others = [i for i in range(3) if i != axis]
    p = positions[triangles]
    u = p[:, :, others[0]]
    v = p[:, :, others[1]]
    w = p[:, :, axis]
    x0, y0 = u[:, 0], v[:, 0]
    d1x, d1y = u[:, 1] - x0, v[:, 1] - y0
    d2x, d2y = u[:, 2] - x0, v[:, 2] - y0
    det = d1x * d2y - d2x * d1y
    ok = np.abs(det) > 1e-14
    det = np.where(ok, det, 1)
    px, py = a - x0, b - y0
    l1 = (px * d2y - d2x * py) / det
    l2 = (d1x * py - px * d1y) / det
    l0 = 1 - l1 - l2
    inside = ok & (l0 >= 0) & (l1 >= 0) & (l2 >= 0)
    depth = l0 * w[:, 0] + l1 * w[:, 1] + l2 * w[:, 2]
    return np.sort(depth[inside])


def load_view(name):
    with open(os.path.join(OUT_DIR, name + ".json"), encoding="utf-8") as handle:
        return json.load(handle)


def pixel_to_plane(meta, px, py):
    size, half = meta["size"], meta["half"]
    target = np.array(meta["target"], dtype=float)
    right = np.array(meta["right"], dtype=float)
    up = np.array(meta["up"], dtype=float)
    return target + ((px + 0.5) / size * 2 - 1) * half * right + (1 - (py + 0.5) / size * 2) * half * up


def front_point(meta, px, py, positions, triangles):
    """Surface point under a pixel of a front view (camera on +z)."""
    point = pixel_to_plane(meta, px, py)
    hits = hits_along_axis(positions, triangles, 2, point[0], point[1])
    return np.array([point[0], point[1], hits.max()])


def side_point(meta, px, py, positions, triangles):
    """First surface met by a side view's ray through a pixel (camera on +x or -x)."""
    point = pixel_to_plane(meta, px, py)
    hits = hits_along_axis(positions, triangles, 0, point[1], point[2])
    x = hits.max() if meta["dir"][0] > 0 else hits.min()
    return np.array([x, point[1], point[2]])


def nose_ridge_bridge(positions, triangles, eye_y):
    """Sellion: follow the nose ridge up from the nose tip (the most forward point of the
    mesh) and take its deepest point below the brow. Rays along -z, 0.005-unit steps."""
    tip = positions[np.argmax(positions[:, 2])]
    centre = positions[triangles].mean(axis=1)
    near = (np.abs(centre[:, 0] - tip[0]) < 0.6) & (centre[:, 2] > 1.0) \
        & (centre[:, 1] > tip[1] - 0.2) & (centre[:, 1] < eye_y + 0.8)
    tris = triangles[near]
    ridge = []
    x_prev = tip[0]
    for y in np.arange(tip[1], eye_y + 0.6, 0.005):
        xs = np.arange(x_prev - 0.08, x_prev + 0.08, 0.005)
        zs = []
        for x in xs:
            hits = hits_along_axis(positions, tris, 2, x, y)
            zs.append(hits.max() if len(hits) else np.nan)
        zs = np.array(zs)
        if np.all(np.isnan(zs)):
            continue
        i = int(np.nanargmax(zs))
        x_prev = xs[i]
        ridge.append((xs[i], y, zs[i]))
    ridge = np.array(ridge)
    usable = ridge[ridge[:, 1] > tip[1] + 0.3]
    bridge = usable[np.argmin(usable[:, 2])]
    return bridge, tip, ridge


def main():
    positions, _, triangles = read_glb(MODEL)
    with open(EYE_PICKS, encoding="utf-8") as handle:
        eye_picks = json.load(handle)
    with open(EAR_PICKS, encoding="utf-8") as handle:
        ear_picks = json.load(handle)

    front = load_view(eye_picks["view"])
    corners = {key: front_point(front, *eye_picks[key], positions, triangles)
               for key in ("eye_r_outer", "eye_r_inner", "eye_l_inner", "eye_l_outer")}
    eyes = {}
    for side, (a, b) in {"eye_r": ("eye_r_outer", "eye_r_inner"),
                         "eye_l": ("eye_l_inner", "eye_l_outer")}.items():
        mid = [(eye_picks[a][0] + eye_picks[b][0]) / 2, (eye_picks[a][1] + eye_picks[b][1]) / 2]
        eyes[side] = front_point(front, *mid, positions, triangles)
    bridge, tip, ridge = nose_ridge_bridge(positions, triangles, (eyes["eye_r"][1] + eyes["eye_l"][1]) / 2)
    print(f"nose ridge: {len(ridge)} heights traced; tip {tip.round(4)}; bridge {bridge.round(4)}")
    ears = {}
    for key in ("ear_r", "ear_l"):
        pick = ear_picks[key]
        ears[key] = side_point(load_view(pick["view"]), pick["px"], pick["py"], positions, triangles)

    def dist(p, q):
        return round(float(np.linalg.norm(p - q)), 4)

    skull = positions[positions[:, 1] > 1.8]
    measures = {
        "eye_centre_distance": dist(eyes["eye_r"], eyes["eye_l"]),
        "inner_eye_corner_distance": dist(corners["eye_r_inner"], corners["eye_l_inner"]),
        "outer_eye_corner_distance": dist(corners["eye_r_outer"], corners["eye_l_outer"]),
        "ear_rest_distance": dist(ears["ear_r"], ears["ear_l"]),
        "skull_breadth_above_brows (x range of points with y > 1.8)":
            round(float(skull[:, 0].max() - skull[:, 0].min()), 4),
        "skull_length_above_brows (z range of points with y > 1.8)":
            round(float(skull[:, 2].max() - skull[:, 2].min()), 4),
        "eye_midline_x": round(float((eyes["eye_r"][0] + eyes["eye_l"][0]) / 2), 4),
        "nose_tip_x": round(float(tip[0]), 4),
    }
    result = {
        "units": "scan units (as in the .glb); the source states no real size",
        "axes": "face toward +z, +y up, +x = subject's left",
        "eye_r": eyes["eye_r"].round(5).tolist(),
        "eye_l": eyes["eye_l"].round(5).tolist(),
        "bridge": bridge.round(5).tolist(),
        "ear_r": ears["ear_r"].round(5).tolist(),
        "ear_l": ears["ear_l"].round(5).tolist(),
        "nose_tip": tip.round(5).tolist(),
        "eye_corners": {k: v.round(5).tolist() for k, v in corners.items()},
        "how": "eye corners and ear points picked by eye (jobs/eye-picks.json, jobs/ear-picks.json); "
               "eye centre = mid-point of its corners; bridge = deepest point of the nose ridge",
        "measures_in_units": measures,
    }
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "landmarks.json"), "w", encoding="utf-8") as handle:
        json.dump(result, handle, indent=2)
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
