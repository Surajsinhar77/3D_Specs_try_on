"""Dependency review (2026-12-15): in the straight part (40-55 %) of each measured true side view, find the thin light
line inside the dark band (per column: brightest row between 8 % and 60 % of the band from the top, must be a local
ridge brighter than the band median by > 15 grey levels), and report the strip above it as a share of the band.
If the strip is the far temple (confirmed on #125221 by its texture), the near temple's height = band - strip."""
import json, pathlib, statistics as st
import cv2, numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
I = json.loads((ROOT / "results/15-temple/checks/bend_iso/bend_iso.json").read_text(encoding="utf-8"))
T = {r["spec"]: r for r in json.loads((ROOT / "results/15-temple/temple-29.json").read_text(encoding="utf-8"))["records"]}
for b in I:
    if b["spec"] not in T or T[b["spec"]]["checks"]["status"] != "measured":
        continue
    img = cv2.imread(b["photo"]); g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(float)
    if b["flipped"]:
        img = img[:, ::-1]; g = g[:, ::-1]
    bg = np.median(np.concatenate([img[0], img[-1], img[:, 0], img[:, -1]]), axis=0)
    obj = np.linalg.norm(img.astype(float) - bg, axis=2) > 60
    xs = np.nonzero(obj.any(axis=0))[0]; x0, x1 = xs.min(), xs.max(); L = x1 - x0
    shares, found = [], 0
    for x in range(x0 + int(0.40 * L), x0 + int(0.55 * L)):
        ys = np.nonzero(obj[:, x])[0]
        if len(ys) < 10:
            continue
        top, bot = ys.min(), ys.max(); h = bot - top + 1
        a, z = top + int(0.08 * h), top + int(0.60 * h)
        col = g[a:z, x]
        if len(col) < 3:
            continue
        k = int(np.argmax(col)); med = float(np.median(g[top:bot + 1, x]))
        if col[k] - med > 15:
            found += 1; shares.append((a + k - top) / h)
    t = T[b["spec"]]["right"]["temple_height"]["value"]
    if shares:
        sh = st.median(shares)
        print(f'{b["product_id"]:8s} line found in {found} columns; strip = {sh:.2f} of the band; temple height {t} mm '
              f'-> near temple alone {t * (1 - sh):.1f} mm IF the strip is the far temple')
    else:
        print(f'{b["product_id"]:8s} no line found')
