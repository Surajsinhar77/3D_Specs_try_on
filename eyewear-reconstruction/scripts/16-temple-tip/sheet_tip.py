"""Sheet of the tip overlays (drop region crop) for checking by eye: red = measured sample, magenta = 'merged'."""
import json, pathlib
import cv2, numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
D = ROOT / "results/16-temple-tip"
iso = {r["spec"]: r for r in json.loads((ROOT / "results/15-temple/checks/bend_iso/bend_iso.json").read_text(encoding="utf-8"))}
tiles = []
for f in sorted(D.glob("*_tip.jpg")):
    spec = next(s for s in iso if s.replace(" ", "_").replace("#", "") == f.stem[:-4])
    t = iso[spec]["temples"]["single"]; bx, by = t["bend_px"]; ex, ey = t["end_px"]
    im = cv2.imread(str(f)); H, W = im.shape[:2]
    c = im[max(0, int(by) - 120):min(H, int(ey) + 60), max(0, int(bx) - 40):min(W, int(ex) + 30)]
    s = min(800 / c.shape[1], 500 / c.shape[0]); r = cv2.resize(c, (int(c.shape[1] * s), int(c.shape[0] * s)))
    tt = np.full((500, 800, 3), 255, np.uint8); tt[:r.shape[0], :r.shape[1]] = r
    cv2.putText(tt, spec[-10:], (6, 28), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 0, 0), 2)
    tiles.append(tt)
tiles += [np.full((500, 800, 3), 255, np.uint8)] * ((-len(tiles)) % 2)
cv2.imwrite(str(D / "tip_sheet.jpg"), np.vstack([np.hstack(tiles[i:i + 2]) for i in range(0, len(tiles), 2)]))
print(len(tiles))
