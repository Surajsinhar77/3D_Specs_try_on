"""Part 6 nose pads, build v1 (research/18-nose-pads.md sections 1-7). No names or hand lists in code.

AMENDMENT (2026-12-16, after both detector versions failed, section 7): the automatic photo detection does NOT decide
the pad type. v1 found nothing (pads straddle the rim edge); v2 found #4444921's pads but also fired on 13 moulded
frames (frame shine near the bridge, Aura) and on a coloured frame (Surrey, burgundy). Rule 25: no third tuning.
pad_type now = seller-led: "adjustable pads on pad arms" when the seller states pads (Zenni Feature "Adjustable
Nosepads" or EyeBuyDirect tag "nosepads" present); otherwise the BY-EYE observation in results/18-nose-pads/look-29.json
(data, dated, labelled "by eye, not automatic"); seller and look disagreeing -> "conflict" written. The detector v2
pieces are kept only as a diagnostic; a pad position is written only where the seller states pads AND the look file
records the pieces as checked by eye. The text below is the v1 plan as first written (kept for the record).

AMENDMENT 2 (2026-12-16, owner's edge-case check before acceptance; schema nose-v2, v1 kept as
results/18-nose-pads/nose-29-v1-superseded.json; research/18-nose-pads.md 8):
- photo_look carries machine-readable fields: method "manual_review", automated false, backlog (the pending automatic
  detector), and the views looked at per shop with rear_of_bridge_seen, read from look-29.json "views_looked_by_shop"
  (data, not code).
- the combined field pad_angles_and_standoff is split into two explicit placeholders for part 7: pad_setback_z (mm,
  how far the pads / moulded rest stand behind the front plane) and pad_angles (deg; adjustable: pad face angles;
  integrated: flare angle of the moulded rest), both NOT MEASURABLE now.
- contact_surface text follows the pad type (v1 wrote the moulded-flare reason on the adjustable frame too: wrong).

Inputs: results/13-front/front-29.json (references, front photo path, lens-anchor scale), data/shop-frames*/.../sizes.json
(seller text: Zenni Feature line, EyeBuyDirect attributes) and the saved product page text, the FRONT photo (pad-arm
detection). Output: results/18-nose-pads/nose-29.json (schema nose-v1).
Rules fixed before the run (2026-12-16):
- Evidence kept apart: seller pad text (Zenni "Adjustable Nosepads"), EyeBuyDirect tag "nosepads" present/absent (the
  shop puts it on 245 of 245 metal and 4 of 559 acetate/plastic frames: consistent, but not a stated type), seller fit
  labels as written ("low-nose-bridge", "Universal Bridge Fit"), and the automatic photo detection.
- Photo detection (front photo): search area = nose-side 35 % of each lens opening's convex hull (openings from
  scripts/12-lens/remove_arm.py, as the lens and front steps); pad pixels = not bright (grey <= 180), more than 3 px
  from the dark frame (grey <= 70), and coloured (Lab chroma > 15) or mid-grey (70 < grey <= 180); a pad = a connected
  piece of at least 0.03 % of the image. Pads on both sides -> pad arms seen; none -> none seen; one side -> unclear.
- pad_type: from the photo detection; "conflict" is written (never decided silently) when the seller states pads
  (text or tag) and the photo sees none, or the EyeBuyDirect tag is absent and the photo sees pad arms.
- Pad position (pad arms seen): piece centroid in front-frame mm through the front's own origin and lens-anchor scale
  (same steps as build_front.py; the scale is checked equal to front-29's mm_per_px); labelled FRONT-VIEW PROJECTED
  ESTIMATE (depth and perspective uncorrected). Pad size, contact surface, angles, stand-off: NOT MEASURABLE.
- References copied from the front record with their own labels (never recomputed)."""
import json, os, re, sys, pathlib
import cv2, numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "12-lens"))
import remove_arm as ra   # noqa: E402  (main() guarded; functions only)

