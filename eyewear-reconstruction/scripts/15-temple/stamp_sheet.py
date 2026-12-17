"""Temple check 3 (2026-12-15): crops of the far temple's inner side (where the size stamp is printed) from each
EyeBuyDirect side photo, enlarged 2x, for reading by eye. Uses the far temple line from
results/14-hinge/side/side_measure.json. Writes results/15-temple/checks/stamps_1..3.jpg."""
import json, pathlib
import cv2, numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "results/15-temple/checks"
S = {r["spec"]: r for r in json.loads((ROOT / "results/14-hinge/side/side_measure.json").read_text(encoding="utf-8"))}
tiles = []
for sz in sorted((ROOT / "data").glob("shop-frames*/eyebuydirect/*/sizes.json")):
    j = json.loads(sz.read_text(encoding="utf-8")); r = S[j["product_name"]]
    p = [x for x in j["photos"] if x["view"] == "side"][0]
    img = cv2.imread(str(sz.parent / p["file"]))
    x0, x1 = r["object_x"]; L = x1 - x0; a, b, _ = r["far_line"]; band = r["far_band_px"]
    xa, xb = x0 + int(0.15 * L), x0 + int(0.62 * L)
    ya = int(min(a * xa + b, a * xb + b) - 1.3 * band); yb = int(max(a * xa + b, a * xb + b) + 1.3 * band)
    c = img[max(0, ya):yb, xa:xb]
    c = cv2.resize(c, (1800, int(c.shape[0] * 1800 / c.shape[1])))
    cv2.putText(c, j["product_name"], (8, 32), cv2.FONT_HERSHEY_SIMPLEX, 1.1, (0, 0, 255), 3)
    tiles.append(np.vstack([c, np.full((10, 1800, 3), 255, np.uint8)]))
for s in range(0, len(tiles), 7):
    cv2.imwrite(str(OUT / f"stamps_{s // 7 + 1}.jpg"), np.vstack(tiles[s:s + 7]))
print(len(tiles))
