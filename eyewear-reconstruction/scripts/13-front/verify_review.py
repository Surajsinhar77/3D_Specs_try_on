"""Check the owner's pasted review (2026-12-15). Read-only; prints only.
1. model lens-centre distance - (A + DBL) vs check-12 gap difference.
2. Uniform scale from the centre distance s = (A + DBL) / centre_px: visible A, B and the implied inset per
   side (horizontal and vertical) - physics: insets >= 0 and similar if the idea is right.
3. Romy 350 deg ray at thresholds 140..220; Aura / Effect smallest nose-side rim.
"""
import json, sys, math
from pathlib import Path
import cv2, numpy as np
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts/12-lens"))
import remove_arm as ra
F = {r["spec"]: r for r in json.loads((ROOT / "results/13-front/front-29.json").read_text(encoding="utf-8"))["records"]}
L = {r["spec"]: r for r in json.loads((ROOT / "results/12-lens/lens-29.json").read_text(encoding="utf-8"))["records"]}

def box(m):
    ys, xs = np.nonzero(m); return xs.min(), xs.max(), ys.min(), ys.max()

d1, ih, iv = [], [], []
print("spec | centre diff vs gap diff | uniform s: A_vis B_vis inset_h inset_v")
for name, r in L.items():
    f = F[name]; A = r["lens_width"]["value"]; B = r["lens_height"]["value"]; DBL = r["lens_position"]["gap_between_lenses_bridge"]["value"]
    cR, cL = f["lens_centres_mm"]["right"], f["lens_centres_mm"]["left"]
    cdiff = (cL[0] - cR[0]) - (A + DBL); gdiff = f["checks"]["12_bridge_gap_vs_seller"]["diff_mm"]
    d1.append(abs(cdiff - gdiff))
    g = cv2.cvtColor(cv2.imread(r["front_photo"]), cv2.COLOR_BGR2GRAY)
    _, mr, ml = ra.openings(g); _, cr, _ = ra.clean(mr, True); _, cl, _ = ra.clean(ml, False)
    if name == "Surrey":
        cl = None
    bR = box(cr); wR = bR[1] - bR[0] + 1; hR = bR[3] - bR[2] + 1
    xR = (bR[0] + bR[1]) / 2
    if cl is not None:
        bL = box(cl); xL = (bL[0] + bL[1]) / 2; wL = bL[1] - bL[0] + 1; hL = bL[3] - bL[2] + 1
    else:  # Surrey: left lens unusable; inner edge of left opening + right width
        bL = box(ml); wL, hL = wR, hR; xL = bL[0] + wR / 2
    s = (A + DBL) / (xL - xR)
    Av = s * (wR + wL) / 2; Bv = s * (hR + hL) / 2
    ih.append((A - Av) / 2); iv.append((B - Bv) / 2)
    print(f"{name[:26]:26s} {cdiff:6.2f} {gdiff:6.2f} | {Av:6.2f} {Bv:6.2f} {ih[-1]:6.2f} {iv[-1]:6.2f}")
print(f"max |centre diff - gap diff| = {max(d1):.3f} mm")
ih, iv = np.array(ih), np.array(iv)
print(f"inset horizontal per side: median {np.median(ih):.2f} range {ih.min():.2f}..{ih.max():.2f}, negative {int((ih<0).sum())}")
print(f"inset vertical per side:   median {np.median(iv):.2f} range {iv.min():.2f}..{iv.max():.2f}, negative {int((iv<0).sum())}")
print(f"|h - v| median {np.median(np.abs(ih-iv)):.2f}")

# 3. Romy ray 350 at thresholds
r = L["Romy"]; img = cv2.imread(r["front_photo"]); g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
sx = F["Romy"]["anchor"]["mm_per_px_x"]
for T in (140, 160, 180, 200, 220):
    ra.CUT = T
    o = ra.openings(g)
    if o is None:
        print("Romy T", T, "no openings"); continue
    _, mr, _ = o; _, cr, _ = ra.clean(mr, True)
    x0, x1, y0, y1 = box(cr); c = ((x0 + x1) / 2, (y0 + y1) / 2); a = math.radians(350)
    t = 0
    while True:
        t += 0.5; x = int(round(c[0] + math.cos(a) * t)); y = int(round(c[1] - math.sin(a) * t))
        if not cr[y, x]:
            break
    print(f"Romy T{T}: lens edge at x={x}, y={y}, lens half-width along ray {t*sx:.2f} mm")
ra.CUT = 180
for n in ("Aura", "Effect", "Romy"):
    f = F[n]
    near = [x["rim_mm"] for k in ("right_lens", "left_lens") for x in f["rim_all_around"][k]
            if (k == "right_lens" and (x["deg"] >= 300 or x["deg"] <= 60)) or (k == "left_lens" and 120 <= x["deg"] <= 240)]
    near = [v for v in near if not isinstance(v, str)]
    print(f"{n}: smallest nose-side rim {min(near):.2f} mm")
