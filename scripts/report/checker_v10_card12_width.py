"""Checker v10: card #12's width at r22's own scale. r22 (B.1) found 3 card edges on card #12 (top,
bottom, left; results/realframe/card/edges_012.json) and said the right edge is under the hand. This
script finds a right edge (strongest light-to-dark grey step per row, x 760..790, rows 40..62, i.e.
above the right lens, sub-pixel by a parabola; straight-line fit), takes the corners with r22's top
and left lines, and gives the card's top width in px and in mm at r22's similarity scale
(0.390488 mm/px, results/realframe/ref_uncertainty_v1.json card012_check.mm_per_px), against the
ASSUMED ID-1 width 85.60 mm. Own code, reads only.
Usage: python card12_width.py PHOTO EDGES_012.json"""
import json, sys
import cv2
import numpy as np

im = cv2.GaussianBlur(cv2.imread(sys.argv[1], cv2.IMREAD_GRAYSCALE).astype(float), (5, 5), 1.0)
E = json.load(open(sys.argv[2], encoding="utf-8"))["sides"]
SIM = 0.390488096141712

pts = []
for y in range(40, 63):
    row = im[y, 760:790]
    g = row[2:] - row[:-2]
    i = int(np.argmin(g))
    a, b, c = g[i - 1], g[i], g[i + 1]
    off = 0.5 * (a - c) / (a - 2 * b + c)
    pts.append((760 + i + 1 + off, y, float(g[i])))
P = np.array([(p[0], p[1]) for p in pts])
m = P.mean(axis=0)
_, _, vt = np.linalg.svd(P - m)
d = vt[0] if vt[0][1] > 0 else -vt[0]
rms = float(np.sqrt(np.mean(((P - m) @ vt[1]) ** 2)))


def L(c, dd):
    return np.cross([c[0], c[1], 1.0], [c[0] + dd[0], c[1] + dd[1], 1.0])


def X(l1, l2):
    p = np.cross(l1, l2)
    return p[:2] / p[2]


top, left, right = L(E["top"]["c"], E["top"]["d"]), L(E["left"]["c"], E["left"]["d"]), L(m, d)
TL, TR = X(top, left), X(top, right)
w = float(np.linalg.norm(TR - TL))
ang = np.degrees(np.arccos(abs(float(np.dot(d, E["left"]["d"])))))
print(f"right edge: {len(P)} rows (y 40..62), x {P[:,0].min():.1f}..{P[:,0].max():.1f}, step {min(p[2] for p in pts):.0f}..{max(p[2] for p in pts):.0f} grey levels, line rms {rms:.2f} px, {ang:.1f} deg off parallel to r22's left edge")
print(f"corners with r22's top and left lines: TL ({TL[0]:.1f}, {TL[1]:.1f}), TR ({TR[0]:.1f}, {TR[1]:.1f})")
print(f"card top width {w:.1f} px = {w*SIM:.2f} mm at r22's scale, ID-1 85.60 mm: {(w*SIM/85.60-1)*100:+.2f}%")
