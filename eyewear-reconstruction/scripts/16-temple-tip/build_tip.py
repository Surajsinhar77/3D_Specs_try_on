"""Item 16 temple tip, build v5 (research/16-temple-tip.md sections 14-15, review 4 = section 17). No names or hand lists.
(v1-v3 of this file measured thickness on the side view, which shows both arms merged: invalid, sections 8a-9.)
v5 (2026-12-16, owner's "yes build temple tip v5" after review 4): schema tip-v3; side-to-side 4.0 mm only for ACETATE
(maker's sheet prior), plastic/mixed NOT MEASURABLE; tip height stays the labelled GUESS with the corrected reason; the
Zenni true-side photo-cohort estimate (study 17) is stored as a candidate, NOT applied; the weight interval is labelled
"compatible with the chosen assumptions"; a projected outline is exported only if an endpoint-completeness check passes.
Inputs (read from files): temple-29.json (references), corrected_height.json, taper.json, d_sensitivity.json,
e2/e2.json (three-quarter isolated near arm), the three-quarter photos (surface-change colour rule, endpoint check),
sizes.json (material as the seller writes it), results/17-study/s6f-predict.json (candidate).
Usage: build_tip.py [--temple FILE] [--e2 FILE] [--out FILE]."""
import json, sys, pathlib
import cv2, numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
D = ROOT / "results/16-temple-tip"
args = sys.argv[1:]
arg = lambda k, d: pathlib.Path(args[args.index(k) + 1]) if k in args else d
TEMPLE = arg("--temple", ROOT / "results/15-temple/temple-29.json")
E2 = arg("--e2", D / "e2/e2.json")
OUTF = arg("--out", D / "tip-29.json")
V = lambda v, u, s: {"value": v, "unit": u, "source": s}
NM = "not measurable"
D_DEFAULT = 4.0   # acetate sheet prior: Mazzucchelli MIDO 2024/2025 temple sheets 3.0-4.6 mm, mostly 4.0 (16-temple-tip.md 17)
END_R = 0.15      # endpoint diagnostic: look within END_R x path length of the trace end
# Endpoint completeness (v5, 16-temple-tip.md 18): rule 1 (untraced area > 2 x width^2) did not separate complete from
# incomplete traces on the 29 (#4444921 passed, #4417721 failed, #220421 passed with more area); rule 2 (largest untraced
# piece >= 0.8 x arm width), set after looking at all 27, FAILED the hold-out on the 67 study frames (3 clear misses, 2
# false flags, seen by eye). No valid automatic check exists, so NO projected outline is exported; the ratio is kept as
# a diagnostic only. Cause upstream: q3_medial.py takes the tip end as the RIGHTMOST skeleton pixel; a drop hanging
# downward then ends the trace at the bend corner (seen on #2018921, #220421, #4417721, #4444921).

T = json.loads(TEMPLE.read_text(encoding="utf-8"))
CH = json.loads((D / "corrected_height.json").read_text(encoding="utf-8"))
TP = json.loads((D / "taper.json").read_text(encoding="utf-8"))["specs"]
DS = json.loads((D / "d_sensitivity.json").read_text(encoding="utf-8"))["results"]
E = {r["spec"]: r for r in json.loads(E2.read_text(encoding="utf-8"))}
d_ok = [float(k) for k, v in DS.items() if min(v["plausible_counts_metal_1.5_2.25_3.0"]) >= 12]   # >= 80 % of 15, every metal mass
D_RANGE = [min(d_ok), max(d_ok)] if d_ok else None
SP = json.loads((ROOT / "results/17-study/s6f-predict.json").read_text(encoding="utf-8"))["targets"]["tip_direct_mm"]


def material(spec):
    """Seller's material text: EyeBuyDirect page_text_lines.Material (agrees with the page attrs on 21 of 21, checked
    2026-12-16), Zenni frame_design_as_written.Material. 'acetate' only when the text is exactly Acetate."""
    for sz in (ROOT / "data").glob("shop-frames*/*/*/sizes.json"):
        j = json.loads(sz.read_text(encoding="utf-8"))
        if j["product_name"] == spec:
            m = (j.get("page_text_lines") or {}).get("Material") or (j.get("frame_design_as_written") or {}).get("Material") or ""
            m = m.strip().lower()
            return "acetate" if m == "acetate" else ("plastic" if m in ("plastic", "tr90", "tr-90") else (m or "not listed"))
    return "not listed"


