"""Tile several pictures into one sheet with their file names, to look at them together.

Usage (needs opencv, so run without -I):
    C:\\Python313\\python.exe contact_sheet.py OUT.png [--cols N] [--width W] IMAGE ...
Each picture is scaled to width W (default 320) and labelled with its file name.
"""
import os
import sys

import cv2
import numpy as np


def main():
    arguments = sys.argv[1:]
    if len(arguments) < 2:
        print(__doc__)
        return 2
    out = arguments.pop(0)
    cols, width = 4, 320
    if "--cols" in arguments:
        i = arguments.index("--cols")
        cols = int(arguments[i + 1])
        del arguments[i:i + 2]
    if "--width" in arguments:
        i = arguments.index("--width")
        width = int(arguments[i + 1])
        del arguments[i:i + 2]
    tiles = []
    for path in arguments:
        image = cv2.imread(path)
        if image is None:
            print("cannot read", path)
            continue
        h = int(round(image.shape[0] * width / image.shape[1]))
        tile = cv2.resize(image, (width, h), interpolation=cv2.INTER_AREA)
        label = os.path.basename(path)
        cv2.rectangle(tile, (0, h - 16), (width, h), (0, 0, 0), -1)
        cv2.putText(tile, label, (3, h - 4), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
        tiles.append(tile)
    th = max(t.shape[0] for t in tiles)
    rows = []
    for start in range(0, len(tiles), cols):
        row = tiles[start:start + cols]
        row = [np.pad(t, ((0, th - t.shape[0]), (0, 0), (0, 0))) for t in row]
        while len(row) < cols:
            row.append(np.zeros((th, width, 3), np.uint8))
        rows.append(np.hstack(row))
    cv2.imwrite(out, np.vstack(rows))
    print(f"written {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
