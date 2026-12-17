"""Contact sheets of results/14-hinge/side/*_side.jpg (front half crop) for checking by eye."""
import pathlib, sys
import cv2, numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
D = ROOT / "results/14-hinge/side"
files = sorted(D.glob("*_side.jpg"))
tiles = []
for f in files:
    im = cv2.imread(str(f)); W = im.shape[1]; c = im[:, : int(W * 0.5)]
    t = cv2.resize(c, (800, int(c.shape[0] * 800 / c.shape[1])))
    cv2.putText(t, f.stem.replace("_side", ""), (8, 45), cv2.FONT_HERSHEY_SIMPLEX, 1.4, (0, 0, 0), 3)
    tiles.append(t)
h = max(t.shape[0] for t in tiles)
tiles = [np.vstack([t, np.full((h - t.shape[0], 800, 3), 255, np.uint8)]) for t in tiles]
per = 6
for s in range(0, len(tiles), per):
    p = tiles[s:s + per] + [np.full((h, 800, 3), 255, np.uint8)] * (per - len(tiles[s:s + per]))
    cv2.imwrite(str(D / f"check_{s // per + 1}.jpg"), np.vstack([np.hstack(p[0:3]), np.hstack(p[3:6])]))
print(len(files))
