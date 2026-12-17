"""Contact sheet of all 29 overlays (for looking only), written to work/12-tmp/."""
from pathlib import Path
import cv2, numpy as np
ROOT = Path(__file__).resolve().parents[2]
fs = sorted((ROOT / "results" / "12-lens").glob("*_overlay.jpg"))
tiles = []
for f in fs:
    im = cv2.imread(str(f)); im = cv2.resize(im, (600, int(600 * im.shape[0] / im.shape[1])))
    im = cv2.copyMakeBorder(im, 0, 300 - im.shape[0], 0, 0, cv2.BORDER_CONSTANT, value=(255, 255, 255)) if im.shape[0] < 300 else im[:300]
    cv2.putText(im, f.stem[:28], (5, 20), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 0, 0), 2)
    tiles.append(im)
while len(tiles) % 3: tiles.append(np.full_like(tiles[0], 255))
rows = [np.hstack(tiles[i:i + 3]) for i in range(0, len(tiles), 3)]
out = ROOT.parent / "work" / "12-tmp"
for k in range(0, len(rows), 5):
    cv2.imwrite(str(out / f"sheet{k // 5}.jpg"), np.vstack(rows[k:k + 5]))
print(len(fs))
