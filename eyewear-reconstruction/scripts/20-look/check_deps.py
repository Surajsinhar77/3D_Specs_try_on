"""Part 8 dependency and repeatability check (2026-12-17, owner: "yes with each point valid reason and evidence" to save
the look). Writes results/20-look/evidence/check_deps.json. Rules fixed before the run:
R1 repeatable: data_check.py, exp_feasibility.py, exp_colour_counter.py, zoom_look.py and build_look.py run again (in
   dependency order) give byte-identical outputs (SHA-256), so every number cited in 20-look.md can be re-made.
R2 inputs recorded: SHA-256 of every input file part 8 reads (a later change of an input is visible).
R3 the STOP guard works: with a copy of exp_colour_counter.json whose CT2 says pass, build_look.py must refuse to
   build (photo colour must not enter silently). The copy is fed by swapping the file and restoring it at once.
R4 nothing else changed: the normal test run passes in full (S01-S08 included)."""
import hashlib, json, pathlib, shutil, subprocess

ROOT = pathlib.Path(__file__).resolve().parents[2]
PY = r"C:\Python313\python.exe"
L = "results/20-look/"
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
ZOOM = sorted(str(p.relative_to(ROOT)).replace("\\", "/") for p in (ROOT / L / "evidence/zoom").glob("*-look.png"))
OUTS = {"data_check.py": [L + "data_check.json"],
        "exp_feasibility.py": [L + "exp/exp_feasibility.json", L + "exp/exp_feasibility.jpg"],
        "exp_colour_counter.py": [L + "exp/exp_colour_counter.json"],
        "zoom_look.py": ZOOM,
        "build_look.py": [L + "look-29.json"]}
INPUTS = ["results/13-front/front-29.json", L + "look-observed-29.json", L + "render-presets.json",
          L + "exp/exp_colour_counter.json"]
res = {"date": "2026-12-17", "rules": "scripts/20-look/check_deps.py docstring", "R1": {}, "R2": {}}
for script, outs in OUTS.items():          # dependency order
    before = {o: sha(ROOT / o) for o in outs}
    subprocess.run([PY, str(ROOT / "scripts/20-look" / script)], check=True, capture_output=True, cwd=str(ROOT))
    after = {o: sha(ROOT / o) for o in outs}
    res["R1"][script] = {"files": len(outs), "all_same": all(before[o] == after[o] for o in outs),
                         "changed": [o for o in outs if before[o] != after[o]]}
res["R2"] = {i: sha(ROOT / i) for i in INPUTS}
res["R2"]["shop sizes.json files (count)"] = len(list((ROOT / "data").glob("shop-frames*/*/*/sizes.json")))
# R3
cc = ROOT / L / "exp/exp_colour_counter.json"; keep = ROOT / "work/exp_colour_counter.keep.json"
shutil.copy2(cc, keep)
try:
    d = json.loads(cc.read_text(encoding="utf-8")); d["CT2"]["pass"] = True
    cc.write_text(json.dumps(d), encoding="utf-8")
    out_before = sha(ROOT / L / "look-29.json")
    r = subprocess.run([PY, str(ROOT / "scripts/20-look/build_look.py")], capture_output=True, text=True,
                       encoding="utf-8", errors="replace", cwd=str(ROOT))
    res["R3"] = {"refused": r.returncode != 0 and "STOP" in (r.stderr + r.stdout),
                 "look-29.json untouched": sha(ROOT / L / "look-29.json") == out_before}
finally:
    shutil.copy2(keep, cc); keep.unlink()
res["R3"]["counter file restored"] = sha(cc) == res["R2"][L + "exp/exp_colour_counter.json"]
# R4
r = subprocess.run([PY, str(ROOT / "tests/run_all.py")], capture_output=True, text=True, encoding="utf-8",
                   errors="replace", cwd=str(ROOT))
res["R4"] = {"summary": r.stdout.strip().splitlines()[-1],
             "failed": [ln.split()[1] for ln in r.stdout.splitlines() if ln.startswith("FAIL")]}
res["all_pass"] = (all(v["all_same"] for v in res["R1"].values()) and res["R3"]["refused"]
                   and res["R3"]["look-29.json untouched"] and res["R3"]["counter file restored"] and not res["R4"]["failed"])
dest = ROOT / L / "evidence/check_deps.json"
dest.write_text(json.dumps(res, indent=1), encoding="utf-8")
print(json.dumps(res, indent=1))
