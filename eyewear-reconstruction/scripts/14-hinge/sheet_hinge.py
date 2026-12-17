"""Contact sheets of the hinge overlays (results/14-hinge/*_hinge.jpg), for checking every spec by eye."""
import pathlib
import cv2, numpy as np

D = pathlib.Path(__file__).resolve().parents[2] / "results/14-hinge"
files = sorted(D.glob("*_hinge.jpg"))
tiles = []
for f in files:
    im = cv2.imread(str(f))
    t = cv2.resize(im, (760, int(im.shape[0] * 760 / im.shape[1])))
    cv2.putText(t, f.stem.replace("_hinge", "")[:30], (6, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 0, 0), 2)
    tiles.append(t)
h = max(t.shape[0] for t in tiles)
tiles = [np.vstack([t, np.full((h - t.shape[0], 760, 3), 255, np.uint8)]) for t in tiles]
for s in range(0, len(tiles), 12):
    p = tiles[s:s + 12] + [np.full((h, 760, 3), 255, np.uint8)] * (12 - len(tiles[s:s + 12]))
    cv2.imwrite(str(D / f"hinge_sheet_{s // 12 + 1}.jpg"), np.vstack([np.hstack(p[i:i + 3]) for i in range(0, 12, 3)]))
print(len(files))
