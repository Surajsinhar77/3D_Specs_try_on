"""Ground-truth eyeglass frames made in code, for r21's controlled test.

THE RECONSTRUCTION METHODS MUST NOT IMPORT OR READ THIS FILE OR ITS OUTPUT FOLDER
(results/frame3d/gt/). They see only rendered pictures, the camera data and the printed size.

Usage: python gt_frames.py [ID ...]      (default: all)
Writes results/frame3d/gt/<ID>/<ID>.glb (metres; one node per labelled part) and
results/frame3d/gt/<ID>/truth.json (the parameters; for the record only).

Part labels (node names): rim_L, rim_R, lens_L, lens_R, bridge, pad_L, pad_R, hinge_L,
hinge_R, arm_L, arm_R (L = wearer's left = +X). Axes: +Y up, front faces +Z, arms to -Z.

How a frame is built (all in mm, then written in metres):
- Lens shape: a superellipse-type outline with shape modifiers, scaled so its boxing box is
  exactly A_true x B_true. Lens box centres at x = +-(A_true + DBL_true)/2.
- Full-rim acetate: rim = solid between the lens outline inset by the groove depth and the
  outline offset outward by the rim width; flat front of depth d; bridge = block; integrated
  pads = flattened ellipsoids; hinges = boxes; arms = tubes.
- Metal: rim = round wire tube around the lens; bridge = arched wire; pads on pad arms.
- Rimless: lenses only, bridge and end pieces as wire, posts into the lenses.
- Then the whole front is bent around a vertical axis (face-form wrap: z -= x^2 / (2 R)).
- Arms: from the hinge, straight back with an outward splay, then bent down; the path
  length from the hinge axis equals the TRUE temple length.
True sizes differ from the printed ones by small fixed amounts (as real frames do within
their manufacturing tolerance), written in truth.json.
"""
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import meshkit as mk  # noqa: E402
from glb_io import write_glb  # noqa: E402

PROJECT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(PROJECT, "results", "frame3d", "gt")

FRAMES = {
    # tuning frames
    "T1": dict(kind="acetate", shape="rect", printed=(50, 20, 140), true_delta=(0.2, -0.1, 0.5), B=36.0,
               rim_w=4.0, rim_w_top=5.0, depth=4.2, groove=0.05, wrap_R=320.0,
               frame_mat="acetate_brown", lens_mat="clear", arm_wh=(3.0, 4.2), splay=3.0, bend=32.0),
    "T2": dict(kind="metal", shape="oval", printed=(51, 19, 140), true_delta=(-0.2, 0.2, -0.6), B=38.0,
               wire_r=0.65, groove=0.0, wrap_R=400.0, frame_mat="metal_gold", lens_mat="clear",
               arm_wh=(1.5, 2.2), splay=2.0, bend=36.0),
    "T3": dict(kind="rimless", shape="softrect", printed=(53, 18, 145), true_delta=(0.3, 0.1, 0.4), B=35.0,
               wire_r=0.7, wrap_R=350.0, frame_mat="metal_gun", lens_mat="tint_grey",
               arm_wh=(1.5, 2.2), splay=2.5, bend=34.0, lens_thick=2.2),
    # judging frames
    "J1": dict(kind="acetate", shape="cateye", printed=(52, 18, 140), true_delta=(0.3, -0.2, 0.8), B=41.0,
               rim_w=4.5, rim_w_top=6.5, depth=5.0, groove=0.05, wrap_R=250.0,
               frame_mat="acetate_black", lens_mat="clear", arm_wh=(3.4, 4.8), splay=3.5, bend=30.0),
    "J2": dict(kind="metal", shape="round", printed=(49, 21, 145), true_delta=(-0.3, 0.3, -0.7), B=45.0,
               wire_r=0.6, groove=0.0, wrap_R=450.0, frame_mat="metal_silver", lens_mat="clear",
               arm_wh=(1.4, 2.0), splay=2.0, bend=38.0),
    "J3": dict(kind="rimless", shape="rect", printed=(55, 17, 145), true_delta=(0.2, 0.3, -0.5), B=33.0,
               wire_r=0.75, wrap_R=300.0, frame_mat="metal_gun", lens_mat="tint_brown",
               arm_wh=(1.6, 2.3), splay=2.5, bend=33.0, lens_thick=2.4),
}

