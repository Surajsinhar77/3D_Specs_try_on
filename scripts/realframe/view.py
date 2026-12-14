"""Viewing helper for r22 (pictures for the agent's own eyes; nothing is measured here).

Usage:
  python view.py grid OUT.jpg COLS THUMB_W FILE [FILE ...]
      contact sheet, each picture labelled with its file name
  python view.py crop OUT.png FILE X0 Y0 X1 Y1 SCALE [GRID]
      crop of one picture, enlarged SCALE times, with grid lines every GRID source pixels
      (default 20) labelled with source-pixel coordinates, to read positions by eye
"""
import os
import sys

import cv2
import numpy as np


def grid(out, cols, tw, files):
    tiles = []
    for f in files:
        im = cv2.imread(f)
        h, w = im.shape[:2]
        th = int(round(h * tw / w))
        t = cv2.resize(im, (tw, th), interpolation=cv2.INTER_AREA)
        cv2.rectangle(t, (0, 0), (tw, 22), (0, 0, 0), -1)
        cv2.putText(t, os.path.basename(os.path.dirname(f))[-6:] + "/" + os.path.basename(f), (4, 16),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 1, cv2.LINE_AA)
        tiles.append(t)
    th = max(t.shape[0] for t in tiles)
    rows = []
    for i in range(0, len(tiles), cols):
        row = tiles[i:i + cols]
        row = [np.pad(t, ((0, th - t.shape[0]), (0, 0), (0, 0))) for t in row]
        while len(row) < cols:
            row.append(np.zeros((th, tw, 3), np.uint8))
        rows.append(np.hstack(row))
    cv2.imwrite(out, np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 90])


def crop(out, f, x0, y0, x1, y1, scale, step=20):
    im = cv2.imread(f)
    c = im[y0:y1, x0:x1]
    big = cv2.resize(c, None, fx=scale, fy=scale, interpolation=cv2.INTER_NEAREST if scale >= 3 else cv2.INTER_CUBIC)
    for x in range((x0 // step + 1) * step, x1, step):
        u = int((x - x0) * scale)
        cv2.line(big, (u, 0), (u, big.shape[0]), (0, 200, 255) if x % 100 == 0 else (0, 120, 0), 1)
        cv2.putText(big, str(x), (u + 2, 12), cv2.FONT_HERSHEY_SIMPLEX, 0.38, (0, 0, 255), 1, cv2.LINE_AA)
    for y in range((y0 // step + 1) * step, y1, step):
        v = int((y - y0) * scale)
        cv2.line(big, (0, v), (big.shape[1], v), (0, 200, 255) if y % 100 == 0 else (0, 120, 0), 1)
        cv2.putText(big, str(y), (2, v - 2), cv2.FONT_HERSHEY_SIMPLEX, 0.38, (0, 0, 255), 1, cv2.LINE_AA)
    cv2.imwrite(out, big)


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "grid":
        grid(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5:])
    elif mode == "crop":
        a = sys.argv
        crop(a[2], a[3], int(a[4]), int(a[5]), int(a[6]), int(a[7]), float(a[8]), int(a[9]) if len(a) > 9 else 20)
    else:
        raise SystemExit(__doc__)
