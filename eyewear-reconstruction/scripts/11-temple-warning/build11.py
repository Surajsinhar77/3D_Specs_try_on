"""Item 11: build a GLB from shop photos (front + side) and ONE listed number, as item 10's build.py
(imported unchanged), but with the side camera as a fitted pinhole (protocol P.2): the temple is
back-projected onto its plane, and the far temple is traced and measured as a check.

Usage: python build11.py FRAME_ID VARIANT OUT_DIR
Writes OUT_DIR/FRAME_ID_VARIANT.glb, _build.json (with side.persp), _trace.npy, _far.npy.
Frames are looked up in data/shop-frames/ (old 19, development) and data/shop-frames-fresh/ (fresh 10).
"""
import json
import math
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sidecam as sc  # noqa: E402  (puts item 10's folder on sys.path)
import posefit as pf  # noqa: E402
import shopio  # noqa: E402  (item 10)

b10 = sc.b10
FRESH = os.path.join(shopio.ROOT, "data", "shop-frames-fresh")
N_BOOT = 12
SEED = 20261214
ZONE = 0.25      # share of the side mask's width (from the front end) used for the camera fit (try 2)


def folder(fid):
    for root in (shopio.DATA, FRESH):
        for shop in ("eyebuydirect", "zenni"):
            d = os.path.join(root, shop, fid)
            if os.path.isdir(d):
                return d, shop
    raise KeyError(fid)


shopio.folder = folder          # both data roots; nothing else in shopio changes
CTX = {}
ORIG_SIDE = b10.side_analysis


