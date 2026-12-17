"""Arm (temple) SIDE PROFILE from the shop's side photo (2026-12-17, owner's review: "the shape of the temple arm is not
correct, in original it is curve but in the 3d it is straight").

What it gives: the SHAPE of the near arm seen from the side (top edge and bottom edge along the arm), as RATIOS only:
positions as fractions of each arm segment (front face -> bend, bend -> tip end) and edge distances as fractions of the
arm's own height near the hinge. No millimetre comes from pixels (rule: photo = shape only, sizes from data). The GLB
build scales the ratios onto the model's existing arm (part 4 centre line, part 5 arm height).

Method (general; no frame name in the code):
1. side photo = the photo whose data label is "side" in the frame's sizes.json (labels can be wrong: the overlay picture
   written here must be looked at).
2. dark mask = grey < (background + darkest 5 %) / 2 (needs a frame darker than its background; otherwise refused).
3. front end = the end of the object with the larger dark height (the front is taller than the arm).
4. the NEAR arm = the LOWEST dark run at 80 % of the object length from the front, followed column by column (overlap) to
   both ends. Assumption checked only by the overlay picture.
5. an edge value is kept only if it lies within TOL px of the straight-line forecast from the last 30 kept values
   (walking from the tip end to the front): rims, pads and the far arm that touch the arm near the front are dropped;
   dropped stretches are filled by straight lines between kept values, and held flat at the front end.
6. bend = the break point of the best two-segment straight fit to the arm's centre line (least squares).
7. edge distances are measured across each segment (vertical distance x cos(segment angle)).
Output: results/23-glb/arm-profiles.json (one record per frame) and evidence/arm-profile-<id>.png (overlay).
Usage: python arm_profile.py <product_id> [<product_id> ...]"""
import json, pathlib, sys
import numpy as np
from PIL import Image, ImageDraw

ROOT = pathlib.Path(__file__).resolve().parents[2]
DATA = ROOT / "data/shop-frames"
OUT = ROOT / "results/23-glb/arm-profiles.json"
EVID = ROOT / "results/23-glb/evidence"
TOL = 6          # px: an edge more than this off its forecast is "something else touching the arm"
STATIONS = 41    # samples per segment
GAP = 20         # px: a dropped stretch longer than this ends the kept edge (found 2026-12-17 on Bristol: a far-rim value
                 # 140 px beyond the drop set the filled top 10 px too high)


def find_frame(pid):
    for f in DATA.glob("*/*/sizes.json"):
        d = json.loads(f.read_text(encoding="utf-8"))
        if str(d.get("product_id", "")) == pid or f.parent.name.endswith("-" + pid):
            return f.parent, d
    raise SystemExit(f"no frame folder for {pid}")


def runs(col):
    """dark runs (start, end) in one column"""
    d = np.diff(np.concatenate([[0], col.astype(np.int8), [0]]))
    return list(zip(np.where(d == 1)[0], np.where(d == -1)[0] - 1))


def keep_by_forecast(xs, vals):
    """walk from the tip end to the front; keep a value only if it is within TOL of the linear forecast"""
    kept = np.full(len(vals), False)
    hx, hv = [], []
    for i, (x, v) in enumerate(zip(xs, vals)):
        if hx and abs(x - hx[-1]) > GAP:        # after a long dropped stretch nothing is kept (it is not the arm's edge)
            break
        if len(hx) < 10:
            ok = True
        else:
            a, b = np.polyfit(hx[-30:], hv[-30:], 1)
            ok = abs(v - (a * x + b)) <= TOL
        if ok:
            kept[i] = True; hx.append(x); hv.append(v)
    return kept


def fill(xs, vals, kept):
    """straight lines between kept values; held flat beyond the last kept value"""
    kx, kv = xs[kept], vals[kept]; o = np.argsort(kx)
    return np.interp(xs, kx[o], kv[o])


def two_segment(px, py):
    """break index of the best two-segment straight fit (each segment its own least-squares line)"""
    best = None
    for k in range(10, len(px) - 10):
        e = 0.0
        for sl in (slice(0, k + 1), slice(k, len(px))):
            A = np.vstack([px[sl], np.ones(len(px[sl]))]).T
            r = np.linalg.lstsq(A, py[sl], rcond=None)[1]
            e += float(r[0]) if len(r) else 0.0
        if best is None or e < best[0]:
            best = (e, k)
    return best[1]


