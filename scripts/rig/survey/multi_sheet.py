"""One sheet, one row per burst folder: every K-th picture, cropped, labelled with the finish time.

Usage (needs opencv, so run without -I):
    C:\\Python313\\python.exe multi_sheet.py OUT.png --crop X,Y,W,H --every K --width W FOLDER ...
Each row starts with the folder's last name (for example "dim"). Times come from the
folder's burst-*.json (ms_after: when Chrome finished the picture).
"""
import json
import os
import re
import sys

import cv2
import numpy as np


def main():
    a = sys.argv[1:]
    out = a.pop(0)
    opts = {"--crop": None, "--every": "4", "--width": "160", "--pick": None}
    folders = []
    i = 0
    while i < len(a):
        if a[i] in opts:
            opts[a[i]] = a[i + 1]
            i += 2
        else:
            folders.append(a[i])
            i += 1
    crop = [int(v) for v in opts["--crop"].split(",")] if opts["--crop"] else None
    width, every = int(opts["--width"]), int(opts["--every"])
    rows = []
    for folder in folders:
        finished = {}
        for name in os.listdir(folder):
            if name.startswith("burst-") and name.endswith(".json"):
                with open(os.path.join(folder, name), encoding="utf-8") as handle:
                    for shot in json.load(handle)["shots"]:
                        finished[shot["file"]] = shot["ms_after"]
        files = sorted(f for f in os.listdir(folder) if re.match(r"b\d+_t\d+\.jpg$", f))
        if opts["--pick"]:
            wanted = {int(v) for v in opts["--pick"].split(",")}
            files = [f for f in files if int(f[1:3]) in wanted]
        else:
            files = files[::every]
        tiles = []
        tag = os.path.basename(os.path.normpath(folder))
        for k, name in enumerate(files):
            image = cv2.imread(os.path.join(folder, name))
            if crop:
                x, y, w, h = crop
                image = image[y:y + h, x:x + w]
            h = int(round(image.shape[0] * width / image.shape[1]))
            tile = cv2.resize(image, (width, h), interpolation=cv2.INTER_AREA)
            label = f"{name[:3]} {finished.get(name, 0) / 1000:.1f}s"
            if k == 0:
                label = f"{tag} " + label
            cv2.rectangle(tile, (0, 0), (len(label) * 7 + 4, 13), (0, 0, 0), -1)
            cv2.putText(tile, label, (2, 10), cv2.FONT_HERSHEY_SIMPLEX, 0.35, (255, 255, 255), 1)
            tiles.append(tile)
        rows.append(tiles)
    th = max(t.shape[0] for r in rows for t in r)
    cols = max(len(r) for r in rows)
    lines = []
    for r in rows:
        r = [np.pad(t, ((0, th - t.shape[0]), (0, 0), (0, 0))) for t in r]
        while len(r) < cols:
            r.append(np.zeros((th, width, 3), np.uint8))
        lines.append(np.hstack(r))
    cv2.imwrite(out, np.vstack(lines))
    print(f"written {out}: {len(rows)} rows, {cols} columns")


if __name__ == "__main__":
    main()
