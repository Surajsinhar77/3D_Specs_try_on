"""Item 13 front: build the front for all 29 specs (rules in research/13-front.md section 8).
Writes results/13-front/front-29.json and one overlay per spec. mm only through the lens anchor
(seller A across, seller B up-down); never from the seller W; W only compared."""
import json, sys, math
from pathlib import Path
import cv2, numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "scripts/12-lens"))
import remove_arm as ra

lens = json.loads((ROOT / "results/12-lens/lens-29.json").read_text(encoding="utf-8"))["records"]
dchk = {d["spec"]: d for d in json.loads((ROOT / "results/13-front/data_check.json").read_text(encoding="utf-8"))}
OUT = ROOT / "results/13-front"
NM = "not measurable (photo cut)"
V = lambda v, u, s: {"value": v, "unit": u, "source": s}


def box(m):
    ys, xs = np.nonzero(m); return xs.min(), xs.max(), ys.min(), ys.max()


def build(r):
    img = cv2.imread(r["front_photo"]); g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY); H, Wp = g.shape
    A = r["lens_width"]["value"]; B = r["lens_height"]["value"]; DBL = r["lens_position"]["gap_between_lenses_bridge"]["value"]
    Ws = r["lens_position"]["total_front_width"]["value"]
    cx, mr, ml = ra.openings(g)
    _, cr, _ = ra.clean(mr, True); _, cl, _ = ra.clean(ml, False)
    est = []
    if r.get("lens_override") == "romy_candidate.candidate_mask":    # repaired right lens recorded in lens-29
        import romy_candidate
        _, cr = romy_candidate.candidate_mask(g); est.append("right lens: nose-side repair from lens-29 override")
    rx0, rx1, ry0, ry1 = box(cr)
    if r["spec"] == "Surrey":                       # left lens = right lens mirrored about the bridge centre
        lx0 = box(cl)[0]; mid = (rx1 + lx0) / 2
        cl = np.zeros_like(cr); ys, xs = np.nonzero(cr)
        xm = np.clip(np.round(2 * mid - xs).astype(int), 0, Wp - 1); cl[ys, xm] = 1
        cl = cv2.morphologyEx(cl, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8)); est.append("left lens mirrored")
    lx0, lx1, ly0, ly1 = box(cl)
    wpx = ((rx1 - rx0 + 1) + (lx1 - lx0 + 1)) / 2; hpx = ((ry1 - ry0 + 1) + (ly1 - ly0 + 1)) / 2
    # v2 (2026-12-15, owner's review, checked by verify_review.py): ONE uniform scale from the seller's lens
    # centre distance c = A + DBL (a symmetric groove inset does not move the centres). Same scale up-down.
    cpx = (lx0 + lx1) / 2 - (rx0 + rx1) / 2
    sx = sy = (A + DBL) / cpx
    mismatch = 100 * ((B / A) / (hpx / wpx) - 1)
    inset_h = (A - wpx * sx) / 2; inset_v = (B - hpx * sy) / 2
    frame = (g <= 180).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(frame, 8)
    big = 1 + int(np.argmax(st[1:, 4]))
    fr = (lab == big).astype(np.uint8)
    cs, _ = cv2.findContours(fr, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    oc = max(cs, key=cv2.contourArea)
    outer = np.zeros_like(fr); cv2.drawContours(outer, [oc], -1, 1, -1)
    ox0, ox1, oy0, oy1 = box(outer)
    cut = {"left": ox0 <= 2, "right": ox1 >= Wp - 3, "top": oy0 <= 2, "bottom": oy1 >= H - 3}
    # origin: bridge centre, lowest frame pixel of the top frame run in that column
    xm = int(round((rx1 + lx0) / 2)); col = fr[:, xm]; ys = np.nonzero(col)[0]
    run_end = ys[0]
    while run_end + 1 < H and col[run_end + 1]:
        run_end += 1
    oyb = run_end
    toMM = lambda x, y: (round(float((x - xm) * sx), 2), round(float((oyb - y) * sy), 2))
    # sizes
    fw = V(NM, "mm", "LENS ANCHOR") if (cut["left"] or cut["right"]) else V(round(float((ox1 - ox0 + 1) * sx), 2), "mm", "LENS ANCHOR")
    fh = V(NM, "mm", "LENS ANCHOR") if (cut["top"] or cut["bottom"]) else V(round(float((oy1 - oy0 + 1) * sy), 2), "mm", "LENS ANCHOR")

    def side_rim(lmask, side):
        x0, x1, y0, y1 = box(lmask); yc = (y0 + y1) // 2; row = outer[yc]; xs = np.nonzero(row)[0]
        if side == "R":
            return NM if cut["left"] else round(float((x0 - xs.min()) * sx), 2)
        return NM if cut["right"] else round(float((xs.max() - x1) * sx), 2)

    rimR, rimL = side_rim(cr, "R"), side_rim(cl, "L")

    def rays(lmask):
        x0, x1, y0, y1 = box(lmask); c = ((x0 + x1) / 2, (y0 + y1) / 2); out = []
        for k in range(36):
            a = math.radians(10 * k); dx, dy = math.cos(a), -math.sin(a)   # 0 deg = image right, counter-clockwise
            # Rule v2 (2026-12-15, fault found by looking): bright gaps up to 1 mm (lens-edge highlight, shine on
            # the rim, mirrored-lens offset) do not end the rim; the rim ends at the start of a bright run > 1 mm.
            pxmm = math.hypot(dx * sx, dy * sy)          # mm per step-unit along this ray
            kind = "rim"
            t, state, t_edge, val, t_last_frame, seen_frame = 0.0, "lens", None, None, None, False
            while True:
                t += 0.5; x = int(round(c[0] + dx * t)); y = int(round(c[1] + dy * t))
                if x < 0 or y < 0 or x >= Wp or y >= H or x <= 1 or y <= 1 or x >= Wp - 2 or y >= H - 2:
                    val = NM; break
                if state == "lens":
                    if not lmask[y, x]:
                        state, t_edge = "rim", t
                    continue
                # Rule v3 (2026-12-15): the frame is one connected piece; a ray toward the nose must stop at the
                # bridge centre line, else it runs on inside the other lens's rim (seen: 40 to 54 mm "rims").
                if (c[0] < xm <= x) or (c[0] > xm >= x):
                    val = round((t - t_edge) * pxmm, 2); kind = "rim + half bridge (stopped at bridge centre)"; break
                if fr[y, x]:
                    seen_frame, t_last_frame = True, t
                else:
                    ref = t_last_frame if seen_frame else t_edge
                    if (t - ref) * pxmm > 1.0:
                        val = round((t_last_frame - t_edge) * pxmm, 2) if seen_frame else 0.0
                        break
            if val != NM and t_edge is not None:
                # reaching the border while still in frame counts as cut
                pass
            out.append({"deg": 10 * k, "rim_mm": val, "kind": kind})
        return out

    raysR, raysL = rays(cr), rays(cl)
    # bridge outline: frame pixels between the inner lens edges
    bm = np.zeros_like(fr); bm[:, rx1 + 1:lx0] = fr[:, rx1 + 1:lx0]
    bcs, _ = cv2.findContours(bm, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    bc = max(bcs, key=cv2.contourArea); bc = cv2.approxPolyDP(bc, 1.0, True)[:, 0, :]
    bridge_pts = [toMM(x, y) for x, y in bc]
    lens_bottom = max(ry1, ly1)
    bridge_h = round(float((lens_bottom - oyb) * sy), 2)
    # front outer edge points: mean of the outer outline points within 1 mm of the outermost x.
    # NOT the hinge (renamed 2026-12-15, mistake 39): the hinge sits behind the endpiece and is its own part;
    # this point is only an input to the hinge part.
    pts = oc[:, 0, :]
    def outer_edge(side):
        if (side == "R" and cut["left"]) or (side == "L" and cut["right"]):
            return NM
        xe = pts[:, 0].min() if side == "R" else pts[:, 0].max()
        sel = pts[np.abs(pts[:, 0] - xe) * sx <= 1.0]
        return list(toMM(sel[:, 0].mean(), sel[:, 1].mean()))
    hR, hL = outer_edge("R"), outer_edge("L")
    outer_pts = cv2.approxPolyDP(oc, 1.0, True)[:, 0, :]
    # checks
    allrims = [x["rim_mm"] for x in raysR + raysL if x["rim_mm"] != NM]
    gap_mm = round(float((lx0 - rx1 - 1) * sx), 2)
    cR = ((rx0 + rx1) / 2); cL = ((lx0 + lx1) / 2)
    bc_off = round(float((xm - (cR + cL) / 2) * sx), 2)
    mir = outer[:, ::-1]; shift = int(round(2 * xm - (Wp - 1)))
    mir = np.roll(mir, shift, axis=1)
    halves = None if any(cut.values()) else round(100 * (1 - (outer & mir).sum() / (outer | mir).sum()), 2)
    side_vals = [v for v in (rimR, rimL) if v != NM]
    ch = {
        "11_rim_positive": {"pass": all(v > 0 for v in allrims), "min_rim_mm": min(allrims) if allrims else None,
                            "rays_measured": len(allrims), "rays_not_measurable": 72 - len(allrims)},
        "12_groove_inset_horizontal": {"value_mm_per_side": round(inset_h, 2), "pass": 0 <= inset_h <= 2,
                                       "rule": "(A - visible width) / 2 must be 0 to 2 mm (visible opening smaller than the lens in the groove)",
                                       "visible_aperture_gap_mm": gap_mm, "seller_DBL_mm": DBL,
                                       "note": "visible gap is its own measurement; not required to equal DBL (boxed)"},
        "12b_groove_inset_vertical": {"value_mm_per_side": round(inset_v, 2), "warning": inset_v < 0,
                                      "note": "negative = visible opening taller than seller B: impossible, so seller B or the photo view is off"},
        "13_width_logic": None if fw["value"] == NM or not side_vals else
            {"pass": fw["value"] >= 2 * A + DBL + 2 * min(side_vals) - 0.5, "front_width": fw["value"], "min_needed": round(2 * A + DBL + 2 * min(side_vals), 2)},
        "14_width_vs_seller": None if fw["value"] == NM else
            {"front_width_mm": fw["value"], "seller_W_mm": Ws, "diff_mm": round(fw["value"] - Ws, 2),
             "seller_definition": dchk[r["spec"]]["W_definition"]},
        "15_height_gt_B": None if fh["value"] == NM else {"pass": fh["value"] > B, "front_height": fh["value"]},
        "16_halves_mirror_pct": None if halves is None else {"value": halves, "pass": halves <= 5},
        "17_outer_edge_same_height": None if NM in (hR, hL) else {"diff_mm": round(abs(hR[1] - hL[1]), 2), "pass": abs(hR[1] - hL[1]) <= 2},
        "18_bridge_centre_offset_mm": {"value": bc_off, "pass": abs(bc_off) <= 1},
        "19_xy_mismatch_pct": {"value": round(mismatch, 2), "warning": abs(mismatch) > 3},
    }
    rec = {"spec": r["spec"], "shop": r["shop"], "front_photo": r["front_photo"], "use": "INTERNAL R&D ONLY",
           "frame": "mm; origin = nose-rest point (bridge centre, lowest bridge point); x across (+ = wearer's left = image right); y up",
           "anchor": {"mm_per_px": round(sx, 5), "from": "v2: one uniform scale = seller lens centre distance (A + DBL) / lens centre distance in the photo (lens anchor; not pixels-to-mm from the photo alone)"},
           "version": "front v2 (2026-12-15)",
           "photo_cut": {k: bool(v) for k, v in cut.items()},
           "front_width": fw, "front_height": fh,
           "rim_plus_endpiece_mid_height": {"right": V(rimR, "mm", "LENS ANCHOR"), "left": V(rimL, "mm", "LENS ANCHOR")},
           "outer_outline_mm": V([toMM(x, y) for x, y in outer_pts], "mm", "PHOTO SHAPE placed by LENS ANCHOR"
                                 + ("; cut sides: " + ",".join(k for k, v in cut.items() if v) + " " + NM if any(cut.values()) else "")),
           "rim_all_around": {"right_lens": raysR, "left_lens": raysL, "note": "0 deg = wearer's left direction (image right), counter-clockwise, every 10 deg; mm via lens anchor"},
           "bridge_outline_mm": V(bridge_pts, "mm", "LENS ANCHOR"),
           "bridge_height_above_lens_bottom": V(bridge_h, "mm", "LENS ANCHOR"),
           "lens_centres_mm": {"right": toMM(cR, (ry0 + ry1) / 2), "left": toMM(cL, (ly0 + ly1) / 2)},
           "front_outer_edge_point_mm": {"right": V(hR, "mm", "PHOTO SHAPE estimate (outermost point of the front outline; not the hinge)"), "left": V(hL, "mm", "PHOTO SHAPE estimate (outermost point of the front outline; not the hinge)")},
           "nose_rest_point_mm": V([0.0, 0.0], "mm", "origin"),
           "depth": V(5.0, "mm", "GUESS (no top view)"), "front_curve_and_tilt": V("flat, no tilt", None, "GUESS"),
           "checks": ch, "estimates": est,
           "known_limits": ["visible opening is smaller than the lens in the groove (check 12 inset)",
                            "seller B and the photo disagree up-down by check 12b", "seller numbers whole mm", "depth and curve guessed",
                            "Romy: right lens nose-side arm dent kept (locked lens); candidate in results/12-lens/romy_candidate.json" if r["spec"] == "Romy" else "-"]}
    ov = img.copy()
    cv2.drawContours(ov, [oc], -1, (255, 0, 0), 2)
    for m in (cr, cl):
        c2, _ = cv2.findContours(m.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); cv2.drawContours(ov, c2, -1, (0, 200, 0), 2)
    cv2.drawContours(ov, [bc.reshape(-1, 1, 2)], -1, (0, 165, 255), 2)
    cv2.circle(ov, (xm, oyb), 6, (0, 0, 255), -1)
    for h in (hR, hL):
        if h != NM:
            cv2.circle(ov, (int(round(h[0] / sx + xm)), int(round(oyb - h[1] / sy))), 8, (255, 0, 255), -1)
    cv2.imwrite(str(OUT / (r["spec"].replace(" ", "_").replace("#", "") + "_front.jpg")), ov)
    return rec


recs = [build(r) for r in lens]
(OUT / "front-29.json").write_text(json.dumps({"schema": "front-v1", "count": len(recs), "records": recs}, indent=1,
                                     default=lambda o: o.item() if hasattr(o, "item") else str(o)), encoding="utf-8")
for x in recs:
    c = x["checks"]; f = lambda k: "-" if c[k] is None else ("ok" if c[k].get("pass", not c[k].get("warning", False)) else "FAIL")
    print(f'{x["spec"][:28]:28s} W={x["front_width"]["value"]} H={x["front_height"]["value"]} rimR={x["rim_plus_endpiece_mid_height"]["right"]["value"]} '
          f'rimL={x["rim_plus_endpiece_mid_height"]["left"]["value"]} | 11:{f("11_rim_positive")} min={c["11_rim_positive"]["min_rim_mm"]} 12:{f("12_groove_inset_horizontal")}({c["12_groove_inset_horizontal"]["value_mm_per_side"]}) 12b:{c["12b_groove_inset_vertical"]["value_mm_per_side"]} '
          f'13:{f("13_width_logic")} 14:{"-" if c["14_width_vs_seller"] is None else c["14_width_vs_seller"]["diff_mm"]} 15:{f("15_height_gt_B")} '
          f'16:{"-" if c["16_halves_mirror_pct"] is None else c["16_halves_mirror_pct"]["value"]} 17:{"-" if c["17_outer_edge_same_height"] is None else c["17_outer_edge_same_height"]["diff_mm"]} '
          f'18:{c["18_bridge_centre_offset_mm"]["value"]} 19:{c["19_xy_mismatch_pct"]["value"]}{"!" if c["19_xy_mismatch_pct"]["warning"] else ""}')
