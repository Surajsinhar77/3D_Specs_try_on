"""Item 10: contact sheet of one view over all 19 shop frames (scratch, for looking only; written to
work/10-tmp, never into a document).
Usage: python contact.py VIEW OUT.png       VIEW = front | side | three-quarter | inside
"""
import json
import os
import sys

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
DATA = os.path.join(ROOT, "data", "shop-frames")


def main(view, out):
    tiles = []
    for shop in ("eyebuydirect", "zenni"):
        for fid in sorted(os.listdir(os.path.join(DATA, shop))):
            d = os.path.join(DATA, shop, fid)
            js = json.load(open(os.path.join(d, "sizes.json"), encoding="utf-8"))
            f = [p["file"] for p in js["photos"] if p["view"].startswith(view)]
            if not f:
                continue
            im = cv2.imread(os.path.join(d, f[0]))
            h, w = im.shape[:2]
            im = cv2.resize(im, (600, int(600 * h / w)))
            canvas = np.full((320, 600, 3), 255, np.uint8)
            canvas[:min(320, im.shape[0])] = im[:320]
            cv2.putText(canvas, fid[:28], (5, 312), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 1)
            tiles.append(canvas)
    while len(tiles) % 4:
        tiles.append(np.full((320, 600, 3), 255, np.uint8))
    rows = [np.hstack(tiles[i:i + 4]) for i in range(0, len(tiles), 4)]
    cv2.imwrite(out, np.vstack(rows))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
