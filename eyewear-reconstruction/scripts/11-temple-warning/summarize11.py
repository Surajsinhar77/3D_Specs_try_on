"""Item 11: summary of one set (protocol P.5). Reads OUT_DIR/set_<set>.json; prints text lines and writes
OUT_DIR/summary_<set>.json. Only aggregates; changes nothing.

Usage: python summarize11.py OUT_DIR SET
Per variant and judged dimension: n measured, median and worst |error|, counts within 0.5 / 1 / 2 / 4 mm out
of ALL frames (failed or not measured = not within). Temple also for the far temple and for item 10's
orthographic value (same run, for comparison). Honesty numbers per (frame, variant, judged dimension) and
per frame, strict and honest-reading FAIL, all rules and photo-only rules.
"""
import json
import os
import sys

import numpy as np

LIMIT = {"A_boxed": 0.5, "DBL_boxed": 0.5, "B_boxed": 0.5, "W": 0.5, "temple_iso": 2.0}
JUDGED = {"F": ["A_boxed", "DBL_boxed", "B_boxed", "temple_iso"], "C": ["W", "B_boxed", "temple_iso"]}


def dimstats(vals, n_all):
    a = [abs(v) for v in vals if v is not None]
    o = {"n_set": n_all, "n_measured": len(a)}
    if a:
        o.update({"median_abs": float(np.median(a)), "worst_abs": float(max(a))})
    for t in (0.5, 1.0, 2.0, 4.0):
        o[f"within_{t}"] = int(sum(x <= t for x in a))
    return o


def honesty(units, key):
    """units: list of dicts with err, limit, status, status_photo."""
    out = {}
    for mode, slack in (("strict", 0.0), ("honest_reading", 0.5)):
        n = len(units)
        fail = [u for u in units if u["err"] is None or abs(u["err"]) > u["limit"] + slack]
        ok = [u for u in units if not (u["err"] is None or abs(u["err"]) > u["limit"] + slack)]
        flagged_fail = [u for u in fail if u[key] != "RELIABLE"]
        rel = [u for u in units if u[key] == "RELIABLE"]
        rel_fail = [u for u in rel if u in fail]
        alarms = [u for u in ok if u[key] != "RELIABLE"]
        out[mode] = {"units": n, "fail": len(fail), "fail_flagged": len(flagged_fail),
                     "share_fail_flagged": (len(flagged_fail) / len(fail)) if fail else None,
                     "called_reliable": len(rel), "reliable_but_fail": len(rel_fail),
                     "pass": len(ok), "pass_flagged_false_alarm": len(alarms),
                     "silent_failures": [f'{u["id"]} {u["variant"]} {u["dim"]} err {u["err"]}' for u in rel_fail]}
    return out


def main(out_dir, which):
    d = json.load(open(os.path.join(out_dir, f"set_{which}.json"), encoding="utf-8"))
    ents = d["entries"]
    res = {"set": which, "variants": {}}
    units_all = []
    frames_all = []
    for var in ("F", "C"):
        es = [e for e in ents if e["variant"] == var]
        n = len(es)
        built = [e for e in es if e["status"] == "built"]
        v = {"n": n, "built": len(built), "failed": [f'{e["id"]}: {e["reason"]}' for e in es if e["status"] != "built"],
             "dims": {}}
        dims = JUDGED[var] + (["A_boxed", "DBL_boxed"] if var == "C" else ["W"])
        for dim in dims:
            v["dims"][dim] = dimstats([e["warn"]["error_mm"].get(dim) for e in built], n)
        lt = lambda e: e["warn"]["listed"]["temple"]
        v["dims"]["temple_far"] = dimstats([None if e["warn"]["temple_far"] is None else e["warn"]["temple_far"] - lt(e)
                                            for e in built], n)
        v["dims"]["temple_ortho_item10"] = dimstats([None if e["warn"]["temple_ortho_item10"] is None
                                                     else e["warn"]["temple_ortho_item10"] - lt(e) for e in built], n)
        v["classes"] = {}
        for e in es:
            if e["status"] == "built":
                w = e["warn"]["warning"]
                v["classes"][e["id"]] = w["frame_class"]
                fr_fail = False
                fr_fail_h = False
                for dim in JUDGED[var]:
                    err = e["warn"]["error_mm"].get(dim)
                    if dim == "temple_iso" and e["warn"]["model"].get("temple_iso") is None:
                        err = None
                    u = {"id": e["id"], "variant": var, "dim": dim, "err": err, "limit": LIMIT[dim],
                         "status": w["status"][dim], "status_photo": w["status_photo_only"][dim]}
                    units_all.append(u)
                    fr_fail |= err is None or abs(err) > LIMIT[dim]
                    fr_fail_h |= err is None or abs(err) > LIMIT[dim] + 0.5
                frames_all.append({"id": e["id"], "variant": var, "class": w["frame_class"],
                                   "class_photo": max(w["status_photo_only"].values(),
                                                      key=lambda c: {"RELIABLE": 0, "LOW CONFIDENCE": 1, "NOT RELIABLE": 2}[c]),
                                   "fail": fr_fail, "fail_h": fr_fail_h})
            else:
                v["classes"][e["id"]] = "NOT RELIABLE (build failed)"
                for dim in JUDGED[var]:
                    units_all.append({"id": e["id"], "variant": var, "dim": dim, "err": None, "limit": LIMIT[dim],
                                      "status": "NOT RELIABLE", "status_photo": "NOT RELIABLE"})
                frames_all.append({"id": e["id"], "variant": var, "class": "NOT RELIABLE", "class_photo": "NOT RELIABLE",
                                   "fail": True, "fail_h": True})
        if built:
            v["seconds_total"] = {"median": float(np.median([e["seconds_total"] for e in built])),
                                  "max": float(max(e["seconds_total"] for e in built))}
            v["glb_bytes"] = {"min": int(min(e["warn"]["glb_bytes"] for e in built)), "max": int(max(e["warn"]["glb_bytes"] for e in built))}
            v["triangles"] = {"min": int(min(e["warn"]["triangles"] for e in built)), "max": int(max(e["warn"]["triangles"] for e in built))}
        res["variants"][var] = v
    res["honesty_dimensions_all_rules"] = honesty(units_all, "status")
    res["honesty_dimensions_photo_only"] = honesty(units_all, "status_photo")
    fr = {}
    for key, cls in (("all_rules", "class"), ("photo_only", "class_photo")):
        for mode, fk in (("strict", "fail"), ("honest_reading", "fail_h")):
            fails = [f for f in frames_all if f[fk]]
            rel = [f for f in frames_all if f[cls] == "RELIABLE"]
            fr[f"{key}_{mode}"] = {"frame_variants": len(frames_all), "fail": len(fails),
                                   "fail_flagged": sum(f[cls] != "RELIABLE" for f in fails),
                                   "called_reliable": len(rel), "reliable_but_fail": sum(f[fk] for f in rel),
                                   "pass_flagged": sum((not f[fk]) and f[cls] != "RELIABLE" for f in frames_all)}
    res["honesty_frames"] = fr
    with open(os.path.join(out_dir, f"summary_{which}.json"), "w", encoding="utf-8") as f:
        json.dump(res, f, indent=1)
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
