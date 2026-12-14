"""Item 11: measure a built GLB (item 10's judge.py, imported unchanged: measure.py dims, errors against
the listed sizes, overlay picture), then the self-check warning of protocol P.3 and the U95 of P.2/P.3.
The warning uses ONLY run-time inputs: the build record (photos, the one scale number) and, for rule (i)
only, the listed FRONT numbers not used as the scale. The listed temple is never used by any rule.
The class and reasons are also written into the GLB's asset extras (item 8).

Usage: python judge11.py FRAME_ID VARIANT OUT_DIR
Writes OUT_DIR/FRAME_ID_VARIANT_judge.json (item 10) and _warn.json (item 11).
"""
import json
import math
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build11  # noqa: E402  (data roots)
import judge as j10  # noqa: E402  (item 10, unchanged)

shopio = build11.shopio
LIMIT = {"A_boxed": 0.5, "DBL_boxed": 0.5, "B_boxed": 0.5, "W": 0.5, "temple_iso": 2.0}   # item 1
JUDGED = {"F": ["A_boxed", "DBL_boxed", "B_boxed", "temple_iso"], "C": ["W", "B_boxed", "temple_iso"]}
CROSS = {"F": [("A_boxed", "A"), ("DBL_boxed", "DBL"), ("B_boxed", "B")], "C": [("W", "W"), ("B_boxed", "B")]}
TEMPLE_DISAGREE_MM = 3.0      # P.3 (iii)
FIT_POOR = 0.60               # P.3 (vi), 1 - IoU of the side-camera fit (D7, set from old frames before the freeze)
RANK = {"RELIABLE": 0, "LOW CONFIDENCE": 1, "NOT RELIABLE": 2}


def u95_front(value, s, scale_number):
    """P.3 (v): 1 px edge error per edge and the whole-mm rounding of the one scale number."""
    if value is None:
        return None
    a = math.sqrt(2.0) * 1.0 * s
    b = value * (0.5 / math.sqrt(3.0)) / scale_number
    return 2.0 * math.sqrt(a * a + b * b)


def set_asset_extras(glb, extra):
    data = open(glb, "rb").read()
    jl = struct.unpack_from("<I", data, 12)[0]
    gj = json.loads(data[20:20 + jl].decode("utf-8"))
    binchunk = data[20 + jl:]
    gj["asset"].setdefault("extras", {}).update(extra)
    js = json.dumps(gj, separators=(",", ":")).encode("utf-8")
    js += b" " * ((-len(js)) % 4)
    with open(glb, "wb") as f:
        f.write(struct.pack("<4sII", b"glTF", 2, 12 + 8 + len(js) + len(binchunk)))
        f.write(struct.pack("<II", len(js), 0x4E4F534A))
        f.write(js)
        f.write(binchunk)
    return 12 + 8 + len(js) + len(binchunk)


