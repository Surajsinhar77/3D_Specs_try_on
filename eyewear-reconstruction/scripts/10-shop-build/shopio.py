"""Item 10: the only door to the shop-frame data.
- photos(fid): dict view -> BGR image (front, side, three-quarter) and the folder.
- scale_input(fid, variant): the ONE listed number the build may see (F: total front width; C: A + DBL).
- listed(fid): all listed sizes (ONLY for judging, never imported by build.py).
"""
import json
import os
import re

import cv2

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
DATA = os.path.join(ROOT, "data", "shop-frames")
TRYON = os.path.dirname(ROOT)
FRAME3D = os.path.join(TRYON, "scripts", "frame3d")


def folder(fid):
    for shop in ("eyebuydirect", "zenni"):
        d = os.path.join(DATA, shop, fid)
        if os.path.isdir(d):
            return d, shop
    raise KeyError(fid)


def _sizes(fid):
    d, _ = folder(fid)
    return json.load(open(os.path.join(d, "sizes.json"), encoding="utf-8"))


def photos(fid):
    d, shop = folder(fid)
    js = _sizes(fid)
    out = {"_folder": d, "_shop": shop}
    for p in js["photos"]:
        v = p["view"]
        if v in ("front", "side", "three-quarter") and v not in out:
            out[v] = cv2.imread(os.path.join(d, p["file"]), cv2.IMREAD_COLOR)
            out["_file_" + v] = p["file"]
    return out


def _num(v):
    m = re.search(r"\d+(\.\d+)?", str(v))
    return float(m.group(0)) if m else None


def _all_listed(fid):
    js = _sizes(fid)
    src = js.get("listed_sizes_mm") or js.get("listed_sizes_as_written")
    out = {}
    for k, v in src.items():
        kl = k.lower()
        if kl.startswith("lens width"):
            out["A"] = _num(v)
        elif kl.startswith("bridge"):
            out["DBL"] = _num(v)
        elif kl.startswith("arm width") or kl.startswith("temple"):
            out["temple"] = _num(v)
        elif kl.startswith("lens height"):
            out["B"] = _num(v)
        elif kl.startswith("total width") or kl.startswith("frame width"):
            out["W"] = _num(v)
    return out


def scale_input(fid, variant):
    L = _all_listed(fid)
    if variant == "F":
        return {"W": L["W"]}
    if variant == "C":
        return {"A_plus_DBL": L["A"] + L["DBL"]}
    raise ValueError(variant)


def listed(fid):
    return _all_listed(fid)
