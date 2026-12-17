"""Study 17, S4 (C4): side-view values that unchanged code cannot give on new frames.

Usage: python s4_side_values.py SET      (reads work/17-study/mirror/<SET>/...; writes
                                           work/17-study/mirror/<SET>/results/17-study/side_values.json)
Same rules, re-stated, each with the line it comes from:
  - measured set: view == "true side" and not tip_cut and fit_sane      (build_temple.py lines 30-33)
  - seller L: Zenni "Temple Length" first number; EyeBuyDirect "Arm Width (...)"  (build_temple.py 21-26)
  - temple (band) height mm = round(band_px x L / (l1_px + l2_px), 1)    (build_temple.py line 97)
  - strip share: the function strip_share() taken from scripts/16-temple-tip/corrected_height.py by
    parsing its source (ast): only its imports and that one function run; its module code (which writes
    results/16-temple-tip/corrected_height.json) does NOT run.
  - single-arm height = round(height x (1 - share), 2)                    (corrected_height.py line 41)
"""
import ast
import json
import os
import pathlib
import re
import sys

ER = pathlib.Path(__file__).resolve().parents[2]


def load_function(path, name):
    tree = ast.parse(path.read_text(encoding="utf-8"))
    keep = [n for n in tree.body if isinstance(n, (ast.Import, ast.ImportFrom))
            or (isinstance(n, ast.FunctionDef) and n.name == name)]
    ns = {}
    exec(compile(ast.Module(body=keep, type_ignores=[]), str(path), "exec"), ns)
    return ns[name]


strip_share = load_function(ER / "scripts/16-temple-tip/corrected_height.py", "strip_share")


def seller_L(s):
    if "listed_sizes_as_written" in s:
        return float(re.match(r"\s*(\d+(?:\.\d+)?)", s["listed_sizes_as_written"]["Temple Length"]).group(1))
    return float(s["listed_sizes_mm"]["Arm Width (temple length; EyeBuyDirect's own label)"])


def main():
    M = ER / "work" / "17-study" / "mirror" / sys.argv[1]
    iso = json.loads((M / "results/15-temple/checks/bend_iso/bend_iso.json").read_text(encoding="utf-8"))
    sizes = {}
    for sz in (M / "data").glob("shop-frames*/*/*/sizes.json"):
        s = json.loads(sz.read_text(encoding="utf-8"))
        sizes[str(s["product_id"])] = s
    out = {}
    for b in iso:
        pid = str(b["product_id"]); t = b["temples"].get("single", {})
        rec = {"spec": b["spec"], "view": b["view"], "tip_cut": b["tip_cut"], "fit_sane": t.get("fit_sane")}
        if b["view"] == "true side" and not b["tip_cut"] and t.get("fit_sane"):
            L = seller_L(sizes[pid])
            h = round(t["band_px"] * L / (t["l1_px"] + t["l2_px"]), 1)
            sh, n = strip_share(b)
            rec.update({"status": "measured", "L": L, "band_height_mm": h, "strip_share": sh, "columns_with_line": n,
                        "single_arm_mm": round(h * (1 - sh), 2) if sh is not None else None,
                        "mm_per_px": round(L / (t["l1_px"] + t["l2_px"]), 5), "r_iso": t["r_iso"],
                        "tip_axis_angle_deg": t["tip_axis_angle_deg"]})
        else:
            rec["status"] = "not measured (gate)"
        out[pid] = rec
    dst = M / "results/17-study"; dst.mkdir(parents=True, exist_ok=True)
    (dst / "side_values.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print("records", len(out), "measured", sum(v["status"] == "measured" for v in out.values()))


if __name__ == "__main__":
    main()
