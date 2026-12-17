"""Study 17, S3 look step: contact sheets for LOOKING at every study frame (R2.3 opaque solid colour, R2.7 no person,
view labels by file-name rule correct). Each row = one frame: front | three-quarter | side | inside (if any),
labelled with the frame folder name and shop colour. 8 frames per sheet.
Usage: python s3_look_sheets.py SHOP     (zenni | eyebuydirect) -> work/17-study/look/<shop>-NN.jpg
Reads data/study-200/<shop>/*/sizes.json (written by s3_records.py). Scratch output, deleted after the look step.
"""
import glob
import json
import os
import sys

import cv2
import numpy as np

ER = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
VIEWS = ["front", "three-quarter", "side", "inside (from behind, slightly above)"]
TW, TH, LAB = 420, 210, 26


def tile(path):
    t = np.full((TH, TW, 3), 255, np.uint8)
    img = cv2.imread(path) if path else None
    if img is None:
        cv2.putText(t, "none", (10, TH // 2), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
        return t
    h, w = img.shape[:2]; s = min(TW / w, TH / h)
    r = cv2.resize(img, (max(1, int(w * s)), max(1, int(h * s))), interpolation=cv2.INTER_AREA)
    y, x = (TH - r.shape[0]) // 2, (TW - r.shape[1]) // 2
    t[y:y + r.shape[0], x:x + r.shape[1]] = r
    return t


def main():
    shop = sys.argv[1]
    out = os.path.join(ER, "work", "17-study", "look"); os.makedirs(out, exist_ok=True)
    frames = sorted(glob.glob(os.path.join(ER, "data", "study-200", shop, "*", "sizes.json")))
    for k in range(0, len(frames), 8):
        rows = []
        for sz in frames[k:k + 8]:
            s = json.load(open(sz, encoding="utf-8")); d = os.path.dirname(sz)
            by = {}
            for p in s["photos"]:
                by.setdefault(p["view"], os.path.join(d, p["file"]))
            band = np.full((LAB, TW * len(VIEWS), 3), 230, np.uint8)
            cv2.putText(band, f"{os.path.basename(d)} | {s.get('colour')} | {s.get('size_string', '')}".encode(
                "ascii", "replace").decode(), (6, 19), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 1)
            rows.append(band)
            rows.append(np.hstack([tile(by.get(v)) for v in VIEWS]))
        cv2.imwrite(os.path.join(out, f"{shop}-{k // 8 + 1:02d}.jpg"), np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 85])
    print(shop, "frames", len(frames), "sheets", (len(frames) + 7) // 8)


if __name__ == "__main__":
    main()
