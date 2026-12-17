"""Nose-pad tests (part 6). Input: results/18-nose-pads/nose-29.json (path changeable with run_all.py --nose FILE).
Rules: research/18-nose-pads.md sections 1-7; scripts/18-nose-pads/build_nose.py (amendment)."""
import json, re
from framework import test, load, ROOT

NOSE = {"path": "results/18-nose-pads/nose-29.json"}
CODE = ["scripts/18-nose-pads/build_nose.py"]
NM = "not measurable"
FIT_OK = {"low-nose-bridge", "not listed"}


def recs():
    return load(NOSE["path"])["records"]


@test("N01", "nose", "FORMAT", "2026-12-16", "29 specs, schema nose-v2, value/unit/source on every field (setback z and angles as separate fields)",
      "18-nose-pads.md 5 rule 4; 8 (amendment 2)")
def _():
    d = load(NOSE["path"]); f = [] if d.get("schema") == "nose-v2" and len(d["records"]) == 29 else ["schema/count"]
    for x in d["records"]:
        if "pad_angles_and_standoff" in x:
            f.append(f"{x['spec']}: old combined field still present")
        fields = [x.get(k, {}) for k in ("photo_look", "photo_detection_diagnostic", "pad_type", "contact_surface", "pad_setback_z", "pad_angles")]
        fields += list(x["seller"].values())
        if x["pad_type"]["value"].startswith("adjustable"):
            fields += [x.get("pad_size", {})]
        for v in fields:
            if not {"value", "unit", "source"} <= set(v):
                f.append(f"{x['spec']}: field without value/unit/source")
    return f


@test("N02", "nose", "CROSS", "2026-12-16", "front references equal the front record exactly, labels kept (never recomputed)",
      "review 1 point 6 (18-nose-pads.md 6)")
def _():
    F = {r["spec"]: r for r in load("results/13-front/front-29.json")["records"]}; f = []
    for x in recs():
        for k, v in x["references_from_front"].items():
            if v != F[x["spec"]][k]:
                f.append(f"{x['spec']} {k}")
    return f


@test("N03", "nose", "KNOWN", "2026-12-16", "pad type = seller-led rule recomputed from the seller fields and look-29.json; disagreements written as conflict",
      "18-nose-pads.md 6-7; build_nose.py amendment")
def _():
    L = load("results/18-nose-pads/look-29.json")["by_product_id"]; f = []
    for x in recs():
        s = x["seller"]; look = x["photo_look"]["value"]
        sp = s["pad_text"]["value"].startswith("adjustable") or s["nosepads_tag"]["value"] == "present"
        lp = look.startswith("pad arms")
        want = ("conflict" if sp != lp else ("adjustable" if sp else ("not stated" if look == "not looked at" else "integrated")))
        if not x["pad_type"]["value"].startswith(want):
            f.append(f"{x['spec']}: pad type {x['pad_type']['value']} vs rule {want}")
        if look not in L.values() and look != "not looked at":
            f.append(f"{x['spec']}: look text not from look-29.json")
    return f


@test("N04", "nose", "FORMAT", "2026-12-16", "fit labels kept literal and apart from pad type; a missing tag is never called a seller statement",
      "review 1 points 1-2 (18-nose-pads.md 6)")
def _():
    f = []
    for x in recs():
        fit = x["seller"]["fit_label"]["value"]
        if not (fit in FIT_OK or fit.endswith("Bridge Fit")):
            f.append(f"{x['spec']}: fit label {fit}")
        src = x["pad_type"]["source"].lower()
        if "fit" in src or "seller confirms" in src:
            f.append(f"{x['spec']}: pad type cites a fit label or a seller confirmation")
        if x["seller"]["nosepads_tag"]["value"] == "absent" and "not a stated type" not in x["seller"]["nosepads_tag"]["source"]:
            f.append(f"{x['spec']}: tag absence not labelled as 'not a stated type'")
    return f


@test("N05", "nose", "GEOMETRY", "2026-12-16", "pad positions only for adjustable pads with a by-eye check; labelled FRONT-VIEW PROJECTED ESTIMATE; inside the bridge gap and left-right symmetric within 1.5 mm; pad size NOT MEASURABLE",
      "review 1 point 5; 18-nose-pads.md 6-7")