MATERIALS = {
    "acetate_brown": {"name": "acetate_brown", "pbrMetallicRoughness": {"baseColorFactor": [0.25, 0.11, 0.05, 1], "metallicFactor": 0.0, "roughnessFactor": 0.3},
                      "extensions": {"KHR_materials_clearcoat": {"clearcoatFactor": 0.6, "clearcoatRoughnessFactor": 0.1}}},
    "acetate_black": {"name": "acetate_black", "pbrMetallicRoughness": {"baseColorFactor": [0.03, 0.025, 0.025, 1], "metallicFactor": 0.0, "roughnessFactor": 0.2},
                      "extensions": {"KHR_materials_clearcoat": {"clearcoatFactor": 1.0, "clearcoatRoughnessFactor": 0.05}}},
    "metal_gold": {"name": "metal_gold", "pbrMetallicRoughness": {"baseColorFactor": [0.95, 0.76, 0.42, 1], "metallicFactor": 1.0, "roughnessFactor": 0.3}},
    "metal_silver": {"name": "metal_silver", "pbrMetallicRoughness": {"baseColorFactor": [0.88, 0.88, 0.9, 1], "metallicFactor": 1.0, "roughnessFactor": 0.22}},
    "metal_gun": {"name": "metal_gun", "pbrMetallicRoughness": {"baseColorFactor": [0.42, 0.42, 0.44, 1], "metallicFactor": 1.0, "roughnessFactor": 0.3}},
    "pad_silicone": {"name": "pad_silicone", "pbrMetallicRoughness": {"baseColorFactor": [0.95, 0.95, 0.95, 1], "metallicFactor": 0.0, "roughnessFactor": 0.35},
                     "extensions": {"KHR_materials_transmission": {"transmissionFactor": 0.7}, "KHR_materials_ior": {"ior": 1.45}}},
    "clear": {"name": "lens_clear", "pbrMetallicRoughness": {"baseColorFactor": [1, 1, 1, 1], "metallicFactor": 0.0, "roughnessFactor": 0.03},
              "extensions": {"KHR_materials_transmission": {"transmissionFactor": 1.0}, "KHR_materials_ior": {"ior": 1.5},
                             "KHR_materials_volume": {"thicknessFactor": 0.002}}},
    "tint_grey": {"name": "lens_tint_grey", "pbrMetallicRoughness": {"baseColorFactor": [1, 1, 1, 1], "metallicFactor": 0.0, "roughnessFactor": 0.03},
                  "extensions": {"KHR_materials_transmission": {"transmissionFactor": 1.0}, "KHR_materials_ior": {"ior": 1.5},
                                 "KHR_materials_volume": {"thicknessFactor": 0.0022, "attenuationColor": [0.35, 0.36, 0.38], "attenuationDistance": 0.0025}}},
    "tint_brown": {"name": "lens_tint_brown", "pbrMetallicRoughness": {"baseColorFactor": [1, 1, 1, 1], "metallicFactor": 0.0, "roughnessFactor": 0.03},
                   "extensions": {"KHR_materials_transmission": {"transmissionFactor": 1.0}, "KHR_materials_ior": {"ior": 1.5},
                                  "KHR_materials_volume": {"thicknessFactor": 0.0024, "attenuationColor": [0.62, 0.42, 0.24], "attenuationDistance": 0.003}}},
}


