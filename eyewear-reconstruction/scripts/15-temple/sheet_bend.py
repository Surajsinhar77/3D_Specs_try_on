"""Contact sheets of results/15-temple/checks/bend/*.jpg for checking by eye."""
import pathlib
import cv2, numpy as np

D = pathlib.Path(__file__).resolve().parents[2] / "results/15-temple/checks/bend"
files = sorted(f for f in D.glob("*.jpg") if not f.name.startswith("sheet"))
tiles = []
for f in files:
    im = cv2.imread(str(f)); t = cv2.resize(im, (800, int(im.shape[0] * 800 / im.shape[1])))
    cv2.putText(t, f.stem[-16:], (6, 34), cv2.FONT_HERSHEY_SIMPLEX, 1.1, (0, 0, 0), 3)
    tiles.append(t)
h = max(t.shape[0] for t in tiles)
tiles = [np.vstack([t, np.full((h - t.shape[0], 800, 3), 255, np.uint8)]) for t in tiles]
for s in range(0, len(tiles), 9):
    p = tiles[s:s + 9] + [np.full((h, 800, 3), 255, np.uint8)] * (9 - len(tiles[s:s + 9]))
    cv2.imwrite(str(D / f"sheet_{s // 9 + 1}.jpg"), np.vstack([np.hstack(p[i:i + 3]) for i in range(0, 9, 3)]))
print(len(files))
