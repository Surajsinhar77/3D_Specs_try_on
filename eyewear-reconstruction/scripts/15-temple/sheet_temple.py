"""One sheet of all temple side-view drawings (results/15-temple/*_temple.jpg) for checking by eye."""
import pathlib
import cv2, numpy as np

D = pathlib.Path(__file__).resolve().parents[2] / "results/15-temple"
fs = sorted(D.glob("*_temple.jpg"))
tiles = [cv2.imread(str(f)) for f in fs]
tiles += [np.full_like(tiles[0], 255)] * ((-len(tiles)) % 2)
cv2.imwrite(str(D / "temple_sheet.jpg"), np.vstack([np.hstack(tiles[i:i + 2]) for i in range(0, len(tiles), 2)]))
print(len(fs))