def lens_outline(shape, A, B, n=200, temporal_sign=+1):
    """Closed CCW outline with boxing box exactly A x B, centred at (0, 0).
    temporal_sign: +1 if the temporal side is +x (left lens), -1 for the right lens."""
    th = np.linspace(0, 2 * np.pi, n, endpoint=False)
    p = {"rect": 4.5, "oval": 2.6, "round": 2.15, "cateye": 3.2, "softrect": 3.6}[shape]
    c, s = np.cos(th), np.sin(th)
    x = np.sign(c) * np.abs(c) ** (2 / p)
    y = np.sign(s) * np.abs(s) ** (2 / p)
    xt = x * temporal_sign   # +1 = temporal side
    if shape == "cateye":
        y = y + 0.28 * np.clip(xt, 0, None) ** 2 * np.clip(y, 0, None)    # lift upper-temporal corner
        y = y - 0.12 * np.clip(-xt, 0, None) * np.clip(-y, 0, None)       # narrower nasal-lower
    elif shape == "rect":
        y = y - 0.10 * np.clip(-xt, 0, None) * np.clip(-y, 0, None)
    elif shape == "oval":
        y = y - 0.06 * np.clip(-xt, 0, None) * np.clip(-y, 0, None)
    x = (x - x.min()) / (x.max() - x.min()) * A - A / 2
    y = (y - y.min()) / (y.max() - y.min()) * B - B / 2
    c2 = np.c_[x, y]
    if mk.polygon_area2(c2) < 0:
        c2 = c2[::-1]
    return c2


def wrap(V, R):
    V = V.copy()
    V[:, 2] -= V[:, 0] ** 2 / (2 * R)
    return V


def arm_path(start, length, splay_deg, bend_deg, side, straight_frac=None):
    """Path from the hinge axis point: straight back with outward splay, then an arc bending
    down, then straight; total length = length (mm)."""
    bend_len = 38.0
    straight = length - bend_len - 10.0 if straight_frac is None else length * straight_frac
    d0 = np.array([side * np.sin(np.radians(splay_deg)), 0.0, -np.cos(np.radians(splay_deg))])
    pts = [np.asarray(start, float)]
    step = 1.0
    nstr = int(round(straight / step))
    for _ in range(nstr):
        pts.append(pts[-1] + d0 * step)
    # arc: rotate direction downward by bend_deg over bend_len
    n_arc = int(round(bend_len / step))
    for k in range(1, n_arc + 1):
        a = np.radians(bend_deg) * k / n_arc
        d = np.array([d0[0], -np.sin(a), d0[2] * np.cos(a) / np.cos(0)])
        d = d / np.linalg.norm(d)
        pts.append(pts[-1] + d * step)
    rest = length - nstr * step - n_arc * step
    a = np.radians(bend_deg)
    d = np.array([d0[0], -np.sin(a), d0[2] * np.cos(a)])
    d /= np.linalg.norm(d)
    n_rest = max(1, int(round(rest / step)))
    for _ in range(n_rest):
        pts.append(pts[-1] + d * (rest / n_rest))
    return np.array(pts)