OUTF = ROOT / "results/18-nose-pads/nose-29.json"
V = lambda v, u, s: {"value": v, "unit": u, "source": s}
NM = "not measurable"
NOSE_SIDE, MIN_AREA, CHROMA, MID = 0.35, 0.0003, 15, (70, 180)
# Detector v2 (2026-12-16, before the second run; reason SEEN on #4444921, work/17-study/pad-detect.jpg): v1 found no
# piece on any frame, #4444921 included: its gold pads STRADDLE the inner rim edge (partly over the opening, partly
# beside the rim; x 487-540 vs the right opening ending at x 501) and half their pixels are brighter than 180 (median
# grey 179). v1's assumptions (inside the opening, > 3 px from the frame, grey <= 180) were wrong. v2: search BAND =
# from 15 % of the opening width inside each opening's nose-side edge to the bridge centre line, over the openings'
# height; pad pixels = coloured (chroma > 15) or mid-grey (90 < grey <= 200); a pad = a piece of >= 0.03 % of the image
# whose thickest point is >= 3 px (thin anti-aliased rim edges excluded). If v2 fails the hold-out, no third tuning.
BAND_IN, MID2, THICK = 0.15, (90, 200), 3.0
F = json.loads((ROOT / "results/13-front/front-29.json").read_text(encoding="utf-8"))["records"]


def sizes_of(spec):
    for sz in (ROOT / "data").glob("shop-frames*/*/*/sizes.json"):
        j = json.loads(sz.read_text(encoding="utf-8"))
        if j["product_name"] == spec:
            return j
    return None


def seller_evidence(s):
    if s["shop"].startswith("Zenni"):
        t = open(os.path.splitext(s["page_copy"])[0] + ".txt", encoding="utf-8", errors="replace").read()
        feat = next((ln.strip()[len("Feature"):] for ln in t.splitlines() if re.match(r"^Feature[A-Z]", ln.strip())), "")
        items = [x.strip() for x in feat.split(",") if x.strip()]
        text = "adjustable nose pads stated" if any("adjustable nosepads" in x.lower() for x in items) else "not stated"
        fit = [x for x in items if "bridge fit" in x.lower()]
        return {"pad_text": V(text, None, f"SELLER (Zenni Feature line: {feat or 'none'})"),
                "nosepads_tag": V("not applicable", None, "Zenni has no such tag"),
                "fit_label": V(fit[0] if fit else "not listed", None, "SELLER (fit label as written; says nothing about pad construction)")}
    attrs = s.get("attrs_from_page_json") or []
    return {"pad_text": V("not stated", None, "SELLER (EyeBuyDirect page gives no pad-type text)"),
            "nosepads_tag": V("present" if "nosepads" in attrs else "absent", None,
                              "SELLER TAG (EyeBuyDirect 'nosepads', 1026 unique products in the saved pages: on 245 of 245 metal-only, "
                              "4 of 559 acetate/plastic-only, 31 of 89 mixed metal+acetate/plastic, 52 of 133 with no material attr; "
                              "results/18-nose-pads/evidence/tag_count.json. Absence is strong support on acetate/plastic-only frames, "
                              "weak on mixed ones; it is not a stated type)"),
            "fit_label": V("low-nose-bridge" if "low-nose-bridge" in attrs else "not listed", None,
                           "SELLER (fit label as written; says nothing about pad construction)")}


def detect(photo):
    img = cv2.imread(photo); g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY); H, W = g.shape
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB).astype(float)
    chroma = np.hypot(lab[..., 1] - 128, lab[..., 2] - 128)
    cx, mr, ml = ra.openings(g)
    _, cr, _ = ra.clean(mr, True); _, cl, _ = ra.clean(ml, False)
    cand = ((chroma > CHROMA) | ((g > MID2[0]) & (g <= MID2[1]))).astype(np.uint8)       # v2
    bx = lambda m: (np.nonzero(m.any(axis=0))[0].min(), np.nonzero(m.any(axis=0))[0].max(),
                    np.nonzero(m.any(axis=1))[0].min(), np.nonzero(m.any(axis=1))[0].max())
    rx0, rx1, ry0, ry1 = bx(cr); lx0, lx1, ly0, ly1 = bx(cl); xm = (rx1 + lx0) / 2
    y0, y1 = min(ry0, ly0), max(ry1, ly1)
    out = {}
    for side, (a, b) in (("right", (int(rx1 - BAND_IN * (rx1 - rx0)), int(xm))),     # wearer's right lens = image left
                         ("left", (int(xm) + 1, int(lx0 + BAND_IN * (lx1 - lx0))))):
        zone = np.zeros_like(cand); zone[y0:y1 + 1, a:b + 1] = 1
        n, labm, st, cen = cv2.connectedComponentsWithStats(cand & zone, 8)
        pieces = []
        for i in range(1, n):
            if st[i, 4] < MIN_AREA * H * W:
                continue
            thick = 2 * float(cv2.distanceTransform((labm == i).astype(np.uint8), cv2.DIST_L2, 5).max())
            if thick >= THICK:
                pieces.append((int(st[i, 4]), cen[i]))
        out[side] = max(pieces, key=lambda p: p[0]) if pieces else None
    return out, (g, cr, cl)


