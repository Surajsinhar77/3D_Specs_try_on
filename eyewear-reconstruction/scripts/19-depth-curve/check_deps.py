"""Part 7 dependency and repeatability check (2026-12-16, owner: "check all the dependency and test case then you can
save"). Writes results/19-depth-curve/check_deps.json. Rules fixed before the run:
R1 repeatable: build_depth.py, exp_angle.py and exp_methods.py run again give byte-identical outputs (SHA-256).
R2 dependency on the front: a copy of front-29.json with one frame's depth changed (5.0 -> 6.0) fed to run_all.py
   --front must make D03 fail (part 7 copies the front's guesses, so a changed front must not pass silently).
R3 inputs recorded: SHA-256 of every input file part 7 reads.
R4 nothing else changed: the snapshot tests S01-S06 pass in the normal run."""
import copy, hashlib, json, pathlib, subprocess

ROOT = pathlib.Path(__file__).resolve().parents[2]
PY = r"C:\Python313\python.exe"
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
OUTS = {"build_depth.py": ["results/19-depth-curve/depth-29.json"],
        "exp_angle.py": ["results/19-depth-curve/exp/exp_angle.json", "results/19-depth-curve/exp/exp_angle.jpg"],
        "exp_methods.py": ["results/19-depth-curve/exp/exp_methods.json"]}
INPUTS = ["results/13-front/front-29.json", "results/15-temple/checks/bend_iso/bend_iso.json",
          "results/19-depth-curve/exp/exp_angle.json", "results/19-depth-curve/exp/exp_methods.json"]
res = {"date": "2026-12-16", "rules": "scripts/19-depth-curve/check_deps.py docstring", "R1": {}, "R3": {}}
for script in ("exp_angle.py", "exp_methods.py", "build_depth.py"):          # dependency order
    before = {o: sha(ROOT / o) for o in OUTS[script]}
    subprocess.run([PY, str(ROOT / "scripts/19-depth-curve" / script)], check=True, capture_output=True, cwd=str(ROOT))
    after = {o: sha(ROOT / o) for o in OUTS[script]}
    res["R1"][script] = {o: {"same": before[o] == after[o], "sha256": after[o]} for o in before}
front = json.loads((ROOT / "results/13-front/front-29.json").read_text(encoding="utf-8"))
bad = copy.deepcopy(front); bad["records"][0]["depth"]["value"] = 6.0
p = ROOT / "work/dep-front-copy.json"; p.write_text(json.dumps(bad), encoding="utf-8")
r = subprocess.run([PY, str(ROOT / "tests/run_all.py"), "--front", str(p)], capture_output=True, text=True,
                   encoding="utf-8", errors="replace", cwd=str(ROOT))
p.unlink()
failed = [ln.split()[1] for ln in r.stdout.splitlines() if ln.startswith("FAIL")]
res["R2"] = {"planted": "front-29 copy, first frame depth 5.0 -> 6.0", "failed_tests": failed, "D03_caught": "D03" in failed}
res["R3"] = {i: sha(ROOT / i) for i in INPUTS}
r = subprocess.run([PY, str(ROOT / "tests/run_all.py")], capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=str(ROOT))
res["R4"] = {"summary": r.stdout.strip().splitlines()[-1],
             "snapshot_tests": [ln[:8] for ln in r.stdout.splitlines() if ln[5:7] == "S0"]}
res["all_pass"] = (all(v["same"] for d in res["R1"].values() for v in d.values()) and res["R2"]["D03_caught"]
                   and "ACCEPTED" in res["R4"]["summary"])
(ROOT / "results/19-depth-curve/check_deps.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
print(json.dumps(res, indent=1))