def build(fid, spec):
    A0, DBL0, TL0 = spec["printed"]
    dA, dD, dT = spec["true_delta"]
    A, DBL, TL = A0 + dA, DBL0 + dD, TL0 + dT
    B = spec["B"]
    kind = spec["kind"]
    R = spec["wrap_R"]
    cx = (A + DBL) / 2
    parts = []   # (label, V, T, material key)

    def add(label, V, T, mat):
        parts.append((label, V, T, mat))

    lens_outlines = {}
    for side, lab in ((+1, "L"), (-1, "R")):
        lo = lens_outline(spec["shape"], A, B, temporal_sign=side) + np.array([side * cx, 0.0])
        lens_outlines[lab] = lo

    if kind == "acetate":
        d = spec["depth"]
        for side, lab in ((+1, "L"), (-1, "R")):
            lo = lens_outlines[lab]
            inner = mk.offset_curve(lo, -spec["groove"])
            # rim width: larger at top
            cen = lo.mean(0)
            ang = np.arctan2(lo[:, 1] - cen[1], lo[:, 0] - cen[0])
            w = spec["rim_w"] + (spec["rim_w_top"] - spec["rim_w"]) * np.clip(np.sin(ang), 0, None)
            outer = mk.offset_curve(lo, w)
            V, T = mk.extruded_ring(inner, outer, -d, 0.0)
            add(f"rim_{lab}", wrap(V, R), T, spec["frame_mat"])
            # lens: lens outline, 2 mm, centred in the rim depth
            Vl, Tl = mk.extruded_disc(lo, lambda x, y: np.full_like(x, -d / 2 + 1.0), 2.0)
            add(f"lens_{lab}", wrap(Vl, R), Tl, spec["lens_mat"])
            # integrated pad
            pc = np.array([side * (DBL / 2 + 1.2), -B * 0.12, -d - 0.9])
            Vp, Tp = mk.ellipsoid(pc, (1.8, 6.0, 1.6), rot=mk.rot_y(side * 28))
            add(f"pad_{lab}", wrap(Vp, R), Tp, spec["frame_mat"])
        # bridge block between the rims' nasal edges, upper part
        gap_half = DBL / 2 - spec["rim_w"] + 2.5
        Vb, Tb = mk.box([0, B * 0.24, -d / 2], [2 * gap_half, 6.5, d])
        add("bridge", wrap(Vb, R), Tb, spec["frame_mat"])
        end_x = cx + A / 2 + spec["rim_w"]
        hinge_y = B * 0.22
        hinge_z = -d - 3.0
        for side, lab in ((+1, "L"), (-1, "R")):
            Vh, Th = mk.box([side * (end_x - 1.8), hinge_y, -d - 3.0], [3.6, 5.0, 6.5])
            add(f"hinge_{lab}", wrap(Vh, R), Th, spec["frame_mat"])
        arm_x = end_x - 1.8
    else:
        r = spec["wire_r"]
        for side, lab in ((+1, "L"), (-1, "R")):
            lo = lens_outlines[lab]
            if kind == "metal":
                wire = mk.offset_curve(lo, 0.25)
                path = np.c_[wire, np.full(len(wire), -1.0)]
                V, T = mk.tube(path, r, r, closed=True, segments=12)
                add(f"rim_{lab}", wrap(V, R), T, spec["frame_mat"])
                Vl, Tl = mk.extruded_disc(lo, lambda x, y: np.full_like(x, 0.0 - 1.0 + 0.9), 1.8)
                add(f"lens_{lab}", wrap(Vl, R), Tl, spec["lens_mat"])
            else:   # rimless: lens is the shape
                t = spec["lens_thick"]
                Vl, Tl = mk.extruded_disc(lo, lambda x, y: np.full_like(x, 0.0), t)
                add(f"lens_{lab}", wrap(Vl, R), Tl, spec["lens_mat"])
            # pads on pad arms
            pc = np.array([side * (DBL / 2 + 2.2), -B * 0.14, -7.5])
            Vp, Tp = mk.ellipsoid(pc, (0.9, 6.5, 3.8), rot=mk.rot_y(side * 30) @ mk.rot_x(-10))
            Vp2, Tp2 = Vp, Tp
            arm0 = np.array([side * (DBL / 2 + 0.3), B * 0.05, -1.2])
            arm1 = pc + np.array([side * 0.6, 0.5, 1.5])
            mid = (arm0 + arm1) / 2 + np.array([side * 1.5, 0.0, 0.0])
            pa = np.vstack([arm0 + (mid - arm0) * k for k in np.linspace(0, 1, 6)] +
                           [mid + (arm1 - mid) * k for k in np.linspace(0, 1, 6)[1:]])
            Va, Ta = mk.tube(pa, 0.35, 0.35, segments=8)
            V = np.vstack([Vp2, Va + 0])
            T = np.vstack([Tp2, Ta + len(Vp2)])
            add(f"pad_{lab}", wrap(V, R), T, "pad_silicone" if kind == "metal" else "pad_silicone")
        # bridge: arched wire between nasal tops
        yb = B * 0.30
        xb = DBL / 2 + (0.1 if kind == "metal" else 1.2)
        zb = -1.0 if kind == "metal" else -1.2
        s = np.linspace(-1, 1, 41)
        bp = np.c_[s * xb, yb + 2.2 * (1 - s ** 2), np.full_like(s, zb)]
        if kind == "rimless":
            # posts into the lens at both ends
            bp = np.vstack([np.array([[-xb - 1.5, yb, zb]]), bp, np.array([[xb + 1.5, yb, zb]])])
        Vb, Tb = mk.tube(bp, r, r, segments=10)
        add("bridge", wrap(Vb, R), Tb, spec["frame_mat"])
        end_x = cx + A / 2 + (r + 0.25 if kind == "metal" else 0.0)
        hinge_y = B * 0.25
        for side, lab in ((+1, "L"), (-1, "R")):
            # end piece: wire from the rim / lens edge outward then back to the hinge block
            e0 = np.array([side * (end_x - (1.0 if kind == "metal" else 2.0)), hinge_y, -1.0])
            e1 = np.array([side * (end_x + 2.0), hinge_y, -2.0])
            e2 = np.array([side * (end_x + 2.6), hinge_y, -5.0])
            ep = np.vstack([e0 + (e1 - e0) * k for k in np.linspace(0, 1, 6)] + [e1 + (e2 - e1) * k for k in np.linspace(0, 1, 6)[1:]])
            Ve, Te = mk.tube(ep, r * 1.1, r * 1.4, segments=10)
            Vh, Th = mk.box([side * (end_x + 2.6), hinge_y, -6.5], [2.4, 3.4, 4.0])
            V = np.vstack([Ve, Vh])
            T = np.vstack([Te, Th + len(Ve)])
            add(f"hinge_{lab}", wrap(V, R), T, spec["frame_mat"])
        arm_x = end_x + 2.6
        hinge_z = -6.5
    # arms: start at the hinge axis (after wrap)
    for side, lab in ((+1, "L"), (-1, "R")):
        x0 = side * arm_x
        z0 = hinge_z - x0 ** 2 / (2 * R)
        path = arm_path([x0, hinge_y, z0], TL, spec["splay"], spec["bend"], side)
        aw, ah = spec["arm_wh"]
        n = len(path)
        taper = np.ones(n)
        taper[-25:] = np.linspace(1.0, 0.8, 25)
        V, T = mk.tube(path, aw / 2 * taper, ah / 2 * taper, segments=14, up=[0, 1, 0])
        add(f"arm_{lab}", V, T, spec["frame_mat"])
    truth = {"id": fid, "kind": kind, "shape": spec["shape"], "printed_A_DBL_temple_mm": list(spec["printed"]),
             "true_A_mm": A, "true_DBL_mm": DBL, "true_temple_path_mm": TL, "B_mm": B, "spec": spec,
             "note": "for the record only; methods never read this"}
    return parts, truth