def warn(b, model, variant, listed_front):
    """Return per-dimension status + reasons, frame class, and the rule each reason came from."""
    s = b["front"]["mm_per_px_front"]
    scale_number = b["item11"]["scale_number"]
    pers = b["side"].get("persp", {})
    u95 = {k: u95_front(model.get(k), s, scale_number) for k in ("A_boxed", "DBL_boxed", "B_boxed", "W")}
    u95["temple_iso"] = pers.get("temple_U95_mm")
    st = {k: ("RELIABLE", []) for k in JUDGED[variant]}

    def flag(k, level, reason, rule):
        cur, rs = st[k]
        rs.append({"rule": rule, "level": level, "reason": reason})
        if RANK[level] > RANK[cur]:
            cur = level
        st[k] = (cur, rs)

    frame_reasons = []
    # (i) size conflict, listed front numbers NOT used as the scale (cross-check only)
    conflicts = []
    for mk, lk in CROSS[variant]:
        mv, lv = model.get(mk), listed_front.get(lk)
        if mv is None or lv is None:
            continue
        tol = 0.5 + 0.5 + (u95.get(mk) or 0.0)
        if abs(mv - lv) > tol:
            conflicts.append(f"listed {lk} = {lv:g} mm, model {mv:.2f} mm (tolerance {tol:.2f})")
    if conflicts:
        frame_reasons.append({"rule": "i", "reason": "size conflict: " + "; ".join(conflicts) +
                              ". The scale number is in doubt: see both scalings (F and C)."})
        for k in st:
            flag(k, "LOW CONFIDENCE", "size conflict between the listed numbers and the photos", "i")
    # (ii) photo edges
    fr, si = b["front"], b["side"]
    if fr.get("front_touches_side_edge") and "W" in st:
        flag("W", "NOT RELIABLE", "front cut by the front photo's side edge: W not measurable", "ii")
    if fr.get("front_touches_top_bottom") and "temple_iso" in st:
        flag("temple_iso", "NOT RELIABLE", "front photo cut at top or bottom", "ii")
    if (si.get("front_cut_side_edge") or si.get("front_cut_top_bottom")) and "temple_iso" in st:
        flag("temple_iso", "NOT RELIABLE", "side photo's front end cut by the photo edge", "ii")
    # (iii) near / far temple
    if "temple_iso" in st:
        d = pers.get("near_minus_far_mm")
        if pers.get("temple_far_iso_mm") is None:
            flag("temple_iso", "LOW CONFIDENCE", "far temple not found or not measurable: not cross-checked", "iii")
        elif abs(d) > TEMPLE_DISAGREE_MM:
            flag("temple_iso", "LOW CONFIDENCE", f"near and far temples disagree by {d:+.1f} mm", "iii")
    # (iv) not measurable
    for k in st:
        if model.get(k) is None:
            flag(k, "NOT RELIABLE", "not measurable (part not found, trace too short or photo cut)", "iv")
    # (v) U95 above the limit
    for k in st:
        if model.get(k) is None:
            continue
        if u95.get(k) is None:
            flag(k, "LOW CONFIDENCE", "no U95 (bootstrap failed)", "v")
        elif u95[k] > LIMIT[k]:
            flag(k, "LOW CONFIDENCE", f"U95 {u95[k]:.2f} mm above the item 1 limit {LIMIT[k]} mm", "v")
    # (vi) side camera fit
    if "temple_iso" in st and pers.get("status") == "fitted":
        q = pers.get("fit_one_minus_iou")
        if q is not None and q > FIT_POOR:
            flag("temple_iso", "LOW CONFIDENCE", f"side-camera fit poor (1 - IoU = {q:.2f} > {FIT_POOR})", "vi")
    elif "temple_iso" in st:
        flag("temple_iso", "NOT RELIABLE", f"side camera not fitted ({pers.get('status')})", "vi")
    frame_class = max((v[0] for v in st.values()), key=lambda c: RANK[c])
    return {"status": {k: v[0] for k, v in st.items()}, "reasons": {k: v[1] for k, v in st.items()},
            "frame_reasons": frame_reasons, "frame_class": frame_class, "u95": u95}


def photo_only(w):
    """The same statuses with rule (i) left out (for the honesty numbers without the listed cross-check)."""
    out = {}
    for k, rs in w["reasons"].items():
        lv = "RELIABLE"
        for r in rs:
            if r["rule"] != "i" and RANK[r["level"]] > RANK[lv]:
                lv = r["level"]
        out[k] = lv
    return out


def main(fid, variant, out_dir):
    res = j10.main(fid, variant, out_dir)
    b = json.load(open(os.path.join(out_dir, f"{fid}_{variant}_build.json"), encoding="utf-8"))
    L = shopio.listed(fid)
    listed_front = {k: L.get(k) for k in ("W", "A", "DBL", "B")}    # cross-check numbers (rule i only)
    model = dict(res["model"])
    w = warn(b, model, variant, listed_front)
    w["status_photo_only"] = photo_only(w)
    pers = b["side"].get("persp", {})
    out = {"id": fid, "variant": variant, "warning": w, "model": model, "error_mm": res["error_mm"],
           "listed": L, "judged": JUDGED[variant], "temple_near": pers.get("temple_near_iso_mm"),
           "temple_far": pers.get("temple_far_iso_mm"), "temple_ortho_item10": pers.get("ortho_temple_iso_mm_item10"),
           "camera": {k: pers.get(k) for k in ("yaw_deg", "pitch_deg", "roll_deg", "D_mm", "f_px", "wrap_deg",
                                                "fit_one_minus_iou", "tip_mismatch_mm", "status", "far_trace")},
           "seconds_build": b["seconds"], "glb_bytes": None, "triangles": b["triangles"], "parts": b["parts"]}
    glb = os.path.join(out_dir, f"{fid}_{variant}.glb")
    out["glb_bytes"] = set_asset_extras(glb, {
        "confidence": w["frame_class"], "confidence_status_per_dimension": w["status"],
        "confidence_reasons": {k: [r["reason"] for r in v] for k, v in w["reasons"].items()},
        "confidence_frame_reasons": [r["reason"] for r in w["frame_reasons"]],
        "confidence_rule": "research/11-temple-warning.md P.3 (rules i to vi)",
        "camera_model": "front: near-orthographic; side: pinhole fitted to the front ring and the mirror-twin temple tips (item 11 P.2, D4-D6)",
        "u95_mm": w["u95"]})
    with open(os.path.join(out_dir, f"{fid}_{variant}_warn.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1, default=float)
    print(fid, variant, w["frame_class"], w["status"])
    return out


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3])
