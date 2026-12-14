"""Camera set-up of r21's controlled capture (the "camera data" every method may read).

A turntable studio: the frame sits near the point TARGET (metres, world axes: +Y up, front of
the frame toward +Z, arms toward -Z, +X = wearer's left). Every camera is DIST from TARGET,
1280 x 960 pixels, vertical field FOVY degrees (about a 180 mm lens on a full-frame camera).

View sets:
  product   front (az 0, el 0), side_L (az 90, el 0), top (from above)   -- product-page style
  ring      az 0..345 step 15 at el 10 and at el 40, plus top             -- turntable capture
  heldout   V1 az 30 el 25, V2 az -120 el 20, V3 az 160 el 55, V4 az 60 el -20
            -- NEVER given to any method; used only to judge visual similarity
az = angle around +Y from +Z toward +X (az 90 = camera on the wearer's left side).

Python side uses OpenCV conventions: x right, y down, z forward; pixel centres at integers.
"""
import json
import math
import os

import numpy as np

W, H = 1280, 960
FOVY = 8.2
DIST = 1.25
TARGET = (0.0, 0.01, -0.075)


def view(name, az, el, dist=DIST, target=TARGET):
    a, e = math.radians(az), math.radians(el)
    d = np.array([math.cos(e) * math.sin(a), math.sin(e), math.cos(e) * math.cos(a)])
    pos = np.asarray(target) + dist * d
    if el > 80:
        up = [-1.0, 0.0, 0.0]          # top view: image right = -Z?  (computed, see camera_matrices)
    else:
        up = [0.0, 1.0, 0.0]
    return {"name": name, "az": az, "el": el, "pos": [float(v) for v in pos], "target": list(map(float, target)),
            "up": up, "fovy": FOVY, "w": W, "h": H}


def view_sets():
    product = [view("front", 0, 0), view("side_L", 90, 0), view("top", 0, 89.9)]
    ring = [view(f"r10_{az:03d}", az, 10) for az in range(0, 360, 15)]
    ring += [view(f"r40_{az:03d}", az, 40) for az in range(0, 360, 15)]
    ring += [view("rtop", 0, 89.9)]
    heldout = [view("V1", 30, 25), view("V2", -120, 20), view("V3", 160, 55), view("V4", 60, -20)]
    return {"product": product, "ring": ring, "heldout": heldout}


def camera_matrices(v):
    """K (3x3), R (3x3 world->camera, OpenCV), t (3,) for a view dict."""
    pos = np.asarray(v["pos"], float)
    tgt = np.asarray(v["target"], float)
    up = np.asarray(v["up"], float)
    z_gl = pos - tgt
    z_gl /= np.linalg.norm(z_gl)
    x_gl = np.cross(up, z_gl)
    x_gl /= np.linalg.norm(x_gl)
    y_gl = np.cross(z_gl, x_gl)
    R = np.stack([x_gl, -y_gl, -z_gl])
    t = -R @ pos
    f = (v["h"] / 2) / math.tan(math.radians(v["fovy"]) / 2)
    K = np.array([[f, 0, (v["w"] - 1) / 2], [0, f, (v["h"] - 1) / 2], [0, 0, 1.0]])
    return K, R, t


def project(P, v):
    K, R, t = camera_matrices(v)
    Pc = P @ R.T + t
    uv = Pc @ K.T
    return uv[:, :2] / uv[:, 2:3], Pc[:, 2]


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                       "results", "frame3d", "cameras.json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    vs = view_sets()
    rec = {}
    for k, lst in vs.items():
        rec[k] = []
        for v in lst:
            K, R, t = camera_matrices(v)
            rec[k].append({**v, "K": K.tolist(), "R": R.tolist(), "t": t.tolist()})
    with open(out, "w", encoding="utf-8") as f:
        json.dump(rec, f, indent=1)
    print(out, {k: len(v) for k, v in vs.items()}, "f_px =", rec["product"][0]["K"][0][0])
