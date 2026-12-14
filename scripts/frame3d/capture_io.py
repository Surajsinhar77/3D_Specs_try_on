"""What a reconstruction method is allowed to read (protocol P.3): input photos and their clean
plates (product and ring sets only, never 'heldout', never masks), the camera data, and the
product-page facts (printed size, frame type, lens type). Nothing from results/frame3d/gt/.
"""
import json
import os

import cv2
import numpy as np

PROJECT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
R = os.path.join(PROJECT, "results", "frame3d")

# Product-page facts (what a shop page shows). J4's printed size is the stand-in written in
# results/frame3d/gt/J4/printed.json before any run (copied here by hand at 17:40).
PRODUCT = {
    "T1": {"printed": (50, 20, 140), "frame": "acetate", "lens": "clear"},
    "T2": {"printed": (51, 19, 140), "frame": "metal", "lens": "clear"},
    "T3": {"printed": (53, 18, 145), "frame": "rimless", "lens": "tinted"},
    "J1": {"printed": (52, 18, 140), "frame": "acetate", "lens": "clear"},
    "J2": {"printed": (49, 21, 145), "frame": "metal", "lens": "clear"},
    "J3": {"printed": (55, 17, 145), "frame": "rimless", "lens": "tinted"},
    "J4": {"printed": (66, 10, 158), "frame": "metal", "lens": "tinted"},
}


def cameras():
    with open(os.path.join(R, "cameras.json"), encoding="utf-8") as f:
        c = json.load(f)
    c.pop("heldout", None)        # never given to a method
    return c


def camera(name):
    for s in ("product", "ring"):
        for v in cameras()[s]:
            if v["name"] == name:
                v = dict(v)
                v["K"] = np.array(v["K"])
                v["R"] = np.array(v["R"])
                v["t"] = np.array(v["t"])
                return v
    raise KeyError(name)


def photo(fid, view, condition="clean"):
    """Returns (photo, plate) as float32 BGR 0..255."""
    s = "product" if view in ("front", "side_L", "top") else "ring"
    if condition.startswith("backlit"):            # backlit turntable capture (ring views only)
        s = "ring_backlit"
        condition = "clean" if condition == "backlit" else "degraded"
    if condition == "clean":
        d = os.path.join(R, "renders", fid, s)
        ext = ".png"
    else:
        d = os.path.join(R, "renders_degraded", fid, s)
        ext = ".jpg"
    p = cv2.imread(os.path.join(d, f"{view}_photo{ext}"), cv2.IMREAD_COLOR)
    q = cv2.imread(os.path.join(d, f"{view}_plate{ext}"), cv2.IMREAD_COLOR)
    if p is None or q is None:
        raise FileNotFoundError(f"{fid} {view} {condition}")
    return p.astype(np.float32), q.astype(np.float32)
