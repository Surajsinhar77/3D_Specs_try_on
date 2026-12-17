"""Sheet of E2 overlays for the given specs (args: file stems)."""
import sys, pathlib
import cv2, numpy as np

D = pathlib.Path(__file__).resolve().parents[2] / "results/16-temple-tip/e2"
tiles = []
for stem in sys.argv[1:]:
    im = cv2.imread(str(D / f"{stem}.jpg"))
    if im is None:
        print("missing", stem); continue
    s = min(800 / im.shape[1], 420 / im.shape[0]); r = cv2.resize(im, (int(im.shape[1] * s), int(im.shape[0] * s)))
    t = np.full((420, 800, 3), 255, np.uint8); t[:r.shape[0], :r.shape[1]] = r
    cv2.putText(t, stem[-16:], (6, 28), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 0, 0), 2); tiles.append(t)
tiles += [np.full((420, 800, 3), 255, np.uint8)] * ((-len(tiles)) % 2)
cv2.imwrite(str(D / "sheet_e2.jpg"), np.vstack([np.hstack(tiles[i:i + 2]) for i in range(0, len(tiles), 2)]))
print(len(tiles))