def _():
    L = load("results/18-nose-pads/look-29.json").get("pad_position_checked_by_eye", {}); f = []
    lens = {r["spec"]: r for r in load("results/12-lens/lens-29.json")["records"]}
    for x in recs():
        has = "pad_position_right" in x
        pid = next((k for k in L if k in x["spec"]), None)
        if has and not (x["pad_type"]["value"].startswith("adjustable") and pid):
            f.append(f"{x['spec']}: position without adjustable type or by-eye check")
        if x["pad_type"]["value"].startswith("adjustable") and has:
            r, l = x["pad_position_right"], x["pad_position_left"]
            if "FRONT-VIEW PROJECTED ESTIMATE" not in r["source"] or "FRONT-VIEW PROJECTED ESTIMATE" not in l["source"]:
                f.append(f"{x['spec']}: position label")
            half = lens[x["spec"]]["lens_position"]["gap_between_lenses_bridge"]["value"] / 2
            if not (abs(r["value"][0]) < half and abs(l["value"][0]) < half):
                f.append(f"{x['spec']}: pad outside the bridge gap (+-{half} mm)")
            # 1.5 mm: a SANITY bound chosen by Claude 2026-12-16, NOT from evidence (no source for pad-position tolerance
            # found or searched). Logic: frames are made left-right symmetric, so a large left-right gap means a wrong
            # piece was picked; 1.5 mm has no reference behind it (corrected 2026-12-16: an earlier "5 % of a 30 mm
            # half-front" was wrong, half a front is about 65-70 mm). Measured gap on #4444921: 0.28 mm.
            if abs(r["value"][0] + l["value"][0]) > 1.5 or abs(r["value"][1] - l["value"][1]) > 1.5:
                f.append(f"{x['spec']}: pads not symmetric within 1.5 mm")
            if x.get("pad_size", {}).get("value") != NM:
                f.append(f"{x['spec']}: pad size must be NOT MEASURABLE")
    return f


@test("N06", "nose", "FORMAT", "2026-12-16", "no product-name or hand-list rules in the nose code (observations live in look-29.json data)",
      "same scan as T08/P06")
def _():
    f = []
    for rel in CODE:
        body = "\n".join(l for l in (ROOT / rel).read_text(encoding="utf-8").splitlines() if not l.strip().startswith("#") and '"""' not in l)
        for pat in (r'"\d{5,7}"', r'"(Surrey|Romy|Aura|Hubris|Mandi|Jasmine)"', r'startswith\("Black"\)'):
            if re.search(pat, body):
                f.append(f"{rel}: {pat}")
    return f


@test("N07", "nose", "FORMAT", "2026-12-16", "no measured claim for what no view shows: contact surface, angles and stand-off NOT MEASURABLE; bridge outline named a front-view contour; the failed detector never decides",
      "review 1 point 3; 18-nose-pads.md 7")
def _():
    f = []
    for x in recs():
        if any(x.get(k, {}).get("value") != NM for k in ("contact_surface", "pad_setback_z", "pad_angles")):
            f.append(f"{x['spec']}: NM fields")
        if x.get("pad_setback_z", {}).get("unit") != "mm" or x.get("pad_angles", {}).get("unit") != "deg":
            f.append(f"{x['spec']}: placeholder units")
        adj = x["pad_type"]["value"].startswith("adjustable")
        if adj == ("moulded" in x["contact_surface"]["source"]):
            f.append(f"{x['spec']}: contact-surface reason does not match the pad type")
        if "FRONT-VIEW contour" not in x.get("bridge_contour_note", ""):
            f.append(f"{x['spec']}: bridge contour note")
        if "AUTOMATIC" in x["pad_type"]["source"] or x["photo_detection_diagnostic"]["value"] != "diagnostic only":
            f.append(f"{x['spec']}: detector used for the decision")
    return f


@test("N08", "nose", "FORMAT", "2026-12-16", "every by-eye look tagged method manual_review, automated false, with a backlog line; the views looked at and rear_of_bridge_seen equal look-29.json's per-shop record (a shop with no rear photo cannot be marked as rear seen); header counts match",
      "owner's edge-case check 2026-12-16 points 2-3; 18-nose-pads.md 8")
def _():
    LK = load("results/18-nose-pads/look-29.json"); VW = LK["views_looked_by_shop"]; VP = LK.get("views_looked_by_product", {})
    d = load(NOSE["path"]); f = []
    for x in d["records"]:
        p = x["photo_look"]
        if p.get("method") != "manual_review" or p.get("automated") is not False or not p.get("backlog"):
            f.append(f"{x['spec']}: manual_review tag missing")
        w = next((VP[k] for k in VP if x["spec"].endswith("#" + k)), None) or VW.get(x["shop"])
        if not w or p.get("views_looked") != w["views"] or p.get("rear_of_bridge_seen") != w["rear_of_bridge_seen"]:
            f.append(f"{x['spec']}: views looked not as recorded for the shop")
    h = d.get("manual_review_backlog", {})
    if h.get("count") != sum(1 for x in d["records"] if x["photo_look"].get("automated") is False):
        f.append("header manual_review count")
    if h.get("pad_type_resting_on_by_eye_only") != sum(1 for x in d["records"] if x["pad_type"]["source"].startswith("BY-EYE")):
        f.append("header by-eye-only count")
    return f
