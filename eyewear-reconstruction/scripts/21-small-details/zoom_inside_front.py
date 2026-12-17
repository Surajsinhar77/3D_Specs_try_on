"""Part 9 inspection pictures (2026-12-17, owner's "yes continue" to 21-small-details.md 8), all NOT resized:
A. EyeBuyDirect INSIDE view (21): the upper band where the inner temples show (logos, model text, compliance marks,
   the hinge pieces; CORRECTED 2026-12-17: this "inside" photo is a front-top view with the arms folded,
   results/view-label-corrections.json): from 30 px above the topmost frame pixel (grey <= 180) to 30 % of the image
   height below it, full width. -> evidence/inside/<product_id>.png, sheets inside-sheet-<n>.png (3 per sheet).
B. FRONT photo (29): both endpieces = the outer 22 % of the frame box width on each side, full box height (+20 px).
   -> evidence/front-ends/<product_id>.png (wearer-right end | wearer-left end, side by side), sheets of 4.
Frame box = all pixels with grey <= 180 (as the front part's cut). INTERNAL R&D ONLY (shop photos)."""
import json, pathlib
import cv2, numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
EV = ROOT / "results/21-small-details/evidence"
(EV / "inside").mkdir(parents=True, exist_ok=True); (EV / "front-ends").mkdir(parents=True, exist_ok=True)
sizes = {}
for sz in (ROOT / "data").glob("shop-frames*/*/*/sizes.json"):
    j = json.loads(sz.read_text(encoding="utf-8")); sizes[j["product_name"]] = (j, sz.parent)


def label(img, text, width):
    img = cv2.copyMakeBorder(img, 36, 0, 0, max(0, width - img.shape[1]), cv2.BORDER_CONSTANT, value=(255, 255, 255))
    cv2.putText(img, text, (6, 26), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 0, 0), 2)
    return img


def box(g):
    ys, xs = np.nonzero(g <= 180)
    return int(xs.min()), int(xs.max()), int(ys.min()), int(ys.max())


ins, fro, index = [], [], {"inside": [], "front_ends": []}
for f in json.loads((ROOT / "results/13-front/front-29.json").read_text(encoding="utf-8"))["records"]:
    s, d = sizes[f["spec"]]; pid = s["product_id"]
    inside = next((p for p in s["photos"] if p["view"].startswith("inside")), None)
    if inside:
        img = cv2.imread(str(d / inside["file"])); h = img.shape[0]
        x0, x1, y0, y1 = box(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY))
        a, b = max(0, y0 - 30), min(h, y0 + int(0.30 * h))
        strip = img[a:b].copy(); cv2.imwrite(str(EV / "inside" / f"{pid}.png"), strip)
        ins.append(label(strip, f"{pid}  inside view {inside['file']}  rows {a}-{b}, not resized", 2400))
        index["inside"].append({"product_id": pid, "spec": f["spec"], "file": inside["file"], "rows": [a, b]})
    img = cv2.imread(f["front_photo"]); H, W = img.shape[:2]
    x0, x1, y0, y1 = box(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)); bw = int(0.22 * (x1 - x0))
    ya, yb = max(0, y0 - 20), min(H, y1 + 20)
    left_img = img[ya:yb, max(0, x0 - 20):x0 + bw]; right_img = img[ya:yb, x1 - bw:min(W, x1 + 20)]
    sep = np.full((yb - ya, 12, 3), (0, 0, 255), np.uint8)
    pair = np.hstack([left_img, sep, right_img]); cv2.imwrite(str(EV / "front-ends" / f"{pid}.png"), pair)
    fro.append(label(pair, f"{pid} front ends (photo-left | photo-right), not resized", 1400))
    index["front_ends"].append({"product_id": pid, "spec": f["spec"], "file": pathlib.Path(f["front_photo"]).name,
                                "rows": [ya, yb], "end_width_px": bw})
for i in range(0, len(ins), 3):
    cv2.imwrite(str(EV / f"inside-sheet-{i // 3 + 1}.png"), np.vstack(ins[i:i + 3]))
for old in EV.glob("front-sheet-*.png"):
    old.unlink()
# 2 per sheet (amended 2026-12-17: 4 per sheet were shown shrunk by the viewer; a verdict needs full size, mistake 41)
for i in range(0, len(fro), 2):
    blk = fro[i:i + 2]; w = max(x.shape[1] for x in blk)
    blk = [cv2.copyMakeBorder(x, 0, 0, 0, w - x.shape[1], cv2.BORDER_CONSTANT, value=(255, 255, 255)) for x in blk]
    cv2.imwrite(str(EV / f"front-sheet-{i // 2 + 1}.png"), np.vstack(blk))
(EV / "inspection_index.json").write_text(json.dumps(index, indent=1), encoding="utf-8")
print(len(ins), "inside strips;", len(fro), "front-end pairs")
