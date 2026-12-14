"""Compare M1's estimated materials with the true materials (subtopic 4).
- Lens: true transmission per colour channel through the lens = attenuationColor ^ (thickness /
  attenuationDistance) (KHR_materials_volume, Beer's law as the spec defines it); clear lenses = 1.
  M1's estimate = its lens_transmission_rgb.
- Frame: true baseColorFactor (linear) and metallic; M1's estimate = its frame material.
Usage: python material_check.py   -> writes results/frame3d/materials_m1.json and prints lines
"""
import json
import os

import numpy as np

PROJECT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
R = os.path.join(PROJECT, "results", "frame3d")
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from glb_io import read_glb  # noqa: E402

out = {}
for cond in ("clean", "degraded"):
    for fid in ("J1", "J2", "J3", "J4"):
        info_p = os.path.join(R, "m1", "judging", cond, f"{fid}_m1.json")
        if not os.path.exists(info_p):
            continue
        info = json.load(open(info_p, encoding="utf-8"))
        gpath = os.path.join(PROJECT, "work", "downloads", "sunglasses-khronos", "SunglassesKhronos.glb") if fid == "J4" else os.path.join(R, "gt", fid, f"{fid}.glb")
        g = read_glb(gpath)
        mats = g["json"]["materials"]
        lens = [m for m in mats if "lens" in m.get("name", "").lower()]
        frame = [m for m in mats if "lens" not in m.get("name", "").lower() and "pad" not in m.get("name", "").lower() and m.get("name") != "earhooks"]
        tl = []
        for m in lens:
            vol = m.get("extensions", {}).get("KHR_materials_volume", {})
            if "attenuationDistance" in vol:
                th = vol.get("thicknessFactor", 0.0)
                tl.append(np.array(vol.get("attenuationColor", [1, 1, 1])) ** (th / vol["attenuationDistance"]))
            else:
                tl.append(np.ones(3))
        T_true = np.mean(tl, axis=0) if tl else None
        T_est = np.array(info["materials"]["lens_transmission_rgb"])
        fm = info["materials"]["frame_material"]["pbrMetallicRoughness"]
        ft = frame[0].get("pbrMetallicRoughness", {}) if frame else {}
        rec = {"lens_T_true_rgb": None if T_true is None else T_true.round(3).tolist(), "lens_T_est_rgb": T_est.round(3).tolist(),
               "lens_T_abs_error_max": None if T_true is None else float(np.abs(T_est - T_true).max()),
               "frame_true_name": frame[0].get("name") if frame else None, "frame_true_base": ft.get("baseColorFactor"),
               "frame_true_metallic": ft.get("metallicFactor", 1.0), "frame_est_base": fm["baseColorFactor"], "frame_est_metallic": fm["metallicFactor"]}
        out[f"{fid}_{cond}"] = rec
        print(fid, cond, json.dumps(rec))
note = ("J4's lenses also use iridescence and an exterior ior of 1.0 with a dark base colour; transmission through "
        "its lenses is not described by the volume attenuation alone, so its 'true' T here (1,1,1 or from volume) is "
        "not the visible darkness; judge J4's lens look by the held-out SSIM instead.")
json.dump({"results": out, "note": note}, open(os.path.join(R, "materials_m1.json"), "w", encoding="utf-8"), indent=1)
