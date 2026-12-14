"""Checker v2: put chosen screenshots side by side, cropped to a box, for a close look.
Writes one PNG into work/checker/.

usage: python crop_sheet.py OUT_NAME X0 Y0 X1 Y1 PICTURE [PICTURE ...]
"""
import os
import sys

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT = os.path.dirname(os.path.dirname(HERE))


def main():
    out = sys.argv[1]
    x0, y0, x1, y1 = (int(v) for v in sys.argv[2:6])
    tiles = []
    for p in sys.argv[6:]:
        img = cv2.imread(p)
        if img is None:
            print("unreadable", p)
            continue
        h, w = img.shape[:2]
        c = img[max(0, y0):min(h, y1), max(0, x0):min(w, x1)].copy()
        cv2.rectangle(c, (0, 0), (260, 26), (0, 0, 0), -1)
        cv2.putText(c, os.path.basename(p)[:22], (4, 19), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
        tiles.append(c)
    hmax = max(t.shape[0] for t in tiles)
    tiles = [np.pad(t, ((0, hmax - t.shape[0]), (0, 4), (0, 0))) for t in tiles]
    sheet = np.hstack(tiles)
    d = os.path.join(PROJECT, "work", "checker")
    os.makedirs(d, exist_ok=True)
    path = os.path.join(d, out)
    cv2.imwrite(path, sheet)
    print(path, sheet.shape, "first picture size", cv2.imread(sys.argv[6]).shape)


if __name__ == "__main__":
    main()
