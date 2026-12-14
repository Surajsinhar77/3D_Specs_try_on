"""Tile the screenshots of a burst into one sheet, optionally cropped, labelled with the time.

Usage (needs opencv, so run without -I):
    C:\\Python313\\python.exe sheet.py FOLDER OUT.png [--crop X,Y,W,H] [--cols N] [--width W]
                                      [--from I] [--to I] [--every K]
Takes the files b*.jpg / *.png in FOLDER in name order. The label is the file name's
"_tNNNNNN" part as seconds after the start of the burst (the click).
"""
import os
import re
import sys

import cv2
import numpy as np


def main():
    a = sys.argv[1:]
    if len(a) < 2:
        print(__doc__)
        return 2
    folder, out = a[0], a[1]
    opts = {"--crop": None, "--cols": "6", "--width": "300", "--from": "0", "--to": "9999", "--every": "1"}
    i = 2
    while i < len(a):
        opts[a[i]] = a[i + 1]
        i += 2
    # The label is the time Chrome FINISHED the picture (ms_after in burst-*.json): on a busy
    # page a picture asked for at t can be taken seconds later (correction of 03:03).
    finished = {}
    for name in os.listdir(folder):
        if name.startswith("burst-") and name.endswith(".json"):
            import json
            with open(os.path.join(folder, name), encoding="utf-8") as handle:
                for shot in json.load(handle)["shots"]:
                    finished[shot["file"]] = shot["ms_after"]
    files = sorted(f for f in os.listdir(folder) if re.match(r"b\d+_t\d+\.(jpg|png)$", f))
    files = files[int(opts["--from"]):int(opts["--to"]) + 1:int(opts["--every"])]
    crop = [int(v) for v in opts["--crop"].split(",")] if opts["--crop"] else None
    cols, width = int(opts["--cols"]), int(opts["--width"])
    tiles = []
    for name in files:
        image = cv2.imread(os.path.join(folder, name))
        if image is None:
            continue
        if crop:
            x, y, w, h = crop
            image = image[y:y + h, x:x + w]
        h = int(round(image.shape[0] * width / image.shape[1]))
        tile = cv2.resize(image, (width, h), interpolation=cv2.INTER_AREA)
        t = re.search(r"_t(\d+)", name)
        if name in finished:
            label = f"{name[:3]} {finished[name] / 1000:.1f}s"
        else:
            label = f"{name[:3]} {int(t.group(1)) / 1000:.1f}s?" if t else name
        cv2.rectangle(tile, (0, 0), (110, 16), (0, 0, 0), -1)
        cv2.putText(tile, label, (3, 12), cv2.FONT_HERSHEY_SIMPLEX, 0.42, (255, 255, 255), 1)
        tiles.append(tile)
    if not tiles:
        print("no pictures")
        return 1
    th = max(t.shape[0] for t in tiles)
    rows = []
    for start in range(0, len(tiles), cols):
        row = [np.pad(t, ((0, th - t.shape[0]), (0, 0), (0, 0))) for t in tiles[start:start + cols]]
        while len(row) < cols:
            row.append(np.zeros((th, width, 3), np.uint8))
        rows.append(np.hstack(row))
    cv2.imwrite(out, np.vstack(rows))
    print(f"written {out}: {len(tiles)} pictures")
    return 0


if __name__ == "__main__":
    sys.exit(main())
