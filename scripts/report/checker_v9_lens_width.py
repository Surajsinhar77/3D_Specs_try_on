"""Checker v9: lens width A and bridge DBL of the true J1, measured independently.

(1) x extent of the true lens parts (lens_L, lens_R): the generator's lens outline (boxed size).
(2) the visible lens opening of the rim parts seen from the front: the frame parts (not lens) are
    drawn from the front onto a 0.05 mm grid (OpenCV fillPoly per triangle), the enclosed empty
    regions of at least 200 mm2 are found (scipy label), largest one per side; box width = A,
    gap between the two boxes = DBL. Front region = z >= zmax - 15 mm (as r21's P.6).
Does not import r21's measure.py. Reads the GLB with checker v9's own reader (checker_v9_remeasure.py).
Usage: python checker_v9_lens_width.py TRUE.glb
"""
import os
import sys

import cv2
import numpy as np
from scipy import ndimage

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from checker_v9_remeasure import read_glb  # noqa: E402  (checker v9's own reader)

GRID = 0.05


def main():
    parts = read_glb(sys.argv[1])
    zmax = max(v[:, 2].max() for _, v, _ in parts)
    for name, v, f in parts:
        if name.startswith("lens"):
            print(f"{name}: x {v[:, 0].min():.3f} to {v[:, 0].max():.3f}  width {v[:, 0].max() - v[:, 0].min():.3f} mm;"
                  f" y height {v[:, 1].max() - v[:, 1].min():.3f} mm")
    lensx = {n: (v[:, 0].min(), v[:, 0].max()) for n, v, _ in parts if n.startswith("lens")}
    if "lens_L" in lensx and "lens_R" in lensx:
        print(f"lens parts: gap between lens boxes (DBL) {lensx['lens_L'][0] - lensx['lens_R'][1]:.3f} mm")
    tris = []
    for name, v, f in parts:
        if name.startswith("lens"):
            continue
        t = v[f]
        keep = (t[:, :, 2] >= zmax - 15.0).all(1)
        tris.append(t[keep][:, :, :2])
    T = np.concatenate(tris)
    x0, y0 = T[:, :, 0].min() - 2, T[:, :, 1].min() - 2
    x1, y1 = T[:, :, 0].max() + 2, T[:, :, 1].max() + 2
    W, H = int(np.ceil((x1 - x0) / GRID)), int(np.ceil((y1 - y0) / GRID))
    img = np.zeros((H, W), np.uint8)
    pts = np.round(np.stack([(T[:, :, 0] - x0) / GRID, (T[:, :, 1] - y0) / GRID], -1) * 16).astype(np.int32)
    for k in range(0, len(pts), 20000):
        cv2.fillPoly(img, list(pts[k:k + 20000]), 1, lineType=cv2.LINE_8, shift=4)
    lab, n = ndimage.label(img == 0)
    border = set(np.unique(np.r_[lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
    boxes = []
    for i, sl in enumerate(ndimage.find_objects(lab), start=1):
        if i in border or sl is None:
            continue
        area = (lab[sl] == i).sum() * GRID * GRID
        if area < 200:
            continue
        xa, xb = x0 + sl[1].start * GRID, x0 + sl[1].stop * GRID
        boxes.append((area, xa, xb, (xa + xb) / 2))
    for side, sel in (("L (+x)", [b for b in boxes if b[3] > 0]), ("R (-x)", [b for b in boxes if b[3] < 0])):
        if sel:
            b = max(sel)
            print(f"opening {side}: area {b[0]:.1f} mm2, x {b[1]:.3f} to {b[2]:.3f}, width A {b[2] - b[1]:.3f} mm")
    L = max([b for b in boxes if b[3] > 0])
    R = max([b for b in boxes if b[3] < 0])
    print(f"openings: gap between boxes (DBL) {L[1] - R[2]:.3f} mm; centre distance {L[3] - R[3]:.3f} mm")


if __name__ == "__main__":
    main()
