"""Print the v2 floors (true model measured against itself with true labels on both sides).
Usage: python floors_table.py"""
import json
import os

R = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "results", "frame3d", "floor")
for fid in ("J1", "J2", "J3", "J4", "T1", "T2", "T3"):
    p = os.path.join(R, f"{fid}_vs_itself_v2.json")
    if not os.path.exists(p):
        print(fid, "missing")
        continue
    g = json.load(open(p, encoding="utf-8"))
    geo = g["geometry_after_rigid_fit"]
    e = g["dim_errors_mm"]
    bad = [k for k, v in g["components"].items() if v["state"] != "present"]
    nz = {k: round(v, 3) for k, v in e.items() if v is not None and abs(v) > 0.001}
    nn = [k for k, v in e.items() if v is None]
    print(f"{fid}: Chamfer {geo['chamfer_mm']:.3f} mm, H95 {geo['h95_mm']:.3f}, max {geo['hausdorff_mm']:.3f}, "
          f"F@0.5 {geo['fscore_0.5']:.3f}, F@1 {geo['fscore_1.0']:.3f}; non-zero dimension errors {nz or 'none'}; "
          f"not measurable {nn or 'none'}; components not present {bad or 'none'}; hidden share {g['true_hidden_share']:.3f}; "
          f"labels {g.get('recon_labels')}, version {g.get('measure_version', 'v1')[:2]}")