def endpoint_diagnostic(r):
    """DIAGNOSTIC ONLY (no decision): the largest object piece within END_R x path length of the trace end that the
    traced band (discs of the local width) does not cover; returns its widest point / the local arm width and its area.
    A missed drop shows about 1.0; edge slivers and shadows lower; but no threshold separates them on unseen frames."""
    sz = next((ROOT / "data").glob(f'shop-frames*/*/*-{r["product_id"]}/sizes.json'))
    j = json.loads(sz.read_text(encoding="utf-8")); ph = [x for x in j["photos"] if x["view"] == "three-quarter"][0]
    img = cv2.imread(str(sz.parent / ph["file"]))
    bg = np.median(np.concatenate([img[0], img[-1], img[:, 0], img[:, -1]]), axis=0)
    obj = (np.linalg.norm(img.astype(float) - bg, axis=2) > 60).astype(np.uint8)
    P = np.array(r["xy"]); w = np.array(r["width_px"], float); s = np.array(r["s_px"], float)
    band = np.zeros_like(obj)
    for (x, y), wd in zip(P, w):
        cv2.circle(band, (int(x), int(y)), max(1, int(round(wd / 2 + 2))), 1, -1)
    near = np.zeros_like(obj); cv2.circle(near, (int(P[-1, 0]), int(P[-1, 1])), int(END_R * s[-1]), 1, -1)
    left = obj & near & (1 - band)
    n, lab, st, _ = cv2.connectedComponentsWithStats(left, 8)
    wl = float(np.median(w[-max(3, len(w) // 10):]))
    if n < 2:
        return 0.0, 0, round(wl, 1)
    k = 1 + int(np.argmax(st[1:, 4]))
    wid = 2 * float(cv2.distanceTransform((lab == k).astype(np.uint8), cv2.DIST_L2, 5).max())
    return round(wid / wl, 2), int(st[k, 4]), round(wl, 1)


def isolated(spec):
    t = TP.get(spec, {})
    return t.get("isolation") == "passed" and spec in E and "xy" in E[spec]


def outline(r):
    P = np.array(r["xy"], float); w = np.array(r["width_px"], float)
    x0, y0 = P[:, 0].min() - w.max(), P[:, 1].min() - w.max()
    span = max(P[:, 0].max() + w.max() - x0, P[:, 1].max() + w.max() - y0)
    return [[round(float((x - x0) / span), 4), round(float((y - y0) / span), 4), round(float(wd / span), 4)] for (x, y), wd in zip(P[::5], w[::5])]


def surface_change(r):
    sz = next((ROOT / "data").glob(f'shop-frames*/*/*-{r["product_id"]}/sizes.json'))
    j = json.loads(sz.read_text(encoding="utf-8")); ph = [x for x in j["photos"] if x["view"] == "three-quarter"][0]
    lab = cv2.cvtColor(cv2.imread(str(sz.parent / ph["file"])), cv2.COLOR_BGR2LAB).astype(float)
    P = np.array(r["xy"]); w = np.array(r["width_px"]); n = len(P)

    def pix(a, b):
        vals = []
        for (x, y), wd in zip(P[int(a * n):int(b * n)], w[int(a * n):int(b * n)]):
            k = max(1, int(0.3 * wd / 2)); vals.append(lab[y - k:y + k + 1, x - k:x + k + 1, 1:].reshape(-1, 2))
        return np.vstack(vals) if vals else None
    e, m = pix(0.90, 1.0), pix(0.40, 0.60)
    if e is None or m is None:
        return "unclear (not isolated)", None, None
    dist = float(np.linalg.norm(np.median(e, 0) - np.median(m, 0)))
    spread = float(np.percentile(np.linalg.norm(m - np.median(m, 0), axis=1), 90))
    lab_ = "unclear (patterned temple)" if spread > 15 else ("possible surface change" if dist > 15 else "no colour change detected")
    return lab_, round(dist, 1), round(spread, 1)


recs = []
for x in T["records"]:
    spec = x["spec"]; st_ = x["checks"]["status"]
    mat = material(spec)
    rec = {"spec": spec, "shop": x["shop"], "use": "INTERNAL R&D ONLY", "schema_note": "tip-v3", "temple_status": V(st_, None, "temple-29.json"),
           "material": V(mat, None, "SELLER (material as written on the product page)"),
           "what_this_is_not": "not a measured tip: no mm of the tip itself is measured; a 2D projected outline and labelled priors/guesses"}
    ch = CH["measured"].get(spec)
    if st_ == "abstain":
        sa = V(NM, None, "NOT MEASURABLE (temple abstained)")
    elif ch and ch.get("value") is not None:
        sa = V(ch["value"], "mm", ch["source"])
    else:
        sa = V(CH["guess_median_mm"], "mm", f"GUESS (median single-arm height of {CH['n']} measured specs, range {CH['range_mm']})")
    rec["single_arm_height"] = sa
    rec["tip_height_candidates"] = {
        "zenni_true_side_photo_cohort_median": V(SP["median"], "mm",
            f"CANDIDATE, NOT APPLIED (study 17, research/17-study.md 5e: tip width px x side-view mm/px x (1 - strip share) "
            f"on {SP['n']} ZENNI true-side photos, range {SP['min']}-{SP['max']} = spread of estimates, not an error range; "
            "assumes seller L / arm path px is a valid scale (joint proxy) and the mid-arm far-temple strip holds at the tip; "
            "no EyeBuyDirect side view measured; seller sizes do not predict it better than the median)")}
    if isolated(spec):
        r = E[spec]; sc, dist, spread = surface_change(r)
        ratio, area, wl = endpoint_diagnostic(r)
        rec["outline_endpoint_check"] = V("no valid check", ratio,
                                          f"DIAGNOSTIC: largest untraced piece near the trace end, widest point / local arm width "
                                          f"{wl} px = {ratio} (area {area} px); no threshold is valid (16-temple-tip.md 18)")
        rec["projected_outline"] = V(NM, None, "NOT EXPORTED (endpoint completeness cannot be checked automatically yet: two rules "
                                               "failed, 16-temple-tip.md 18; the 2D trace stays in e2/e2.json for research)")
    else:
        sc, dist, spread = "unclear (not isolated)", None, None
        rec["outline_endpoint_check"] = V("not run", None, "isolation failed")
        rec["projected_outline"] = V(NM, None, f"NOT MEASURABLE (three-quarter isolation failed: {TP.get(spec, {}).get('why', 'no record')})")
    rec["surface_change"] = V(sc, None, f"chroma rule (a*, b*), end 10 % vs mid; distance {dist}, mid spread {spread}, threshold 15; "
                                        "not a sleeve detector (no positive example in the data)")
    for side in ("right", "left"):
        t = x[side]
        refs = {k: t[k] for k in ("bend_point", "end_point", "length_of_drop_l2", "tip_angle", "temple_height")}
        tip_h = V(sa["value"], "mm" if sa["value"] != NM else None,
                  "GUESS (borrowed: the single-arm BODY height, not tip evidence; the three-quarter taper ratio is NOT used: it "
                  "depends on the shop's photo style (EyeBuyDirect about 0.95-1.02, Zenni about 0.69-0.71) and correlates 0.23 "
                  "with the side-view ratio, research/17-study.md 5e; see tip_height_candidates)" if sa["value"] != NM else sa["source"])
        if mat == "acetate":
            thick = V(D_DEFAULT, "mm", f"ACETATE SHEET PRIOR (Mazzucchelli MIDO 2024/2025 temple sheets 3.0-4.6 mm, mostly 4.0; "
                                       f"a sheet thickness, a finished tip may be thinner); range COMPATIBLE WITH THE CHOSEN "
                                       f"ASSUMPTIONS {D_RANGE} mm (d_sensitivity.json, 15 acetate frames; not a measured range); "
                                       f"not measured for this spec")
        else:
            thick = V(NM, None, f"NOT MEASURABLE (material '{mat}': the acetate sheet prior does not apply and no source "
                                f"gives this material's temple thickness)")
        rec[side] = {"references_from_temple": refs, "tip_height": tip_h,
                     "side_to_side_thickness": thick,
                     "end_shape_3d": V(NM, None, "NOT MEASURABLE (no calibrated views)"),
                     "inward_curve": V(NM, None, "NOT MEASURABLE (no top view)")}
    recs.append(rec)

OUTF.parent.mkdir(parents=True, exist_ok=True)
OUTF.write_text(json.dumps({"schema": "tip-v3", "count": len(recs), "rules": "research/16-temple-tip.md sections 14-15 and 17 (v5)",
                            "side_to_side_acetate_prior_mm": D_DEFAULT,
                            "side_to_side_range_compatible_with_assumptions_mm": D_RANGE,
                            "projected_outline_export": "none (no valid endpoint check; 16-temple-tip.md 18)",
                            "temple_file": str(TEMPLE), "records": recs}, indent=1), encoding="utf-8")
for r in recs:
    print(f'{r["spec"][-14:]:14s} {r["material"]["value"]:9s} arm {r["single_arm_height"]["value"]} | outline '
          f'{"yes" if isinstance(r["projected_outline"]["value"], list) else "NM"} | endpoint diag {r["outline_endpoint_check"]["unit"]} '
          f'| thick {r["right"]["side_to_side_thickness"]["value"]}')
print("acetate prior", D_DEFAULT, "range compatible with assumptions", D_RANGE, "| candidate", SP["median"])
