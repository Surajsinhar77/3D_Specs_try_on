"""Item 10: put several overlay pictures on one sheet (2 columns) to look at them (results only, never in
a document).
Usage: python sheet.py OUT.png IN1.png IN2.png ...
"""
import sys

import cv2
import numpy as np


def main(out, files):
    tiles = []
    for f in files:
        im = cv2.imread(f)
        im = cv2.resize(im, (900, int(im.shape[0] * 900 / im.shape[1])))
        cv2.putText(im, f.split("\\")[-1][:40], (8, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 0, 0), 2)
        tiles.append(im)
    H = max(t.shape[0] for t in tiles)
    tiles = [np.vstack([t, np.full((H - t.shape[0], 900, 3), 255, np.uint8)]) for t in tiles]
    if len(tiles) % 2:
        tiles.append(np.full((H, 900, 3), 255, np.uint8))
    rows = [np.hstack([tiles[i], np.full((H, 8, 3), 255, np.uint8), tiles[i + 1]]) for i in range(0, len(tiles), 2)]
    cv2.imwrite(out, np.vstack(rows))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
