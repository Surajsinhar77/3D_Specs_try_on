"""Item 15 temple (arm): build the temple record for all 29 specs, following research/15-temple.md section 9.
Usage: build_temple.py [--hinge FILE] [--out FILE]   (defaults: results/14-hinge/hinge-29.json, results/15-temple/temple-29.json)
The --hinge option exists for the dependency test (a changed hinge must move the temple root)."""
import json, math, re, sys, statistics, pathlib
import cv2, numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
args = sys.argv[1:]
HINGE = pathlib.Path(args[args.index("--hinge") + 1]) if "--hinge" in args else ROOT / "results/14-hinge/hinge-29.json"
OUTF = pathlib.Path(args[args.index("--out") + 1]) if "--out" in args else ROOT / "results/15-temple/temple-29.json"
DRAW = "--out" not in args
V = lambda v, u, s: {"value": v, "unit": u, "source": s}

ISO = pathlib.Path(args[args.index("--iso") + 1]) if "--iso" in args else ROOT / "results/15-temple/checks/bend_iso/bend_iso.json"
N_MIN = 3   # smallest measured population that may give a GUESS (a median of 1 or 2 is not a population; judgement, 15-temple.md 12)
hinge = {r["spec"]: r for r in json.loads(HINGE.read_text(encoding="utf-8"))["records"]}
iso = {r["product_id"]: r for r in json.loads(ISO.read_text(encoding="utf-8"))}
lens = json.loads((ROOT / "results/12-lens/lens-29.json").read_text(encoding="utf-8"))["records"]


def seller_L(r):
    s = json.loads((pathlib.Path(r["folder"]) / "sizes.json").read_text(encoding="utf-8"))
    if r["shop"].startswith("Zenni"):
        return float(re.match(r"\s*(\d+(?:\.\d+)?)", s["listed_sizes_as_written"]["Temple Length"]).group(1))
    return float(s["listed_sizes_mm"]["Arm Width (temple length; EyeBuyDirect's own label)"])


# rule 1: measured set M (from data, not a hand list)
M = {}
for pid, b in iso.items():
    t = b["temples"].get("single", {})
    if b["view"] == "true side" and not b["tip_cut"] and t.get("fit_sane"):
        M[pid] = t
# (v2, owner's review 2026-12-15: the product-name rule is removed; Mandi is now 'view ambiguous' from its photo.)


def rim_of(r):
    s = json.loads((pathlib.Path(r["folder"]) / "sizes.json").read_text(encoding="utf-8"))
    raw = (s.get("page_text_lines") or {}).get("Rim") or (s.get("frame_design_as_written") or {}).get("Rim") or "not listed"
    return raw.lower().replace("-", "").replace(" ", "")


L_of = {r["product_id"]: seller_L(r) for r in lens}
RIM = {r["product_id"]: rim_of(r) for r in lens}
M = {p: t for p, t in M.items() if p in L_of}   # v3 (audit 2026-12-15): only specs of this build's set
# v3 (audit 2026-12-15, scale): one population PER frame category; a category with fewer than N_MIN measured
# specs gives no GUESS -> those specs ABSTAIN (not measurable) instead of borrowing another category or crashing.
POP = {}
for cat in sorted(set(RIM.values())):
    mc = {p: t for p, t in M.items() if RIM[p] == cat}
    if len(mc) >= N_MIN:
        POP[cat] = {"n": len(mc), "r": round(statistics.median(t["r_iso"] for t in mc.values()), 3),
                    "a": round(statistics.median(t["tip_axis_angle_deg"] for t in mc.values()), 1),
                    "h": round(statistics.median(t["band_px"] * L_of[p] / (t["l1_px"] + t["l2_px"]) for p, t in mc.items()), 1),
                    "range": [min(t["r_iso"] for t in mc.values()), max(t["r_iso"] for t in mc.values())]}


def guess_note(cat):
    p = POP[cat]
    return (f"GUESS (population: median of {p['n']} photo-derived values, category {cat}; sample range r {p['range'][0]} "
            f"to {p['range'][1]}, not an error bound; not for other frame categories)")


ABSTAIN = "NOT MEASURABLE (no measured population of at least {} in category {}; abstained, no value borrowed)"
NM = "not measurable"
MEAS_NOTE = ("PHOTO-DERIVED ESTIMATE (true side view; root = temple/endpiece JOINT PROXY, not the ISO screw axis; "
             "perspective unverified; one temple seen, the other side INFERRED BY SYMMETRY)")


