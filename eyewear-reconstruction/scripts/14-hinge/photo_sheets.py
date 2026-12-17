"""Hinge check 1 (2026-12-15): make contact sheets of zoomed crops so Claude can SEE whether the hinge shows in
each spec's side and inside photos. Read only on the data; writes results/14-hinge/sheets/*.jpg and crops.json.
Side view: crop the front end (the end where the dark frame is tallest), 45% of the width.
Inside view: crop the two outer ends (22% of the width each), rows 15% to 65%.
Also writes a sharpness number per crop (variance of the Laplacian on grey), for information only."""
import json, pathlib
import cv2
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "results" / "14-hinge" / "sheets"
OUT.mkdir(parents=True, exist_ok=True)
specs = sorted((ROOT / "data").glob("shop-frames*/*/*/sizes.json"))


def name(s):
    j = json.loads(s.read_text(encoding="utf-8"))
    return j.get("product_name", s.parent.name).replace("Black Square Eyeglasses ", "").replace("Black Square Glasses ", ""), j


def sharp(img):
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    return round(float(cv2.Laplacian(g, cv2.CV_64F).var()), 1)


def label(img, text):
    cv2.rectangle(img, (0, 0), (img.shape[1], 34), (255, 255, 255), -1)
    cv2.putText(img, text, (6, 26), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
    return img


def fit(img, w, h):
    s = min(w / img.shape[1], h / img.shape[0])
    r = cv2.resize(img, (int(img.shape[1] * s), int(img.shape[0] * s)), interpolation=cv2.INTER_AREA)
    c = np.full((h, w, 3), 255, np.uint8)
    c[:r.shape[0], :r.shape[1]] = r
    return c


def sheets(tiles, tag, cols, tw, th, per):
    for k in range(0, len(tiles), per):
        part = tiles[k:k + per]
        rows = []
        for i in range(0, len(part), cols):
            row = [fit(t, tw, th) for t in part[i:i + cols]]
            row += [np.full((th, tw, 3), 255, np.uint8)] * (cols - len(row))
            rows.append(np.hstack(row))
        cv2.imwrite(str(OUT / f"{tag}_{k // per + 1}.jpg"), np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 90])


side_tiles, inside_tiles, info = [], [], {}
for s in specs:
    n, j = name(s)
    for p in j["photos"]:
        f = s.parent / p["file"]
        if p["view"] == "side":
            img = cv2.imread(str(f)); H, W = img.shape[:2]
            dark = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) < 120
            colh = dark.sum(axis=0)
            left_front = colh[: W // 3].max() >= colh[-W // 3:].max()
            cw = int(W * 0.45)
            crop = img[:, :cw] if left_front else img[:, W - cw:]
            info.setdefault(n, {})["side"] = {"file": p["file"], "pixels": f"{W}x{H}", "front_end": "left" if left_front else "right", "sharpness": sharp(crop)}
            side_tiles.append(label(crop.copy(), n))
        elif p["view"].startswith("inside"):
            img = cv2.imread(str(f)); H, W = img.shape[:2]
            cw = int(W * 0.22); y0, y1 = int(H * 0.15), int(H * 0.65)
            a, b = img[y0:y1, :cw], img[y0:y1, W - cw:]
            info.setdefault(n, {})["inside"] = {"file": p["file"], "pixels": f"{W}x{H}", "sharpness_left_right": [sharp(a), sharp(b)]}
            inside_tiles.append(label(np.hstack([a, np.full((a.shape[0], 8, 3), 255, np.uint8), b]), n))

sheets(side_tiles, "side", 4, 600, 750, 8)
sheets(inside_tiles, "inside", 2, 1056, 560, 8)
(OUT / "crops.json").write_text(json.dumps(info, indent=1), encoding="utf-8")
print("side crops", len(side_tiles), "inside crops", len(inside_tiles), "sheets in", OUT)
