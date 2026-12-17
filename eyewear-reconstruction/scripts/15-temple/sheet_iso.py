"""Sheet of the true-side ISO overlays (results/15-temple/checks/bend_iso/), for checking root, axes and bend by eye."""
import json, pathlib
import cv2, numpy as np

D = pathlib.Path(__file__).resolve().parents[2] / "results/15-temple/checks/bend_iso"
R = json.loads((D / "bend_iso.json").read_text(encoding="utf-8"))
tiles = []
for r in R:
    if r["view"] != "true side":
        continue
    im = cv2.imread(str(D / f'{r["spec"].replace(" ", "_").replace("#", "")}.jpg'))
    t = cv2.resize(im, (1200, int(im.shape[0] * 1200 / im.shape[1])))
    v = r["temples"]["single"]
    cv2.putText(t, f'{r["product_id"]} r_iso {v.get("r_iso")} e {v.get("e_px_root_minus_x0")}', (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 1.1, (0, 120, 0), 3)
    tiles.append(np.vstack([t, np.full((10, 1200, 3), 255, np.uint8)]))
cv2.imwrite(str(D / "sheet_true_side.jpg"), np.vstack(tiles))
print(len(tiles))
