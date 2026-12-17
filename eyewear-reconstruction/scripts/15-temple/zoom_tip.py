"""Zoom (4x) on the tip-end border of a Zenni side photo (left 160 px, lower half) and print the gap in px between
the frame and the left border, per row band. Arg: product id."""
import json, sys, pathlib
import cv2, numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
pid = sys.argv[1]
sz = next((ROOT / "data").glob(f"shop-frames/zenni/zenni-{pid}/sizes.json"))
j = json.loads(sz.read_text(encoding="utf-8")); p = [x for x in j["photos"] if x["view"] == "side"][0]
img = cv2.imread(str(sz.parent / p["file"])); H, W = img.shape[:2]
bg = np.median(np.concatenate([img[0], img[-1], img[:, 0], img[:, -1]]), axis=0)
obj = np.linalg.norm(img.astype(float) - bg, axis=2) > 60
cols = np.nonzero(obj.any(axis=0))[0]
print("leftmost object column:", int(cols.min()), "of width", W)
for d in (30, 45, 60):
    print(f"columns 0..2 with distance > {d}:", int((np.linalg.norm(img[:, :3].astype(float) - bg, axis=2) > d).sum()), "px")
c = img[H // 2:, :160]
cv2.imwrite(str(ROOT / f"results/15-temple/checks/zoom_tip_{pid}.jpg"), cv2.resize(c, None, fx=4, fy=4, interpolation=cv2.INTER_NEAREST))
