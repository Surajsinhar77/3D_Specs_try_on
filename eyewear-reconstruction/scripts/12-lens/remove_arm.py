"""Item 12 lens: remove the temple arm seen through the lens opening.

Fixed rules (set before the run, not tuned on results):
- opening = bright pixels (grey > 180) not touching the photo border; two largest, one each side of
  the frame centre.
- arm = dent on the OUTER (temple) side: part of (convex hull minus opening) whose area is at least
  0.5% of the hull and whose centre lies on the temple side of the opening's centre. Holes inside the
  opening are filled too. Nose-side dents are kept (real shape).
- no millimetres from pixels: outlines normalised to their own box; mm only from seller numbers.
Checks: left vs mirrored right (100*(1-IoU)) before/after; predicted lens height
B_pred = seller A * (box height / box width) against seller B, before/after.
Writes: results/12-lens/ (json + one overlay per spec).
"""
import json, sys
from pathlib import Path
import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "results" / "lens-contours-29.json"
OUT = ROOT / "results" / "12-lens"
OUT.mkdir(parents=True, exist_ok=True)
CUT, DENT = 180, 0.005


def openings(gray):
    bright = (gray > CUT).astype(np.uint8)
    n, lab, st, cen = cv2.connectedComponentsWithStats(bright, 8)
    h, w = gray.shape
    dark = np.where(gray <= CUT)
    cx = (dark[1].min() + dark[1].max()) / 2
    cand, small = [], []
    for i in range(1, n):
        x, y, bw, bh, a = st[i]
        if x == 0 or y == 0 or x + bw >= w or y + bh >= h or a < 0.0002 * h * w:
            continue
        small.append((a, i, cen[i][0]))
        if a >= 0.005 * h * w:
            cand.append((a, i, cen[i][0]))
    L = max([c for c in cand if c[2] > cx], default=None)  # image right = wearer's left
    R = max([c for c in cand if c[2] < cx], default=None)
    if not L or not R:
        return None

    def join(main, temple_left):
        # Fix found by looking (Surrey): the arm can cut the opening in two. Join bright pieces on the
        # temple side that touch the main opening after growing it by 6% of its width (arm width).
        m = (lab == main[1]).astype(np.uint8)
        x, y, bw, bh, a = st[main[1]]
        k = max(3, int(0.06 * bw))
        grown = cv2.dilate(m, np.ones((2 * k + 1, 2 * k + 1), np.uint8))
        for a2, i2, c2x in small:
            if i2 == main[1]:
                continue
            side_ok = (c2x < cen[main[1]][0]) if temple_left else (c2x > cen[main[1]][0])
            if side_ok and (grown & (lab == i2)).any():
                m |= (lab == i2).astype(np.uint8)
        return m

    return cx, join(R, True), join(L, False)


def clean(m, temple_is_left_in_image):
    m = m.copy()
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    c = max(cs, key=cv2.contourArea)
    filled = np.zeros_like(m); cv2.drawContours(filled, [c], -1, 1, -1)  # fill holes
    hull = np.zeros_like(m); cv2.drawContours(hull, [cv2.convexHull(c)], -1, 1, -1)
    gap = ((hull == 1) & (filled == 0)).astype(np.uint8)
    n, lab, st, cen = cv2.connectedComponentsWithStats(gap, 8)
    ys, xs = np.nonzero(filled); ocx = xs.mean()
    out = filled.copy(); fixed = 0
    for i in range(1, n):
        if st[i][4] < DENT * hull.sum():
            continue
        on_temple = cen[i][0] < ocx if temple_is_left_in_image else cen[i][0] > ocx
        if on_temple:
            out[lab == i] = 1; fixed += 1
    return filled, out, fixed


