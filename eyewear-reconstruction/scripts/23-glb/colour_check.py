"""Colour check of the parts the owner circled (2026-12-17, owner: "hinge, screw colour check once again ... check all the
colour"). Median sRGB of small boxes in Bristol's shop photos (uncalibrated studio photos: a comparison, not a measured
colour) and in the viewer screenshot of the model. Boxes are given in a dated data block below with the picture they
belong to; each box is saved as a crop (results/23-glb/evidence/colour/<name>.png) so it can be checked by eye that it
sits on the right part. Writes results/23-glb/evidence/colour/colour_check.json.
Usage: python colour_check.py BOXES.json"""
import json, pathlib, sys
import numpy as np
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "results/23-glb/evidence/colour"; OUT.mkdir(parents=True, exist_ok=True)
boxes = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
res = {"date": "2026-12-17", "note": "median sRGB 0-255 of each box; photos uncalibrated", "boxes": []}
for b in boxes["boxes"]:
    img = Image.open(ROOT / b["picture"]).convert("RGB"); x0, y0, x1, y1 = b["box"]
    crop = img.crop((x0, y0, x1, y1)); a = np.asarray(crop).reshape(-1, 3)
    if b.get("stat") == "p95":                         # thin bright strokes (print letters): the bright end, by brightness
        lum = a.mean(axis=1); med = [int(v) for v in a[lum >= np.percentile(lum, 95)].mean(axis=0)]
    else:
        med = [int(v) for v in np.median(a, axis=0)]
    big = crop.resize((max(1, (x1 - x0) * 4), max(1, (y1 - y0) * 4)), Image.NEAREST); big.save(OUT / f"{b['name']}.png")
    res["boxes"].append({**b, "median_rgb": med})
    print(f"{b['name']:28s} {med}  ({b['picture'].split('/')[-1]} {b['box']})")
(OUT / "colour_check.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
