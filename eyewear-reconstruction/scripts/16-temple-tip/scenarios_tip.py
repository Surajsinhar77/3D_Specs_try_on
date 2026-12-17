"""Temple-tip verification scenarios (2026-12-15). Temporary files in try-ON/work, deleted at the end.
A broken copies (each must be REJECTED by the named test): A1 a reference changed -> P02; A2 tip height relabelled
'PHOTO-DERIVED' -> P03; A3 side-to-side thickness 5.0 -> P04; A4 an outline coordinate 1.2 -> P05.
B a name rule planted in a copy of the build code -> P06.
C degenerate data: build with an EMPTY three-quarter file -> no crash; all outlines NOT MEASURABLE; P-tests on it.
D two builds -> identical records, equal to tip-29.json."""
import json, copy, subprocess, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
WORK = ROOT.parents[0] / "work"; PY = sys.executable
RUN = str(ROOT / "tests/run_all.py"); BUILD = str(ROOT / "scripts/16-temple-tip/build_tip.py")
base = json.loads((ROOT / "results/16-temple-tip/tip-29.json").read_text(encoding="utf-8")); tmp = []


def fails(name, d):
    p = WORK / name; p.write_text(json.dumps(d), encoding="utf-8"); tmp.append(p)
    out = subprocess.run([PY, RUN, "--tip", str(p)], capture_output=True, text=True).stdout
    return sorted({l.split()[1] for l in out.splitlines() if l.startswith("FAIL")}), out.strip().splitlines()[-1]


aura = lambda d: next(r for r in d["records"] if r["spec"] == "Aura")
c = copy.deepcopy(base); aura(c)["right"]["references_from_temple"]["tip_angle"]["value"] = 31.0; print("A1", *fails("t_p1.json", c))
c = copy.deepcopy(base); aura(c)["right"]["tip_height"]["source"] = "PHOTO-DERIVED (fake)"; print("A2", *fails("t_p2.json", c))
c = copy.deepcopy(base); aura(c)["left"]["side_to_side_thickness"]["value"] = 5.0; print("A3", *fails("t_p3.json", c))
c = copy.deepcopy(base); aura(c)["projected_outline"]["value"][0][0] = 1.2; print("A4", *fails("t_p4.json", c))

sys.path.insert(0, str(ROOT / "tests"))
import framework, test_tip  # noqa: E402
bad = ROOT / "scripts/16-temple-tip/_t_bad.py"; tmp.append(bad)
bad.write_text((ROOT / "scripts/16-temple-tip/build_tip.py").read_text(encoding="utf-8") + '\nif spec == "Mandi":\n    pass\n', encoding="utf-8")
p06 = next(t for t in framework.REGISTRY if t["id"] == "P06")
print("B real code:", p06["fn"]() or "PASS")
test_tip.CODE["paths"] = ["scripts/16-temple-tip/_t_bad.py"]; print("B planted name rule:", p06["fn"]() or "PASS (NOT CAUGHT)")

e2 = WORK / "t_e2_empty.json"; e2.write_text("[]", encoding="utf-8"); tmp.append(e2)
o = WORK / "t_tip_degenerate.json"; tmp.append(o)
r = subprocess.run([PY, BUILD, "--e2", str(e2), "--out", str(o)], capture_output=True, text=True)
if r.returncode != 0:
    print("C BUILD CRASHED:", r.stderr.strip().splitlines()[-1])
else:
    d = json.loads(o.read_text(encoding="utf-8"))
    nm = sum(not isinstance(x["projected_outline"]["value"], list) for x in d["records"])
    print(f"C build ok; outlines NOT MEASURABLE on {nm} of {len(d['records'])}")

d1, d2 = WORK / "t_d1.json", WORK / "t_d2.json"; tmp += [d1, d2]
for p in (d1, d2):
    subprocess.run([PY, BUILD, "--out", str(p)], capture_output=True, text=True, check=True)
r1 = json.loads(d1.read_text(encoding="utf-8"))["records"]; r2 = json.loads(d2.read_text(encoding="utf-8"))["records"]
print("D run1 == run2:", r1 == r2, "| == tip-29.json:", r1 == base["records"])
for p in tmp:
    p.unlink(missing_ok=True)
print("temporary files deleted:", len(tmp))
