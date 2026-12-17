"""Part 10 dependency and repeatability check (2026-12-17). Writes results/22-final-check/evidence/check_deps.json.
Rules fixed before the run:
R1 repeatable: data_check.py, weight_definition.py, label_inventory.py, map_check.py, exp_weight.py, exp_weight_counter.py,
   review1_checks.py, build_final.py run again in dependency order give byte-identical outputs (SHA-256).
R2 inputs recorded: SHA-256 of the 9 part files and of the data files part 10 reads.
R3 dependency on the parts: a copy of front-29.json with one frame's depth changed (5.0 -> 6.0), fed by run_all.py
   --front, must make Q02 fail (the ledger must never drift from a part silently); a copy of final-29.json is not needed.
R4 nothing else changed: the normal test run passes in full (S01-S09 included)."""
import copy, hashlib, json, pathlib, subprocess

ROOT = pathlib.Path(__file__).resolve().parents[2]
PY = r"C:\Python313\python.exe"; S = "scripts/22-final-check/"; D = "results/22-final-check/"
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
OUTS = [("data_check.py", [D + "data_check.json"]), ("weight_definition.py", [D + "weight_definition.json"]),
        ("label_inventory.py", [D + "label_inventory.json"]), ("map_check.py", [D + "map_check.json"]),
        ("exp_weight.py", [D + "exp/exp_weight.json"]), ("exp_weight_counter.py", [D + "exp/exp_weight_counter.json"]),
        ("review1_checks.py", [D + "review1_checks.json"]), ("build_final.py", [D + "final-29.json"])]
INPUTS = ["results/12-lens/lens-29.json", "results/13-front/front-29.json", "results/14-hinge/hinge-29.json",
          "results/15-temple/temple-29.json", "results/16-temple-tip/tip-29.json", "results/18-nose-pads/nose-29.json",
          "results/19-depth-curve/depth-29.json", "results/20-look/look-29.json", "results/21-small-details/details-29.json",
          D + "part-status.json", D + "label-map.json"]
res = {"date": "2026-12-17", "rules": S + "check_deps.py docstring", "R1": {}, "R2": {}}
for script, outs in OUTS:
    before = {o: sha(ROOT / o) for o in outs}
    r = subprocess.run([PY, str(ROOT / S / script)], capture_output=True, cwd=str(ROOT))
    after = {o: sha(ROOT / o) for o in outs}
    res["R1"][script] = {"exit": r.returncode, "all_same": all(before[o] == after[o] for o in outs),
                         "changed": [o for o in outs if before[o] != after[o]]}
res["R2"] = {i: sha(ROOT / i) for i in INPUTS}
res["R2"]["shop sizes.json files (count)"] = len(list((ROOT / "data").glob("shop-frames*/*/*/sizes.json")))
front = json.loads((ROOT / "results/13-front/front-29.json").read_text(encoding="utf-8"))
bad = copy.deepcopy(front); bad["records"][0]["depth"]["value"] = 6.0
p = ROOT / "work/dep-front-copy.json"; p.write_text(json.dumps(bad), encoding="utf-8")
r = subprocess.run([PY, str(ROOT / "tests/run_all.py"), "--front", str(p)], capture_output=True, text=True,
                   encoding="utf-8", errors="replace", cwd=str(ROOT))
p.unlink()
failed = [ln.split()[1] for ln in r.stdout.splitlines() if ln.startswith("FAIL")]
res["R3"] = {"changed": "front depth of record 0: 5.0 -> 6.0", "failed_tests": failed, "Q02_caught": "Q02" in failed}
r = subprocess.run([PY, str(ROOT / "tests/run_all.py")], capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=str(ROOT))
res["R4"] = {"summary": r.stdout.strip().splitlines()[-1], "failed": [ln.split()[1] for ln in r.stdout.splitlines() if ln.startswith("FAIL")]}
res["all_pass"] = (all(v["all_same"] and v["exit"] == 0 for v in res["R1"].values()) and res["R3"]["Q02_caught"]
                   and not res["R4"]["failed"])
out = ROOT / D / "evidence/check_deps.json"; out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(res, indent=1), encoding="utf-8")
print(json.dumps({k: v for k, v in res.items() if k != "R2"}, indent=1))
