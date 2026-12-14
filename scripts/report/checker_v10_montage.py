"""Checker v10: two 4x4 montages of r22's mask overlays (#2..#32), for my own viewing only (scratch)."""
import cv2, glob, os, sys
src, out = sys.argv[1], sys.argv[2]
fs = sorted(glob.glob(os.path.join(src, "*_overlay.jpg")))
for k in range(0, len(fs), 16):
    tiles = []
    for f in fs[k:k + 16]:
        im = cv2.resize(cv2.imread(f), (480, 270), interpolation=cv2.INTER_AREA)
        cv2.putText(im, os.path.basename(f)[:3], (8, 30), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 0, 0), 4)
        cv2.putText(im, os.path.basename(f)[:3], (8, 30), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (255, 255, 255), 2)
        tiles.append(im)
    while len(tiles) % 4:
        tiles.append(tiles[0] * 0)
    rows = [cv2.hconcat(tiles[i:i + 4]) for i in range(0, len(tiles), 4)]
    cv2.imwrite(os.path.join(out, f"montage_{k // 16}.jpg"), cv2.vconcat(rows), [cv2.IMWRITE_JPEG_QUALITY, 85])
print(len(fs))