def front_frame(gcl, A, DBL):
    """build_front.py lines 40-63, same steps: scale = (A + DBL) / lens-centre px distance; origin = bridge centre column,
    bottom of the top frame run there."""
    g, cr, cl = gcl; H = g.shape[0]
    box = lambda m: (np.nonzero(m)[1].min(), np.nonzero(m)[1].max(), np.nonzero(m)[0].min(), np.nonzero(m)[0].max())
    rx0, rx1, _, _ = box(cr); lx0, lx1, _, _ = box(cl)
    s = (A + DBL) / ((lx0 + lx1) / 2 - (rx0 + rx1) / 2)
    frame = (g <= 180).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(frame, 8)
    fr = (lab == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8)
    xm = int(round((rx1 + lx0) / 2)); col = fr[:, xm]; ys = np.nonzero(col)[0]; y = ys[0]
    while y + 1 < H and col[y + 1]:
        y += 1
    return s, xm, y


LOOK = json.loads((ROOT / "results/18-nose-pads/look-29.json").read_text(encoding="utf-8"))
VIEWFIX = json.loads((ROOT / "results/view-label-corrections.json").read_text(encoding="utf-8"))["corrections"]   # 2026-12-17
recs = []
for f in F:
    s = sizes_of(f["spec"]); ev = seller_evidence(s); pid = str(s["product_id"])
    det, gcl = detect(f["front_photo"])
    look = LOOK["by_product_id"].get(pid, "not looked at")
    look_pads = look.startswith("pad arms")
    seller_pads = ev["pad_text"]["value"].startswith("adjustable") or ev["nosepads_tag"]["value"] == "present"
    if seller_pads and not look_pads:
        ptype, why = "conflict (seller states pads; look sees none)", "SELLER vs BY-EYE LOOK disagree (written, not decided)"
    elif look_pads and not seller_pads:
        ptype, why = "conflict (look sees pad arms; seller silent)", "SELLER vs BY-EYE LOOK disagree (written, not decided)"
    elif seller_pads:
        ptype, why = "adjustable pads on pad arms", "SELLER (stated) + BY-EYE LOOK (agrees)"
    elif look == "not looked at":
        ptype, why = "not stated", "SELLER silent and no look recorded"
    else:
        ptype, why = "integrated (moulded into the front)", ("BY-EYE LOOK (look-29.json, not automatic); seller pad type not stated"
                                                            + ("; EyeBuyDirect 'nosepads' tag absent (consistent)" if ev["nosepads_tag"]["value"] == "absent" else ""))
    # fix 2 (2026-12-16): a per-product view record (data) overrides the shop default; a rear claim must match a photo
    # whose own view label says it shows the back (sizes.json), else STOP
    vw = LOOK.get("views_looked_by_product", {}).get(pid) or LOOK["views_looked_by_shop"][f["shop"]]
    # AMENDMENT 2026-12-17 (results/view-label-corrections.json): a collected view label is data that can be wrong; a
    # label the corrections file overrules (EyeBuyDirect 'inside (from behind ...)' = front-top, arms folded) is not rear.
    overruled = {(c["shop"], c["label_as_collected"]) for c in VIEWFIX if not c["rear_of_frame_seen"]}
    rear_photos = [p for p in (s.get("photos") or s.get("images") or [])
                   if ("inside" in p.get("view", "") or "from behind" in p.get("view", "")) and (f["shop"], p.get("view")) not in overruled]
    if vw["rear_of_bridge_seen"] and not rear_photos:
        raise SystemExit(f"STOP {f['spec']}: rear_of_bridge_seen true but no inside / from-behind photo in sizes.json")
    pl = V(look, None, "BY EYE (results/18-nose-pads/look-29.json, 2026-12-16; not automatic, does not scale)")
    pl.update({"method": "manual_review", "automated": False, "views_looked": vw["views"],
               "rear_of_bridge_seen": vw["rear_of_bridge_seen"],
               "backlog": "automatic pad-arm detector passing a hold-out (pending, research/18-nose-pads.md 7)"})
    adjustable = ptype.startswith("adjustable")
    rec = {"spec": f["spec"], "shop": f["shop"], "use": "INTERNAL R&D ONLY", "schema_note": "nose-v2",
           "what_this_is_not": "not a measured nose pad: no pad size, angle or contact surface is measured",
           "seller": ev,
           "photo_look": pl,
           "photo_detection_diagnostic": V("diagnostic only", None, "AUTOMATIC v2 (failed: fires on frame shine and coloured frames; "
                                           f"research/18-nose-pads.md 7) pieces px: right {det['right'][0] if det['right'] else 0}, "
                                           f"left {det['left'][0] if det['left'] else 0}"),
           "pad_type": V(ptype, None, why),
           "references_from_front": {k: f[k] for k in ("bridge_outline_mm", "nose_rest_point_mm", "bridge_height_above_lens_bottom")},
           "bridge_contour_note": "the front's bridge outline is a FRONT-VIEW contour, not the surface that touches the nose",
           "contact_surface": V(NM, None, "NOT MEASURABLE (" + ("pad faces are seen nearly edge-on in the front view"
                                                              if adjustable else "moulded pad flares sit behind the rim")
                                + "; no calibrated or top view)"),
           "pad_setback_z": V(NM, "mm", "NOT MEASURABLE (placeholder for part 7 depth and curve: how far the "
                              + ("pads" if adjustable else "moulded nose rest") + " stand behind the front plane; no top view)"),
           "pad_angles": V(NM, "deg", "NOT MEASURABLE (placeholder for part 7: "
                           + ("pad face angles (frontal, splay, vertical)" if adjustable else "flare angle of the moulded rest")
                           + "; no top or calibrated view)")}
    checked = LOOK.get("pad_position_checked_by_eye", {}).get(pid)
    if adjustable and det["right"] and det["left"] and checked:
        A = f["anchor"]["mm_per_px"]
        lens = next(x for x in json.loads((ROOT / "results/12-lens/lens-29.json").read_text(encoding="utf-8"))["records"] if x["spec"] == f["spec"])
        sc, xm, oyb = front_frame(gcl, lens["lens_width"]["value"], lens["lens_position"]["gap_between_lenses_bridge"]["value"])
        if abs(sc - A) > 1e-4:
            raise SystemExit(f"STOP {f['spec']}: scale {sc} differs from front-29 mm_per_px {A}")
        for k in ("right", "left"):
            cxp, cyp = det[k][1]
            rec[f"pad_position_{k}"] = V([round(float((cxp - xm) * sc), 2), round(float((oyb - cyp) * sc), 2)], "mm (front frame)",
                                         "FRONT-VIEW PROJECTED ESTIMATE (detector-v2 piece centroid, location checked by eye; front lens-anchor scale; pads stand behind the "
                                         "front plane, depth and perspective uncorrected)")
        rec["pad_size"] = V(NM, None, "NOT MEASURABLE (the front view shows the pads nearly edge-on)")
    recs.append(rec)

