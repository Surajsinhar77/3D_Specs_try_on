"""Part 9 dependency and repeatability check (2026-12-17, owner: write each point with reason and evidence, then save).
Writes results/21-small-details/evidence/check_deps.json. Rules fixed before the run:
R1 repeatable: data_check.py, page_context.py, zoom_side_print.py, compare_print.py, zoom_inside_front.py,
   build_details.py, details_counts.py run again in dependency order give byte-identical outputs (SHA-256).
R2 inputs recorded: SHA-256 of every input file part 9 reads.
R3 dependency on part 3: a copy of hinge-29.json with one frame's mounting_style flipped, fed by run_all.py --hinge,
   must make G05 fail (part 9 compares its marks with part 3; a changed part 3 must not pass silently).
R4 nothing else changed: the normal test run passes in full (S01-S08 included).
Not run here (written why): the OCR experiments (exp_print_ocr*.py) and review1_checks.py are evidence of decisions,
not inputs of details-29.json; their held-out set is spent (21-small-details.md 7 point 3)."""
import copy, hashlib, json, pathlib, subprocess

ROOT = pathlib.Path(__file__).resolve().parents[2]
PY = r"C:\Python313\python.exe"
S = "scripts/21-small-details/"; D = "results/21-small-details/"
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
ev = lambda sub: sorted(str(p.relative_to(ROOT)).replace("\\", "/") for p in (ROOT / D / "evidence" / sub).glob("*.png"))
OUTS = [("data_check.py", [D + "data_check.json"]), ("page_context.py", [D + "page_context.json"]),
        ("zoom_side_print.py", ev("side-print") + [D + "evidence/side-print/index.json"]),
        ("compare_print.py", [D + "print_vs_seller.json"]),
        ("zoom_inside_front.py", ev("inside") + ev("front-ends")
         + sorted(str(p.relative_to(ROOT)).replace("\\", "/") for p in (ROOT / D / "evidence").glob("*-sheet-*.png"))
         + [D + "evidence/inspection_index.json"]),
        ("build_details.py", [D + "details-29.json"]), ("details_counts.py", [D + "details_counts.json"])]
INPUTS = ["results/13-front/front-29.json", "results/14-hinge/hinge-29.json", D + "page_context.json",
          D + "temple-print-observed.json", D + "details-observed.json"]
res = {"date": "2026-12-17", "rules": S + "check_deps.py docstring", "R1": {}, "R2": {}}
for script, outs in OUTS:
    before = {o: sha(ROOT / o) for o in outs}
    subprocess.run([PY, str(ROOT / S / script)], check=True, capture_output=True, cwd=str(ROOT))
    after = {o: sha(ROOT / o) for o in outs}
    res["R1"][script] = {"files": len(outs), "all_same": all(before[o] == after[o] for o in outs),
                         "changed": [o for o in outs if before[o] != after[o]]}
res["R2"] = {i: sha(ROOT / i) for i in INPUTS}
res["R2"]["shop sizes.json files (count)"] = len(list((ROOT / "data").glob("shop-frames*/*/*/sizes.json")))
res["R2"]["details-29.json"] = sha(ROOT / D / "details-29.json")
h = json.loads((ROOT / "results/14-hinge/hinge-29.json").read_text(encoding="utf-8"))
bad = copy.deepcopy(h); r0 = bad["records"][0]
r0["mounting_style"]["value"] = ("mounting style not determined" if r0["mounting_style"]["value"] == "rivet-like marks visible"
                                 else "rivet-like marks visible")
p = ROOT / "work/dep-hinge-copy.json"; p.write_text(json.dumps(bad), encoding="utf-8")
r = subprocess.run([PY, str(ROOT / "tests/run_all.py"), "--hinge", str(p)], capture_output=True, text=True,
                   encoding="utf-8", errors="replace", cwd=str(ROOT))
p.unlink()
failed = [ln.split()[1] for ln in r.stdout.splitlines() if ln.startswith("FAIL")]
res["R3"] = {"changed_frame": r0["spec"], "failed_tests": failed, "G05_caught": "G05" in failed}
r = subprocess.run([PY, str(ROOT / "tests/run_all.py")], capture_output=True, text=True, encoding="utf-8",
                   errors="replace", cwd=str(ROOT))
res["R4"] = {"summary": r.stdout.strip().splitlines()[-1],
             "failed": [ln.split()[1] for ln in r.stdout.splitlines() if ln.startswith("FAIL")]}
res["all_pass"] = all(v["all_same"] for v in res["R1"].values()) and res["R3"]["G05_caught"] and not res["R4"]["failed"]
(ROOT / D / "evidence/check_deps.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
print(json.dumps(res, indent=1))