def profile(pid):
    folder, sizes = find_frame(pid)
    side = [p for p in sizes.get("photos", []) if p.get("view") == "side"]
    if not side:
        return {"product_id": pid, "status": "no side photo"}
    pic = folder / side[0]["file"]
    g = np.asarray(Image.open(pic).convert("L")).astype(float)
    border = np.concatenate([g[:5].ravel(), g[-5:].ravel(), g[:, :5].ravel(), g[:, -5:].ravel()])
    bg, dark5 = float(np.median(border)), float(np.percentile(g, 5))
    if bg - dark5 < 80:
        return {"product_id": pid, "status": "refused: frame not darker than background", "picture": pic.relative_to(ROOT).as_posix()}
    m = g < (bg + dark5) / 2
    cols = np.where(m.any(axis=0))[0]; x0, x1 = int(cols.min()), int(cols.max())
    n = x1 - x0
    h_left = max(int(m[:, x].sum()) for x in range(x0, x0 + n // 10))
    h_right = max(int(m[:, x].sum()) for x in range(x1 - n // 10, x1 + 1))
    front_left = h_left > h_right
    step = -1 if front_left else 1                              # walking direction from the tip end to the front
    xs_all = np.arange(x1, x0 - 1, -1) if front_left else np.arange(x0, x1 + 1)
    # near arm at 80 % from the front: the lowest run
    xs80 = int(x0 + 0.8 * n) if front_left else int(x1 - 0.8 * n)
    r80 = max(runs(m[:, xs80]), key=lambda r: r[1])
    trace = {xs80: r80}
    for direction in (1, -1):                                   # follow by overlap both ways
        prev, x = r80, xs80 + direction
        while x0 <= x <= x1:
            cand = [r for r in runs(m[:, x]) if r[0] <= prev[1] and r[1] >= prev[0]]
            if not cand:
                break
            r = max(cand, key=lambda r: min(r[1], prev[1]) - max(r[0], prev[0]))
            trace[x] = r; prev = r; x += direction
    xs = np.array(sorted(trace, reverse=front_left))            # from the tip end to the front
    top = np.array([trace[x][0] for x in xs], float); bot = np.array([trace[x][1] for x in xs], float)
    kt, kb = keep_by_forecast(xs, top), keep_by_forecast(xs, bot)
    topf, botf = fill(xs, top, kt), fill(xs, bot, kb)
    # front face of the arm band: the column where the trace ends at the front (the end-piece face)
    face_x, tip_x = int(xs[-1]), int(xs[0])
    # bend from the centre line (kept columns of both edges only)
    both = kt & kb
    order = np.argsort(xs[both] * (-1 if front_left else 1))[::-1]   # from the front to the tip
    cx, cy = xs[both][order].astype(float), ((top + bot) / 2)[both][order]
    kb_i = two_segment(cx, cy); bend = (float(cx[kb_i]), float(cy[kb_i]))
    A = np.vstack([cx[:kb_i + 1], np.ones(kb_i + 1)]).T; s1 = np.linalg.lstsq(A, cy[:kb_i + 1], rcond=None)[0]
    A = np.vstack([cx[kb_i:], np.ones(len(cx) - kb_i)]).T; s2 = np.linalg.lstsq(A, cy[kb_i:], rcond=None)[0]
    # reference polyline: front face -> bend -> tip end, on the two fitted lines
    P0 = (float(face_x), float(s1[0] * face_x + s1[1])); P1 = (bend[0], float(s1[0] * bend[0] + s1[1]))
    P2 = (float(tip_x), float(s2[0] * tip_x + s2[1]))

    def edges_at(x):
        i = int(np.argmin(np.abs(xs - x))); return topf[i], botf[i]

    def walk(px, py, nx, ny):
        """distance from (px, py) along (nx, ny) to the first light pixel (0 if the start is not dark)"""
        d = 0.0
        while d < 400:
            x, y = int(round(px + d * nx)), int(round(py + d * ny))
            if not (0 <= y < m.shape[0] and 0 <= x < m.shape[1]) or not m[y, x]:
                return d
            d += 0.5
        return d

    segs, recs = [(P0, P1, s1[0]), (P1, P2, s2[0])], []
    for si, (A0, A1, slope) in enumerate(segs):
        c = 1.0 / np.hypot(1.0, slope)                          # cos of the segment angle
        L = np.hypot(A1[0] - A0[0], A1[1] - A0[1]); ux, uy = (A1[0] - A0[0]) / L, (A1[1] - A0[1]) / L
        nx, ny = (uy, -ux) if front_left else (-uy, ux)          # across the arm, pointing up in the picture
        for f in np.linspace(0, 1, STATIONS):
            x = A0[0] + f * (A1[0] - A0[0]); yl = A0[1] + f * (A1[1] - A0[1])
            i = int(np.argmin(np.abs(xs - x))); mt, mb = bool(kt[i]), bool(kb[i])
            if mt and mb:
                # clean stretch: measured ACROSS the arm (2026-12-17: the first version measured up and down the pixel
                # column, which past the bend mixes stations; at the rounded tip end it gave a negative bottom)
                up, dn, how = walk(x, yl, nx, ny), walk(x, yl, -nx, -ny), "across the arm"
            else:
                t, b = edges_at(x); up, dn, how = (yl - t) * c, (b - yl) * c, "column, filled edge"
            recs.append({"segment": si, "fraction": round(float(f), 4), "up_px": float(up), "down_px": float(dn),
                         "x": float(x), "measured_top": mt, "measured_bottom": mb, "how": how})
    # reference height: median arm height over the first 40 % of the first segment, measured columns only (first tried
    # 10-30 %: on Bristol that stretch is covered by the rim and pads behind the arm, so nothing there is measured)
    ref = [r["up_px"] + r["down_px"] for r in recs if r["segment"] == 0 and r["fraction"] <= 0.4 and r["measured_top"] and r["measured_bottom"]]
    share_t = float(kt.mean()); share_b = float(kb.mean())
    # overlay for the eye check (written first, also when the trace is refused)
    im = Image.open(pic).convert("RGB"); d = ImageDraw.Draw(im)
    for x, t, b, okt, okb in zip(xs, topf, botf, kt, kb):
        d.rectangle([int(x), int(t) - 1, int(x), int(t) + 1], fill=(0, 200, 0) if okt else (255, 140, 0))
        d.rectangle([int(x), int(b) - 1, int(x), int(b) + 1], fill=(0, 200, 0) if okb else (255, 140, 0))
    d.line([P0, P1, P2], fill=(220, 0, 0), width=2)
    for P in (P0, P1, P2):
        d.ellipse([P[0] - 8, P[1] - 8, P[0] + 8, P[1] + 8], outline=(220, 0, 0), width=3)
    EVID.mkdir(parents=True, exist_ok=True); ov = EVID / f"arm-profile-{pid}.png"; im.save(ov)
    if len(ref) < 3:
        return {"product_id": pid, "status": "refused: arm near the hinge not measurable", "picture": pic.relative_to(ROOT).as_posix(),
                "overlay": ov.relative_to(ROOT).as_posix(), "measured_share_top": round(share_t, 3), "measured_share_bottom": round(share_b, 3)}
    h0 = float(np.median(ref))
    for r in recs:
        r["up"] = round(r["up_px"] / h0, 4); r["down"] = round(r["down_px"] / h0, 4)
    heights = [r["up"] + r["down"] for r in recs if r["segment"] == 0]
    # arm SKELETON from the same trace (2026-12-17, owner's "yes do it" after 23-glb.md 16): where the arm bends (share of
    # the front-face -> tip path) and how far the drop turns down from the straight part. Tested on Bristol: these values
    # predict the closed-arm text cut of the folded photo (24 renders, 23-glb.md 16); the part 4 population guess does not.
    d0, d1 = (P1[0] - P0[0], P1[1] - P0[1]), (P2[0] - P1[0], P2[1] - P1[1])
    drop = np.degrees(np.arctan2(d0[0] * d1[1] - d0[1] * d1[0], d0[0] * d1[0] + d0[1] * d1[1])) * (1 if front_left else -1)
    frac = float(np.hypot(*d0) / (np.hypot(*d0) + np.hypot(*d1)))
    skeleton = {"bend_fraction_of_path": round(frac, 4), "drop_deg": round(float(drop), 2),
                "label": "PHOTO-DERIVED ESTIMATE (side photo trace; angled view, foreshortening not corrected; supported on Bristol by the closed-arm text cut of the folded photo, 23-glb.md 16)"}
    return {"product_id": pid, "status": "traced", "picture": pic.relative_to(ROOT).as_posix(), "view_label": side[0]["view"],
            "skeleton": skeleton,
            "front_on_left": front_left, "threshold": round((bg + dark5) / 2, 1),
            "points_px": {"front_face": P0, "bend": P1, "tip_end": P2},
            "bend_fraction_of_photo_path": round(float(np.hypot(P1[0] - P0[0], P1[1] - P0[1]) /
                                                 (np.hypot(P1[0] - P0[0], P1[1] - P0[1]) + np.hypot(P2[0] - P1[0], P2[1] - P1[1]))), 4),
            "reference_height_px": round(h0, 2), "measured_share_top": round(share_t, 3), "measured_share_bottom": round(share_b, 3),
            "segment0_height_ratio_min_max": [round(min(heights), 3), round(max(heights), 3)],
            "overlay": ov.relative_to(ROOT).as_posix(),
            "label": "PHOTO SHAPE (side photo, near arm; ratios only, scaled onto the model's arm; angled view: foreshortening not corrected; dropped edge stretches filled by straight lines)",
            "stations": recs}


if __name__ == "__main__":
    old = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {"what": __doc__.split("\n")[0], "frames": {}}
    for pid in sys.argv[1:]:
        r = profile(pid); old["frames"][pid] = r
        print(pid, r["status"], {k: r[k] for k in ("front_on_left", "bend_fraction_of_photo_path", "reference_height_px",
                                                   "measured_share_top", "measured_share_bottom", "segment0_height_ratio_min_max") if k in r})
    OUT.write_text(json.dumps(old, indent=1), encoding="utf-8")
