"""Item 11, DEVELOPMENT ONLY (old 19 frames): look at both temples in the side photos.
Prints per EyeBuyDirect dev frame: near / far trace lengths (px), median run heights, vertical drops,
and item 10's orthographic temple; writes a picture with both traces to OUT_DIR.
Usage: python diag_dev.py OUT_DIR
"""
import json
import os
import sys

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sidecam as sc  # noqa: E402
b10 = sc.b10
import shopio  # noqa: E402  (item 10's, via sys.path of sidecam)

DEV_EBD = sorted(d for d in os.listdir(os.path.join(shopio.DATA, "eyebuydirect")))


def mid(a, lo=0.2, hi=0.8):
    n = len(a)
    s = a[int(lo * n):max(int(lo * n) + 1, int(hi * n))]
    s = s[np.isfinite(s)]
    return float(np.median(s)) if len(s) else float("nan")


def main(out):
    os.makedirs(out, exist_ok=True)
    rows = []
    for fid in DEV_EBD:
        ph = shopio.photos(fid)
        fi, ring, opens, bc, mf = b10.front_analysis(ph["front"], shopio.scale_input(fid, "C"), "C")
        si, pts = b10.side_analysis(ph["side"], fi["H_front_mm"])
        img = ph["side"]
        m, seg = b10.dark_mask(img)
        dd = seg["bg"] - img.min(axis=2).astype(float)
        core = dd >= 0.7 * float(np.median(dd[m > 0]))
        xs = np.nonzero(m.any(0))[0]
        x0, x1 = int(xs.min()), int(xs.max())
        fal = si["front_end"] == "left"
        far, stop, m2 = sc.trace_far(img, m, core, pts, fal, x0, x1, b10.P)
        hn = sc.heights_along(m, pts)
        r = {"id": fid, "listed_temple": shopio.listed(fid)["temple"], "ortho_iso": si.get("temple_iso_mm"),
             "near_arc_px": sc.arc(pts), "near_h_mid": mid(hn), "near_dv": float(pts[0, 1] - pts[:, 1].min()),
             "near_cols": len(pts), "s_side": si["mm_per_px_side"], "far_stop": stop}
        if far is not None:
            hf = sc.heights_along(m2, far)
            r.update({"far_arc_px": sc.arc(far), "far_h_mid": mid(hf), "far_dv": float(far[0, 1] - far[:, 1].min()),
                      "far_cols": len(far), "far_u_end": float(far[-1, 0]), "near_u_end": float(pts[-1, 0]),
                      "u_front": si["u_front"]})
        rows.append(r)
        vis = img.copy()
        for (u, v) in pts[::4]:
            cv2.circle(vis, (int(u), int(v)), 3, (0, 0, 255), -1)
        if far is not None:
            for (u, v) in far[::4]:
                cv2.circle(vis, (int(u), int(v)), 3, (0, 200, 0), -1)
        cv2.imwrite(os.path.join(out, f"{fid}_diag.jpg"), cv2.resize(vis, (1200, int(vis.shape[0] * 1200 / vis.shape[1]))))
        print(json.dumps({k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items()}))
    json.dump(rows, open(os.path.join(out, "diag_dev.json"), "w"), indent=1)


if __name__ == "__main__":
    main(sys.argv[1])
