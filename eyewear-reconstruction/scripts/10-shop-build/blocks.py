"""Item 10: plain-text result blocks per TEST frame (both variants) for the research file, plus the
"W check" (listed W minus 2A + DBL, and the photo's W at the A + DBL scale).
Usage: python blocks.py RESULTS_TEST_DIR OUT.txt
"""
import json
import os
import sys


def f2(v):
    return "n/a" if v is None else f"{v:+.2f}"


def v2(v):
    return "n/a" if v is None else f"{v:.2f}"


def main(d, out):
    split = json.load(open(os.path.join(os.path.dirname(d.rstrip("\\/")), "split.json"), encoding="utf-8"))
    sets = {v: {f["id"]: f for f in json.load(open(os.path.join(d, f"set_test_{v}.json"), encoding="utf-8"))["frames"]} for v in ("F", "C")}
    lc = {x["file"]: x for x in json.load(open(os.path.join(d, "load_check.json"), encoding="utf-8"))["files"]}
    lines = []
    for fid in split["test"]:
        F, C = sets["F"][fid], sets["C"][fid]
        L = (C.get("listed") or F.get("listed"))
        lines.append(f"**{fid}.** Listed (SOURCE, whole mm): A {L['A']:.0f}, DBL {L['DBL']:.0f}, B {L['B']:.0f}, temple {L['temple']:.0f}, W {L['W']:.0f}; "
                     f"listed W - (2A + DBL) = {L['W'] - 2 * L['A'] - L['DBL']:+.0f} mm.")
        for v, e in (("F (scale = listed W; judged A, DBL, B, temple)", F), ("C (scale = listed A + DBL; judged W, B, temple)", C)):
            if e["status"] != "built":
                lines.append(f"- Variant {v}: FAIL, {e['reason']}.")
                continue
            m, er = e["model"], e["error_mm"]
            g = lc.get(f"{fid}_{v[0]}.glb", {})
            lines.append(f"- Variant {v}: model A boxed {v2(m['A_boxed'])} (error {f2(er['A_boxed'])}), A visible {v2(m['A_visible'])} ({f2(er['A_visible'])}); "
                         f"DBL boxed {v2(m['DBL_boxed'])} ({f2(er['DBL_boxed'])}), visible {v2(m['DBL_visible'])} ({f2(er['DBL_visible'])}); "
                         f"B boxed {v2(m['B_boxed'])} ({f2(er['B_boxed'])}), visible {v2(m['B_visible'])} ({f2(er['B_visible'])}); "
                         f"W {v2(m['W'])} ({f2(er['W'])}); temple ISO {v2(m['temple_iso'])} ({f2(er['temple_iso'])}), status: {e['temple_status']}"
                         f" (raw value {v2(m['temple_iso_lower_bound_or_raw'])}; measure.py L15 {v2(m['temple_L15_measure_py'])}, r21 rule, not ISO). "
                         f"Build {e['seconds_build']:.1f} s; GLB {e['glb_bytes']:,} bytes, {e['triangles']:,} triangles; parts {', '.join(e['parts'])}; "
                         f"three.js r160 load: {'loaded' if g.get('loaded') else 'NOT loaded'}, size {g.get('size_m')} m, {len(g.get('anchors', []))} anchors.")
        lines.append("")
    open(out, "w", encoding="utf-8").write("\n".join(lines))
    print("\n".join(lines))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