def box_norm(m, size=256):
    ys, xs = np.nonzero(m)
    crop = m[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    return cv2.resize(crop * 255, (size, size), interpolation=cv2.INTER_AREA) > 127, \
        (ys.max() - ys.min() + 1) / (xs.max() - xs.min() + 1)


def mirror_err(a, b):
    b = b[:, ::-1]
    return 100 * (1 - (a & b).sum() / (a | b).sum())


def main():
    recs = json.loads(SRC.read_text(encoding="utf-8"))["records"]
    rows = []
    for r in recs:
        img = cv2.imread(r["source_image"])
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        o = openings(gray)
        sd = r["seller_dimensions_mm"]; A, B = sd["A_lens_width"], sd["B_lens_height"]
        if o is None:
            rows.append({"product": r["product"], "status": "FAIL: openings not found"}); continue
        cx, mr, ml = o
        fr, cr, nr = clean(mr, True)    # wearer's right lens on image left; temple further left
        fl, cl, nl = clean(ml, False)
        res = {"product": r["product"], "status": "ok", "seller_A": A, "seller_B": B,
               "dents_filled_right": nr, "dents_filled_left": nl}
        for tag, (a, b) in {"before": (fr, fl), "after": (cr, cl)}.items():
            na, ra = box_norm(a); nb, rb = box_norm(b)
            bp = A * (ra + rb) / 2
            res[tag] = {"mirror_err_pct": round(mirror_err(na, nb), 2),
                        "B_pred_mm": round(bp, 2), "B_err_mm": round(bp - B, 2) if B else None}
        for tag, m in (("right_lens_contour_uv", cr), ("left_lens_contour_uv", cl)):
            cs, _ = cv2.findContours(m.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
            c = max(cs, key=cv2.contourArea)
            c = cv2.approxPolyDP(c, 0.0025 * cv2.arcLength(c, True), True)[:, 0, :].astype(float)
            x0, y0 = c.min(0); x1, y1 = c.max(0)
            res[tag] = [[round((x - x0) / (x1 - x0), 4), round((y - y0) / (y1 - y0), 4)] for x, y in c]
        res["label"] = ("outline = visible lens opening with the temple arm removed (outer-side dents and "
                        "holes filled by straight hull lines: an estimate); no units; mm from seller only")
        if r["product"] == "Surrey":
            res["known_problem"] = ("right lens: arm reaches the bottom rim; strip beyond the arm is not "
                                    "bright, so the outer edge is cut straight (SEEN). Outline wrong there.")
        rows.append(res)
        ov = img.copy()
        for m, col in ((fr, (0, 0, 255)), (fl, (0, 0, 255)), (cr, (0, 200, 0)), (cl, (0, 200, 0))):
            cs, _ = cv2.findContours(m.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
            cv2.drawContours(ov, cs, -1, col, 2)
        cv2.imwrite(str(OUT / (r["product"].replace(" ", "_").replace("#", "") + "_overlay.jpg")), ov)
    (OUT / "remove_arm.json").write_text(json.dumps(rows, indent=1), encoding="utf-8")
    ok = [x for x in rows if x["status"] == "ok"]
    for x in rows:
        if x["status"] != "ok":
            print(x["product"], x["status"]); continue
        print(f'{x["product"][:30]:30s} dents R{x["dents_filled_right"]} L{x["dents_filled_left"]} '
              f'mirror {x["before"]["mirror_err_pct"]:6.2f} -> {x["after"]["mirror_err_pct"]:6.2f}  '
              f'B err {x["before"]["B_err_mm"]:6.2f} -> {x["after"]["B_err_mm"]:6.2f}')
    for tag in ("before", "after"):
        me = np.array([x[tag]["mirror_err_pct"] for x in ok]); be = np.abs([x[tag]["B_err_mm"] for x in ok])
        print(f'{tag}: n={len(ok)} mirror median {np.median(me):.2f} max {me.max():.2f} over8 {(me>8).sum()} | '
              f'|B err| median {np.median(be):.2f} max {be.max():.2f} within1mm {(be<=1).sum()} within0.5 {(be<=0.5).sum()}')


if __name__ == "__main__":
    main()
