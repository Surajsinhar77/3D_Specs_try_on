"""Item 10: measure a built GLB with r21's measure.py (unchanged, imported) and compare with the listed
sizes; draw the overlay picture (model outline read back from the GLB on the front photo; temple line on
the side photo).

Usage: python judge.py FRAME_ID VARIANT OUT_DIR
Reads OUT_DIR/FRAME_ID_VARIANT.glb and _build.json; writes _judge.json and _overlay.png.
Groove allowance (protocol P.3, JUDGEMENT, fixed before any run): 0.5 mm per side.
"""
import json
import os
import sys

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import shopio  # noqa: E402

sys.path.insert(0, shopio.FRAME3D)
import measure as M  # noqa: E402  (r21, unchanged)
from glb_io import read_glb  # noqa: E402

GROOVE = 0.5   # mm per side (JUDGEMENT, P.3)


def overlay(fid, variant, out_dir, b):
    ph = shopio.photos(fid)
    img = ph["front"].copy()
    g = read_glb(os.path.join(out_dir, f"{fid}_{variant}.glb"))
    s, u0, v0 = b["front"]["mm_per_px_front"], b["front"]["u0"], b["front"]["v_nose"]
    frame = np.zeros(img.shape[:2], np.uint8)
    lens = np.zeros(img.shape[:2], np.uint8)
    for p in g["parts"]:
        V = p["positions"] * 1000.0
        if p["node"].startswith("temple") or p["node"].startswith("hinge") or p["node"].startswith("pad"):
            continue
        uv = np.c_[V[:, 0] / s + u0, v0 - V[:, 1] / s]
        tgt = lens if p["node"].startswith("lens") else frame
        for t in p["triangles"]:
            cv2.fillConvexPoly(tgt, np.round(uv[t] * 4).astype(np.int32), 1, shift=2)
    for msk, col in ((frame, (0, 0, 255)), (lens, (0, 200, 0))):
        cs, _ = cv2.findContours(msk, cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)
        cv2.drawContours(img, cs, -1, col, max(1, img.shape[1] // 800))
    side = ph["side"].copy()
    tp = os.path.join(out_dir, f"{fid}_{variant}_trace.npy")
    if os.path.exists(tp):
        pts = np.load(tp)
        for (u, v) in pts[::3]:
            cv2.circle(side, (int(u), int(v)), max(1, side.shape[1] // 600), (0, 0, 255), -1)
        si = b["side"]
        uf = int(si["u_front"])
        cv2.line(side, (uf, 0), (uf, side.shape[0] - 1), (255, 0, 0), 1)
        cv2.line(side, (int(pts[-1, 0]), int(pts[-1, 1])), (uf, int(pts[-1, 1])), (0, 160, 255), max(1, side.shape[1] // 800))
        vt = int(si["v_top_side"])
        cv2.line(side, (0, vt), (side.shape[1] - 1, vt), (255, 0, 255), 1)
        vb = int(si["v_top_side"] + si["H_side_px"])
        cv2.line(side, (0, vb), (side.shape[1] - 1, vb), (255, 0, 255), 1)
    W = 1200
    a = cv2.resize(img, (W, int(img.shape[0] * W / img.shape[1])))
    c = cv2.resize(side, (W, int(side.shape[0] * W / side.shape[1])))
    out = os.path.join(out_dir, f"{fid}_{variant}_overlay.png")
    cv2.imwrite(out, np.vstack([a, np.full((6, W, 3), 255, np.uint8), c]))
    return out


def main(fid, variant, out_dir):
    b = json.load(open(os.path.join(out_dir, f"{fid}_{variant}_build.json"), encoding="utf-8"))
    L = shopio.listed(fid)
    parts = M.load(os.path.join(out_dir, f"{fid}_{variant}.glb"))
    d = M.dims(parts)
    res = {"id": fid, "variant": variant, "listed": L, "measure_py": M.strip(d)}
    vis = {"A": d.get("A"), "B": d.get("B"), "DBL": d.get("DBL"), "W": d.get("front_width")}
    boxed = {"A": None if vis["A"] is None else vis["A"] + 2 * GROOVE,
             "B": None if vis["B"] is None else vis["B"] + 2 * GROOVE,
             "DBL": None if vis["DBL"] is None else vis["DBL"] - 2 * GROOVE}
    temple = b.get("temple_iso_model_mm")
    tstat = b["side"].get("temple_status", "not measured")
    model = {"A_boxed": boxed["A"], "B_boxed": boxed["B"], "DBL_boxed": boxed["DBL"], "A_visible": vis["A"],
             "B_visible": vis["B"], "DBL_visible": vis["DBL"], "W": vis["W"], "temple_iso": temple if tstat == "measured" else None,
             "temple_iso_lower_bound_or_raw": temple, "temple_L15_measure_py": d.get("temple_L15")}
    if b["front"].get("front_touches_side_edge"):
        model["W"] = None          # front cut by the photo's side edge: W not measurable (P.2)
        res["W_status"] = "not measured (front cut by the photo side edge)"
    err = {}
    for k, ref in (("A_boxed", "A"), ("B_boxed", "B"), ("DBL_boxed", "DBL"), ("A_visible", "A"), ("B_visible", "B"),
                   ("DBL_visible", "DBL"), ("W", "W"), ("temple_iso", "temple")):
        err[k] = None if model[k] is None else float(model[k] - L[ref])
    judged = ["A_boxed", "DBL_boxed", "B_boxed", "temple_iso"] if variant == "F" else ["W", "B_boxed", "temple_iso"]
    res.update({"model": model, "error_mm": err, "judged": judged, "temple_status": tstat,
                "seconds_build": b["seconds"], "glb_bytes": b["glb_bytes"], "triangles": b["triangles"], "parts": b["parts"]})
    res["overlay"] = overlay(fid, variant, out_dir, b)
    with open(os.path.join(out_dir, f"{fid}_{variant}_judge.json"), "w", encoding="utf-8") as f:
        json.dump(res, f, indent=1, default=float)
    print(fid, variant, {k: (None if v is None else round(v, 2)) for k, v in err.items()}, tstat)
    return res


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3])