def write(fid, parts, truth):
    os.makedirs(os.path.join(OUT, fid), exist_ok=True)
    mats_used = []
    for _, _, _, m in parts:
        if m not in mats_used:
            mats_used.append(m)
    materials = [MATERIALS[m] for m in mats_used]
    exts = set()
    for m in materials:
        exts |= set(m.get("extensions", {}).keys())
    glb_parts = []
    faults = {}
    for label, V, T, m in parts:
        glb_parts.append({"name": label, "positions": V / 1000.0, "triangles": T, "material": mats_used.index(m)})
        faults[label] = mk.mesh_faults(V, T, weld_tol=1e-6)
    path = os.path.join(OUT, fid, f"{fid}.glb")
    size = write_glb(path, glb_parts, materials, exts, asset_note=f"r21 ground truth {fid}")
    truth["glb_bytes"] = size
    truth["part_faults"] = faults
    truth["triangles"] = int(sum(len(T) for _, _, T, _ in parts))
    with open(os.path.join(OUT, fid, "truth.json"), "w", encoding="utf-8") as f:
        json.dump(truth, f, indent=1, default=float)
    allv = np.vstack([V for _, V, _, _ in parts])
    print(f"{fid}: {path} {size:,} bytes, {truth['triangles']} triangles; bbox mm "
          f"{np.round(allv.min(0), 1).tolist()} .. {np.round(allv.max(0), 1).tolist()}; "
          f"non-watertight parts: {[k for k, v in faults.items() if not v['watertight']]}")


if __name__ == "__main__":
    ids = sys.argv[1:] or list(FRAMES)
    for fid in ids:
        parts, truth = build(fid, FRAMES[fid])
        write(fid, parts, truth)
