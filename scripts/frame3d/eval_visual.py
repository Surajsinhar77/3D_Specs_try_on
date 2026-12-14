"""Visual similarity on the held-out views (protocol P.6 item 5).
Usage: python eval_visual.py TRUE_ID RECON_NAME OUT.json
  true renders:  results/frame3d/renders/<TRUE_ID>/heldout/<V>_{photo,mask}.png
  recon renders: results/frame3d/renders/<RECON_NAME>/heldout/<V>_{photo,mask}.png
Silhouette IoU on masks (> 127). SSIM on grey levels over the box around both masks plus 10 px.
Also writes a comparison sheet results/frame3d/sheets/visual_<RECON_NAME>.png (true | recon | difference).
"""
import json
import os
import sys

import cv2
import numpy as np
from skimage.metrics import structural_similarity

PROJECT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
R = os.path.join(PROJECT, "results", "frame3d")


def main():
    tid, name, out = sys.argv[1], sys.argv[2], sys.argv[3]
    res = {"true": tid, "recon": name, "views": {}}
    rows = []
    for v in ("V1", "V2", "V3", "V4"):
        tm = cv2.imread(os.path.join(R, "renders", tid, "heldout", f"{v}_mask.png"), cv2.IMREAD_GRAYSCALE) > 127
        rm_img = cv2.imread(os.path.join(R, "renders", name, "heldout", f"{v}_mask.png"), cv2.IMREAD_GRAYSCALE)
        if rm_img is None:
            res["views"][v] = {"error": "no render"}
            continue
        rm = rm_img > 127
        inter, uni = np.logical_and(tm, rm).sum(), np.logical_or(tm, rm).sum()
        iou = float(inter / uni) if uni else 0.0
        tp = cv2.imread(os.path.join(R, "renders", tid, "heldout", f"{v}_photo.png"))
        rp = cv2.imread(os.path.join(R, "renders", name, "heldout", f"{v}_photo.png"))
        ys, xs = np.nonzero(np.logical_or(tm, rm))
        y0, y1 = max(ys.min() - 10, 0), min(ys.max() + 11, tm.shape[0])
        x0, x1 = max(xs.min() - 10, 0), min(xs.max() + 11, tm.shape[1])
        tg = cv2.cvtColor(tp, cv2.COLOR_BGR2GRAY)[y0:y1, x0:x1]
        rg = cv2.cvtColor(rp, cv2.COLOR_BGR2GRAY)[y0:y1, x0:x1]
        ssim = float(structural_similarity(tg, rg, data_range=255))
        res["views"][v] = {"silhouette_iou": iou, "ssim": ssim, "crop": [int(x0), int(y0), int(x1), int(y1)]}
        diff = cv2.absdiff(tp, rp)
        row = np.hstack([tp, rp, cv2.convertScaleAbs(diff, alpha=3)])
        cv2.putText(row, f"{v} true | {name} | diff x3   IoU {iou:.3f} SSIM {ssim:.3f}", (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.1, (0, 0, 200), 2)
        rows.append(cv2.resize(row, (row.shape[1] // 3, row.shape[0] // 3)))
    ok = [x for x in res["views"].values() if "silhouette_iou" in x]
    res["min_iou"] = min(x["silhouette_iou"] for x in ok) if ok else None
    res["min_ssim"] = min(x["ssim"] for x in ok) if ok else None
    res["mean_iou"] = float(np.mean([x["silhouette_iou"] for x in ok])) if ok else None
    res["mean_ssim"] = float(np.mean([x["ssim"] for x in ok])) if ok else None
    with open(out, "w", encoding="utf-8") as f:
        json.dump(res, f, indent=1)
    if rows:
        os.makedirs(os.path.join(R, "sheets"), exist_ok=True)
        cv2.imwrite(os.path.join(R, "sheets", f"visual_{name.replace('/', '_')}.png"), np.vstack(rows))
    print(json.dumps({k: res[k] for k in ("min_iou", "min_ssim", "mean_iou", "mean_ssim")}))


if __name__ == "__main__":
    main()
