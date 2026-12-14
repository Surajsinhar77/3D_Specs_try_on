"""Item 5: judge one route output against the limits written in research/05-routes.md P.3.
Gate 1 and 3: r21's measure.py through measure_wrap.py. Gate 4: silhouette IoU of the GLB, moved
back into the renders' frame, on the 4 HELD-OUT views (and, for information, the 12 build views).
A sheet PNG shows each held-out view: green = held-out mask, red = model silhouette.

Usage: python eval_route.py RECON.glb OUT_DIR
Writes OUT_DIR/measure.json, OUT_DIR/gate4.json, OUT_DIR/sheet_heldout.png, OUT_DIR/verdict.json
"""
import json
import os
import subprocess
import sys

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import common as C  # noqa: E402

LIM = {"A": 0.5, "B": 0.5, "DBL": 0.5, "front_width": 0.5, "temple_L15": 2.0}


def main(recon, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    mpath = os.path.join(out_dir, "measure.json")
    subprocess.run([sys.executable, os.path.join(HERE, "measure_wrap.py"), recon, mpath], check=True)
    m = json.load(open(mpath, encoding="utf-8"))
    g = C.read_glb(recon)
    Vs, Ts, off = [], [], 0
    for p in g["parts"]:
        Vs.append(p["positions"])
        Ts.append(p["triangles"] + off)
        off += len(p["positions"])
    V = C.project_m_to_render(np.vstack(Vs))
    T = np.vstack(Ts)
    cams = C.cameras()
    g4 = {}
    tiles = []
    for i in range(16):
        sil = C.silhouette(V, T, cams[i])
        msk = C.mask(i)
        g4[i] = {"iou": C.iou(sil, msk), "held_out": i in C.HELD_OUT}
        if i in C.HELD_OUT:
            vis = np.full((512, 512, 3), 255, np.uint8)
            vis[msk] = (0, 200, 0)
            vis[sil & ~msk] = (0, 0, 255)
            vis[sil & msk] = (0, 120, 120)
            cv2.putText(vis, f"view {i} IoU {g4[i]['iou']:.3f}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 0), 2)
            tiles.append(vis)
    cv2.imwrite(os.path.join(out_dir, "sheet_heldout.png"), np.hstack(tiles))
    with open(os.path.join(out_dir, "gate4.json"), "w", encoding="utf-8") as f:
        json.dump(g4, f, indent=1)
    ge = m["geometry_after_rigid_fit"]
    err = m["dim_errors_mm"]
    held = [g4[i]["iou"] for i in C.HELD_OUT]
    gate1 = {k: (err.get(k), (err.get(k) is not None and abs(err[k]) <= LIM[k])) for k in LIM}
    parts = {k: v["state"] for k, v in m["region_components"].items()}
    parts.update({k: v["state"] for k, v in m["components"].items() if k.startswith("lens_opening")})
    gate3 = {"chamfer": (ge["chamfer_mm"], ge["chamfer_mm"] <= 0.25), "h95": (ge["h95_mm"], ge["h95_mm"] <= 1.0),
             "f05": (ge["fscore_0.5"], ge["fscore_0.5"] >= 0.80), "f1": (ge["fscore_1.0"], ge["fscore_1.0"] >= 0.95),
             "parts_all_present": all(v == "present" for v in parts.values())}
    gate4 = {"heldout_iou": dict(zip(C.HELD_OUT, held)), "min": min(held), "pass": min(held) >= 0.90,
             "build_iou_mean": float(np.mean([g4[i]["iou"] for i in C.BUILD]))}
    fileok = {"bytes": m["recon_glb_bytes"], "triangles": m["recon_triangles"],
              "pass": m["recon_glb_bytes"] <= 3 * 2**20 and m["recon_triangles"] <= 150000}
    verdict = {"label": "computer-made renders of a real scan, exact cameras; not real photos", "gate1": gate1,
               "gate1_pass": all(v[1] for v in gate1.values()), "gate3": gate3,
               "gate3_pass": all(v[1] for k, v in gate3.items() if k != "parts_all_present") and gate3["parts_all_present"],
               "parts": parts, "gate4": gate4, "file": fileok,
               "dims_recon": {k: m["dims_recon"].get(k) for k in LIM}, "dims_true": {k: m["dims_true"].get(k) for k in LIM}}
    with open(os.path.join(out_dir, "verdict.json"), "w", encoding="utf-8") as f:
        json.dump(verdict, f, indent=1, default=float)
    print(json.dumps(verdict, indent=1, default=float))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