def r_offset(t, L, d):
    k = (L - d) / (t["l1_px"] + t["l2_px"]); return round((t["l1_px"] * k + d) / L, 3)


def path(root, l1, l2, a_deg):
    x, y, z = root; a = math.radians(a_deg); pts = []
    s = 0.0
    while s < l1:
        pts.append([round(x, 2), round(y, 2), round(z + s, 2)]); s += 5
    B = [x, y, z + l1]; pts.append([round(v, 2) for v in B])
    s = 5.0
    while s < l2:
        pts.append([round(x, 2), round(y - s * math.sin(a), 2), round(z + l1 + s * math.cos(a), 2)]); s += 5
    E = [x, y - l2 * math.sin(a), z + l1 + l2 * math.cos(a)]; pts.append([round(v, 2) for v in E])
    return pts, [round(v, 2) for v in B], [round(v, 2) for v in E]


recs = []
for r in lens:
    pid = r["product_id"]; L = L_of[pid]; h = hinge.get(r["spec"]); meas = pid in M; cat = RIM[pid]
    status = "measured" if meas else ("guess" if cat in POP else "abstain")
    if h is None:
        status = "abstain"; why = "NOT MEASURABLE (no hinge record: the temple root depends on the hinge; abstained)"
    else:
        why = ABSTAIN.format(N_MIN, cat)
    if status == "measured":
        rr, a = M[pid]["r_iso"], M[pid]["tip_axis_angle_deg"]
        hh = round(M[pid]["band_px"] * L / (M[pid]["l1_px"] + M[pid]["l2_px"]), 1)
        lab, lab_h = MEAS_NOTE, "PHOTO-BASED ESTIMATE (band px x L / joint-proxy path px; scale unverified)"
    elif status == "guess":
        rr, a, hh = POP[cat]["r"], POP[cat]["a"], POP[cat]["h"]; lab = lab_h = guess_note(cat)
    else:
        rr = a = hh = NM; lab = lab_h = why
    l1 = round(rr * L, 2) if rr != NM else NM; l2 = round(L - l1, 2) if l1 != NM else NM
    rec = {"spec": r["spec"], "shop": r["shop"], "use": "INTERNAL R&D ONLY", "schema_note": "temple-v1",
           "frame": "front frame: mm; origin nose-rest point; x across (+ = wearer's left); y up; z backwards from the front face",
           "what_this_is_not": "not a measured 3D temple; only true side views give a side shape; no top view (15-temple.md 8)",
           "temple_length_L": V(L, "mm", "SELLER NOMINAL LENGTH (seller wording: EyeBuyDirect 'screw to tip incl. the bend', "
                                "Zenni 'hinge to bend + bend to tip'; matches the ISO 8624 overall-length definition in wording, not verified)")}
    bi = iso.get(pid, {}); ts = bi.get("temples", {}).get("single", {})
    rec["frame_category"] = V(RIM[pid], None, "SELLER (rim type)")
    rec["photo_evidence"] = {
        "view_status": V(bi.get("view"), None, "automatic: single-band share >= 0.95 true side, <= 0.05 angled, else view ambiguous"),
        "single_band_share": V(bi.get("single_band_frac"), None, "PHOTO (columns 35-60% of the object)"),
        "tip": V("cut" if bi.get("tip_cut") else ("whole, grazes the border" if bi.get("tip_touches_border_px") else "whole"), None,
                 f"automatic: border px {bi.get('tip_touches_border_px')} vs 0.5 x temple height"),
        "root_used": V("temple/endpiece joint proxy" if meas else None, None, "bend_iso.py (not the ISO screw axis)"),
        "root_offset_from_front_px": V(ts.get("e_px_root_minus_x0") if meas else None, "px", "PHOTO"),
        "fit_sane": V(ts.get("fit_sane") if meas else None, None, "automatic sanity flag (not a physics limit)"),
        "r_if_screw_axis_offset_minus3_plus6mm": V([r_offset(ts, L, -3), r_offset(ts, L, 6)] if meas else None, None,
                                                   "sensitivity: screw axis 3 mm behind to 6 mm in front of the joint (no source gives it)")}
    for side in ("right", "left"):
        if h is None:
            root = NM; rsrc = why
        else:
            hp = h[side]
            root = [hp["pivot_x"]["value"], hp["pivot_y"]["value"], hp["pivot_z"]["value"]]
            rsrc = ("= hinge pivot (hinge-29.json, PROVISIONAL); labels: x " + hp["pivot_x"]["source"].split(" (")[0]
                    + ", y " + hp["pivot_y"]["source"].split(" (")[0] + ", z " + hp["pivot_z"]["source"].split(" (")[0])
        geo = status != "abstain" and root != NM
        pts, B, E = path(root, l1, l2, a) if geo else (NM, NM, NM)
        rec[side] = {
            "root": V(root, "mm", rsrc),
            "bend_ratio_r": V(rr, None, lab),
            "length_to_bend_l1": V(l1, "mm", "DERIVED: r x L (ISO 8624 length-to-bend definition; inherits r's and L's labels)" if l1 != NM else lab),
            "length_of_drop_l2": V(l2, "mm", "DERIVED: L - l1 (ISO 8624 length of drop; path length, not a vertical drop)" if l2 != NM else lab),
            "tip_angle": V(a, "degrees", lab),
            "temple_height": V(hh, "mm", lab_h),
            "cross_section_width": V("not measurable", None, "no top view"),
            "spread_outward": V(0, "degrees", "GUESS (no top view; straight back)"),
            "side_tilt": V(0, "degrees", "GUESS (not measured)"),
            "pose": V("open 90 degrees, pin vertical", None, "GUESS (from the hinge)"),
            "bend_point": V(B, "mm", "root + l1 along +z" if geo else lab),
            "end_point": V(E, "mm", "bend + l2 turned down by the tip angle" if geo else lab),
            "centre_line": V(pts, "mm", "MODEL: ISO-axis-inspired two-segment approximation, sampled every 5 mm (not the rounded bend; not a measured 3D temple)" if geo else lab)}
    rec["checks"] = {"status": status,
                     "l1_plus_l2_equals_L": (abs(l1 + l2 - L) < 0.01) if l1 != NM else None,
                     "root_equals_hinge_pivot": (all(rec[s]["root"]["value"] == [h[s]["pivot_x"]["value"], h[s]["pivot_y"]["value"], h[s]["pivot_z"]["value"]] for s in ("right", "left"))) if h else None,
                     "measured": meas}
    recs.append(rec)
    if DRAW and status != "abstain":   # side-view drawing (z across, y up), 4 px per mm
        im = np.full((260, 760, 3), 255, np.uint8)
        P = [(int(40 + 4 * p[2]), int(130 - 4 * (p[1] - root[1]))) for p in rec["right"]["centre_line"]["value"]]
        for p, q in zip(P, P[1:]):
            cv2.line(im, p, q, (0, 0, 200), max(2, int(hh)))
        cv2.circle(im, P[0], 6, (255, 0, 255), -1)
        cv2.putText(im, f'{r["spec"][-20:]}  L {L} l1 {l1} l2 {l2} a {a} h {hh} {"MEASURED" if meas else "GUESS"}', (6, 22),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 1)
        cv2.imwrite(str(OUTF.parent / (r["spec"].replace(" ", "_").replace("#", "") + "_temple.jpg")), im)

OUTF.parent.mkdir(parents=True, exist_ok=True)
OUTF.write_text(json.dumps({"schema": "temple-v1", "count": len(recs), "rules": "research/15-temple.md section 9",
                            "measured_set": sorted(M), "populations": POP, "n_min": N_MIN,
                            "hinge_file": str(HINGE), "records": recs}, indent=1), encoding="utf-8")
print("M", sorted(M), "populations", POP, "status", {k: sum(x["checks"]["status"] == k for x in recs) for k in ("measured", "guess", "abstain")})
for x in recs:
    s = x["right"]
    print(f'{x["spec"][-18:]:18s} L {x["temple_length_L"]["value"]} r {s["bend_ratio_r"]["value"]} l1 {s["length_to_bend_l1"]["value"]} '
          f'l2 {s["length_of_drop_l2"]["value"]} a {s["tip_angle"]["value"]} h {s["temple_height"]["value"]} meas {x["checks"]["measured"]} '
          f'end {s["end_point"]["value"]}')