OUTF.parent.mkdir(parents=True, exist_ok=True)
OUTF.write_text(json.dumps({"schema": "nose-v2", "count": len(recs), "rules": "research/18-nose-pads.md 1-8; build_nose.py docstring (amendments 1-2)",
                            "manual_review_backlog": {"method": "manual_review", "count": sum(1 for r in recs if not r["photo_look"]["automated"]),
                                                      "pad_type_resting_on_by_eye_only": sum(1 for r in recs if r["pad_type"]["source"].startswith("BY-EYE")),
                                                      "pending": "automatic pad-arm detector passing a hold-out"},
                            "detector_diagnostic_v2": {"band_in": BAND_IN, "min_area_frac": MIN_AREA, "chroma": CHROMA, "mid_grey": MID2, "thick_px": THICK, "status": "failed (diagnostic only)"},
                            "records": recs}, indent=1), encoding="utf-8")
for r in recs:
    print(f'{r["spec"][-14:]:14s} {r["pad_type"]["value"][:44]:44s} | look {r["photo_look"]["value"][:24]:24s} | tag '
          f'{r["seller"]["nosepads_tag"]["value"]:14s} | fit {r["seller"]["fit_label"]["value"]}'
          + (f' | pads R {r["pad_position_right"]["value"]} L {r["pad_position_left"]["value"]}' if "pad_position_right" in r else ""))
