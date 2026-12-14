"""Item 11: per-frame text blocks for the research file, from OUT_DIR/set_<set>.json (prints only;
written after the freeze, changes no result).
Usage: python blocks11.py OUT_DIR SET OUT.txt
"""
import json
import os
import sys

out_dir, which, outp = sys.argv[1:4]
d = json.load(open(os.path.join(out_dir, f"set_{which}.json"), encoding="utf-8"))
lines = []
by = {}
for e in d["entries"]:
    by.setdefault(e["id"], {})[e["variant"]] = e
f2 = lambda v: "-" if v is None else f"{v:.2f}"
for fid, vv in by.items():
    any_e = next(iter(vv.values()))
    L = any_e["warn"]["listed"] if any_e["status"] == "built" else None
    head = f"**{fid}.**"
    if L:
        head += (f" Listed: A {L['A']:g}, DBL {L['DBL']:g}, B {L['B']:g}, temple {L['temple']:g}, W {L['W']:g}"
                 f" (W - (2A + DBL) = {L['W'] - 2 * L['A'] - L['DBL']:+g}).")
    lines.append(head)
    for var in ("F", "C"):
        e = vv.get(var)
        if e is None:
            continue
        if e["status"] != "built":
            lines.append(f"- {var}: FAIL ({e['reason']}). Class: NOT RELIABLE (build failed).")
            continue
        w = e["warn"]
        er, m = w["error_mm"], w["model"]
        if var == "F":
            dims = f"A boxed {f2(m['A_boxed'])} ({er['A_boxed']:+.2f}), DBL boxed {f2(m['DBL_boxed'])} ({er['DBL_boxed']:+.2f}), B boxed {f2(m['B_boxed'])} ({er['B_boxed']:+.2f})"
        else:
            dims = (f"W {f2(m['W'])} ({'-' if er['W'] is None else format(er['W'], '+.2f')}), B boxed {f2(m['B_boxed'])} ({er['B_boxed']:+.2f})"
                    f" (A boxed {er['A_boxed']:+.2f}, DBL boxed {er['DBL_boxed']:+.2f}: not independent)")
        lt = L["temple"]
        tn, tf, to = w["temple_near"], w["temple_far"], w["temple_ortho_item10"]
        tj = m.get("temple_iso")
        temple = (f"temple (judged) {f2(tj)}" + ("" if tj is None else f" ({tj - lt:+.2f})") +
                  f"; near {f2(tn)}, far {f2(tf)}" + ("" if tf is None else f" ({tf - lt:+.2f})") +
                  f"; item 10 orthographic {f2(to)}" + ("" if to is None else f" ({to - lt:+.2f})"))
        c = w["camera"]
        cam = (f"camera yaw {f2(c.get('yaw_deg'))} deg, pitch {f2(c.get('pitch_deg'))}, D {f2(c.get('D_mm'))} mm, "
               f"1-IoU {f2(c.get('fit_one_minus_iou'))}, tip mismatch {f2(c.get('tip_mismatch_mm'))} mm")
        ww = w["warning"]
        reasons = []
        for r in ww["frame_reasons"]:
            reasons.append(f"[{r['rule']}] {r['reason']}")
        for k, rs in ww["reasons"].items():
            for r in rs:
                if r["rule"] != "i":
                    reasons.append(f"{k} [{r['rule']}] {r['reason']}")
        lines.append(f"- {var}: {dims}; {temple}. U95 temple {f2(ww['u95'].get('temple_iso'))} mm. {cam}.")
        lines.append(f"  Class {ww['frame_class']} (per dimension {ww['status']}; photo-only rules {ww['status_photo_only']}).")
        lines.append(f"  Reasons: " + " | ".join(reasons))
        lines.append(f"  Time {e['seconds_total']:.1f} s (build + judge + overlay); GLB {w['glb_bytes']:,} bytes; {w['triangles']:,} triangles.")
    lines.append("")
open(outp, "w", encoding="utf-8").write("\n".join(lines))
print("\n".join(lines))