def side_persp(img, H_front_mm):
    si, pts = ORIG_SIDE(img, H_front_mm)
    t0 = time.time()
    pers = {"status": "not run"}
    si["persp"] = pers
    if pts is None:
        pers["status"] = "near temple trace too short"
        return si, pts
    m, seg = b10.dark_mask(img)
    dd = seg["bg"] - img.min(axis=2).astype(float)
    core = dd >= 0.7 * float(np.median(dd[m > 0]))
    xs = np.nonzero(m.any(0))[0]
    x0, x1 = int(xs.min()), int(xs.max())
    fal = si["front_end"] == "left"
    side = 1 if fal else -1
    far, far_stop, m2 = sc.trace_far(img, m, core, pts, fal, x0, x1, b10.P)
    pers["far_trace"] = far_stop if far is None else f"found ({len(far)} columns; stop: {far_stop})"
    c = CTX
    # try 2 (D2): silhouette of the front zone with both temples removed, IoU fit
    zone = m2.copy()
    if far is not None:
        for u, v in far:
            ui = int(round(u))
            r = sc.run_containing(m2[:, ui], v)
            if r is not None:
                zone[max(0, r.min() - 3):r.max() + 4, max(0, ui - 1):ui + 2] = 0
    zw = int(ZONE * (x1 - x0 + 1))
    keep = np.zeros_like(zone)
    if fal:
        keep[:, x0:x0 + zw] = 1
    else:
        keep[:, x1 - zw + 1:x1 + 1] = 1
    # idea 2 (D4): only CORE frame pixels (soft shadows out), plus the mirror-twin tips in the cost
    zone = (zone > 0) & (keep > 0) & core
    sil = pf.Sil(zone)
    polys = pf.RingCloud(c["ring"], c["s"], c["u0"], c["v0"], b10.P["DEPTH"] / 2.0)   # D5
    X = polys.P
    p_band = si["H_side_px"] / H_front_mm
    v_mid = si["v_top_side"] + si["H_side_px"] / 2.0
    xT = c["W_mm"] / 2.0 - b10.P["TEMPLE_W"] / 2.0
    tips = None
    if far is not None:
        tips = np.array([pts[0], far[0]], float)
        params, fcost, target, iou_part, tipmm = pf.fit2(polys, sil, side, p_band, si["u_front"], v_mid, tips, xT)
    else:
        params, fcost, target = pf.fit_iou(polys, sil, side, p_band, si["u_front"], v_mid)
        iou_part, tipmm = fcost, None
    pers["fit_one_minus_iou"] = iou_part
    pers["tip_mismatch_mm"] = tipmm
    cam = pf.Cam(params, side, target)
    # idea 2 try 3 (D6): the hinge plane is NOT moved by the fitted wrap (the shear wrap is only a way to
    # place the far rim; SEEN in D5 it set the end-pieces 20-35 mm back, which is not a real frame)
    wrap_shift = 0.0
    z_h = b10.P["DEPTH"] / 2.0 - wrap_shift - b10.P["H0"]
    near3 = cam.backproject_to_plane_x(pts, side * xT)
    Ln, pathn = pf.iso_length(near3, z_h)
    Lf = None
    if far is not None:
        far3 = cam.backproject_to_plane_x(far, -side * xT)
        Lf, _ = pf.iso_length(far3, z_h)
        CTX["far_pts"] = far
    # bootstrap over the outline points (P.2 item 6)
    rng = np.random.default_rng(SEED)
    boots = []
    nb = (sil.w + 1) // 2
    for _ in range(N_BOOT):
        cnt = np.bincount(rng.integers(0, nb, nb), minlength=nb).astype(float)   # blocks of 2 small columns (8 px)
        wcols = np.repeat(cnt, 2)[:sil.w]
        if tips is not None:
            pb, cb, tb, _, _ = pf.fit2(polys, sil, side, p_band, si["u_front"], v_mid, tips, xT, seed_p=params,
                                       wcols=wcols, maxiter=800)
        else:
            pb, cb, tb = pf.fit_iou(polys, sil, side, p_band, si["u_front"], v_mid, seed_p=params, wcols=wcols, maxiter=800)
        camb = pf.Cam(pb, side, tb)
        zhb = z_h
        Lb, _ = pf.iso_length(camb.backproject_to_plane_x(pts, side * xT), zhb)
        if Lb is not None:
            boots.append(Lb)
    pers.update({
        "status": "fitted", "side": side, "params": [float(v) for v in params],
        "yaw_deg": float(np.degrees(params[0])), "pitch_deg": float(np.degrees(params[1])),
        "roll_deg": float(np.degrees(params[2])), "D_mm": float(np.exp(params[3])), "f_px": float(np.exp(params[4])),
        "fit_cost_px": fcost, "wrap_deg": float(np.degrees(params[7])) if len(params) > 7 else None, "n_outline_points": int(len(X)), "xT_mm": float(xT), "z_hinge_mm": float(z_h),
        "temple_near_iso_mm": Ln, "temple_far_iso_mm": Lf,
        "near_minus_far_mm": None if (Ln is None or Lf is None) else float(Ln - Lf),
        "boot_near": boots, "temple_U95_mm": float(1.96 * np.std(boots, ddof=1)) if len(boots) >= 3 else None,
        "ortho_temple_iso_mm_item10": si.get("temple_iso_mm"), "seconds": time.time() - t0,
    })
    CTX["cam"] = cam
    CTX["X"] = X
    if Ln is not None:
        si["temple_iso_mm"] = Ln
        si["_path_zy_from_tip"] = np.c_[near3[:, 2] - b10.P["DEPTH"] / 2.0 + wrap_shift, near3[:, 1] - c["Y_top"]]
    else:
        si["temple_status"] = "not measured (perspective: trace behind the hinge plane too short)"
        si["_path_zy_from_tip"] = None
        pts = None
    return si, pts


def run(fid, variant, out_dir):
    CTX.clear()
    ph = shopio.photos(fid)
    sc_in = shopio.scale_input(fid, variant)
    fi, ring, opens, bcols, mf = b10.front_analysis(ph["front"], sc_in, variant)
    s, u0, v0 = fi["mm_per_px_front"], fi["u0"], fi["v_nose"]
    yy = np.nonzero(mf.any(1))[0]
    CTX.update({"mf": mf, "ring": ring, "opens": opens, "s": s, "u0": u0, "v0": v0, "W_mm": fi["W_px"] * s,
                "Y_top": (v0 - yy.min()) * s})
    b10.side_analysis = side_persp
    try:
        info = b10.run(fid, variant, out_dir)
    finally:
        b10.side_analysis = ORIG_SIDE
    if "far_pts" in CTX:
        np.save(os.path.join(out_dir, f"{fid}_{variant}_far.npy"), CTX["far_pts"])
    # record the camera for the overlay
    bj = os.path.join(out_dir, f"{fid}_{variant}_build.json")
    b = json.load(open(bj, encoding="utf-8"))
    b["item11"] = {"camera_model": "pinhole fitted to the front outline (P.2)", "scale_number": list(sc_in.values())[0]}
    with open(bj, "w", encoding="utf-8") as f:
        json.dump(b, f, indent=1, default=float)
    return info


if __name__ == "__main__":
    run(sys.argv[1], sys.argv[2], sys.argv[3])
