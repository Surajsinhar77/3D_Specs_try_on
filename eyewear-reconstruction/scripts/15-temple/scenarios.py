"""Temple verification scenarios (2026-12-15, owner: 'verify once again with different scenario, check all the dependency').
A. Broken candidates must be REJECTED by the right test:
   A1 Aura right root moved +1 mm in x -> T02 (and T06: path no longer starts at the root)
   A2 Aura right l2 + 0.5 mm -> T03
   A3 Aura (a GUESS spec) relabelled 'PHOTO SHAPE' -> T05
   A4 Aura r changed 0.634 -> 0.700 -> T04
B. Dependency: a hinge copy with every pivot x + 1.0 mm -> rebuild the temple from it: every root x must move by
   exactly +1.0; that temple must then FAIL T02 against the real hinge (a stale or mismatched temple is caught).
C. Leave-one-out: median r and tip angle with each of the 5 measured specs left out; the change in l1 on 140 mm.
D. Repeatability: two builds (--out) give identical records, and equal to results/15-temple/temple-29.json.
Temporary files go to try-ON/work/ and are deleted at the end."""
import json, copy, statistics, subprocess, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
WORK = ROOT.parents[0] / "work"
PY = sys.executable
RUN = str(ROOT / "tests/run_all.py"); BUILD = str(ROOT / "scripts/15-temple/build_temple.py")
base = json.loads((ROOT / "results/15-temple/temple-29.json").read_text(encoding="utf-8"))
tmp = []


def fails(cand):
    p = WORK / cand[0]; p.write_text(json.dumps(cand[1]), encoding="utf-8"); tmp.append(p)
    out = subprocess.run([PY, RUN, "--temple", str(p)], capture_output=True, text=True).stdout
    return sorted({l.split()[1] for l in out.splitlines() if l.startswith("FAIL")}), out.strip().splitlines()[-1]


def aura(d):
    return next(r for r in d["records"] if r["spec"] == "Aura")


print("A. broken candidates")
c = copy.deepcopy(base); aura(c)["right"]["root"]["value"][0] += 1.0
print("  A1 root +1 mm:", *fails(("t_a1.json", c)))
c = copy.deepcopy(base); aura(c)["right"]["length_of_drop_l2"]["value"] += 0.5
print("  A2 l2 + 0.5:", *fails(("t_a2.json", c)))
c = copy.deepcopy(base); aura(c)["right"]["bend_ratio_r"]["source"] = "PHOTO SHAPE (fake)"
print("  A3 relabel:", *fails(("t_a3.json", c)))
c = copy.deepcopy(base); aura(c)["right"]["bend_ratio_r"]["value"] = 0.7
print("  A4 r 0.700:", *fails(("t_a4.json", c)))

print("B. dependency on the hinge")
h = json.loads((ROOT / "results/14-hinge/hinge-29.json").read_text(encoding="utf-8"))
for r in h["records"]:
    for s in ("right", "left"):
        r[s]["pivot_x"]["value"] = round(r[s]["pivot_x"]["value"] + 1.0, 2)
hp = WORK / "t_hinge_shift.json"; hp.write_text(json.dumps(h), encoding="utf-8"); tmp.append(hp)
tp = WORK / "t_temple_from_shift.json"; tmp.append(tp)
subprocess.run([PY, BUILD, "--hinge", str(hp), "--out", str(tp)], capture_output=True, text=True, check=True)
t2 = json.loads(tp.read_text(encoding="utf-8"))
moved = [round(b[s]["root"]["value"][0] - a[s]["root"]["value"][0], 2) for a, b in zip(base["records"], t2["records"]) for s in ("right", "left")]
print("  root x moved by:", sorted(set(moved)), "on", len(moved), "sides")
out = subprocess.run([PY, RUN, "--temple", str(tp)], capture_output=True, text=True).stdout
print("  temple built from the shifted hinge, tested against the real hinge:",
      sorted({l.split()[1] for l in out.splitlines() if l.startswith("FAIL")}), out.strip().splitlines()[-1])

print("C. leave-one-out")
iso = {r["product_id"]: r for r in json.loads((ROOT / "results/15-temple/checks/bend_iso/bend_iso.json").read_text(encoding="utf-8"))}
M = base["measured_set"]
for left_out in M:
    rest = [p for p in M if p != left_out]
    mr = statistics.median(iso[p]["temples"]["single"]["r_iso"] for p in rest)
    ma = statistics.median(iso[p]["temples"]["single"]["tip_axis_angle_deg"] for p in rest)
    print(f"  without {left_out}: median r {mr:.4f} (l1 on 140 mm {mr * 140:.1f}), tip angle {ma:.2f}")
pop = base["populations"]["fullrim"]
print(f"  all {len(M)}: median r {pop['r']} (l1 on 140 mm {pop['r'] * 140:.1f}), tip angle {pop['a']}")

print("D. repeatability")
d1, d2 = WORK / "t_d1.json", WORK / "t_d2.json"; tmp += [d1, d2]
for p in (d1, d2):
    subprocess.run([PY, BUILD, "--out", str(p)], capture_output=True, text=True, check=True)
r1 = json.loads(d1.read_text(encoding="utf-8"))["records"]; r2 = json.loads(d2.read_text(encoding="utf-8"))["records"]
print("  run 1 == run 2:", r1 == r2, "| == temple-29.json:", r1 == base["records"])

print("E. T08 catches a product-name rule")
sys.path.insert(0, str(ROOT / "tests"))
import framework, test_temple  # noqa: E402
bad = ROOT / "scripts/15-temple/_t_bad_build.py"; tmp.append(bad)
bad.write_text((ROOT / "scripts/15-temple/build_temple.py").read_text(encoding="utf-8")
               + '\nif r["spec"].startswith("Black"):\n    pass\n', encoding="utf-8")
t08 = next(t for t in framework.REGISTRY if t["id"] == "T08")
print("  real code:", t08["fn"]() or "PASS")
test_temple.CODE["paths"] = ["scripts/15-temple/_t_bad_build.py"]
print("  code with a name rule added:", t08["fn"]() or "PASS (NOT CAUGHT)")

print("F. degenerate data (scale): the build must not crash; records must abstain with a label; generic tests pass")
test_temple.CODE["paths"] = ["scripts/15-temple/build_temple.py", "scripts/15-temple/bend_iso.py"]
iso_all = json.loads((ROOT / "results/15-temple/checks/bend_iso/bend_iso.json").read_text(encoding="utf-8"))


def degenerate(tag, iso_data, hinge_file=None):
    ip = WORK / f"t_iso_{tag}.json"; op = WORK / f"t_temple_{tag}.json"; tmp.extend([ip, op])
    ip.write_text(json.dumps(iso_data), encoding="utf-8")
    cmd = [PY, BUILD, "--iso", str(ip), "--out", str(op)] + (["--hinge", str(hinge_file)] if hinge_file else [])
    run = subprocess.run(cmd, capture_output=True, text=True)
    if run.returncode != 0:
        print(f"  {tag}: BUILD CRASHED:", run.stderr.strip().splitlines()[-1]); return
    d = json.loads(op.read_text(encoding="utf-8"))
    st = {k: sum(x["checks"]["status"] == k for x in d["records"]) for k in ("measured", "guess", "abstain")}
    test_temple.TEMPLE["path"] = str(op); test_temple.ISO["path"] = str(ip)
    fl = [t["id"] for t in framework.REGISTRY if t["part"] == "temple" and t["fn"]()]
    test_temple.TEMPLE["path"] = "results/15-temple/temple-29.json"; test_temple.ISO["path"] = "results/15-temple/checks/bend_iso/bend_iso.json"
    print(f"  {tag}: build ok, status {st}, temple tests failing: {fl or 'none'}")


f1 = copy.deepcopy(iso_all)
for r in f1:
    r["view"] = "angled"
degenerate("F1_no_true_side_views", f1)
f2 = copy.deepcopy(iso_all); keep = 2
for r in f2:
    if r["view"] == "true side":
        if keep > 0:
            keep -= 1
        else:
            r["view"] = "view ambiguous"
degenerate("F2_only_2_measured", f2)
hm = json.loads((ROOT / "results/14-hinge/hinge-29.json").read_text(encoding="utf-8"))
hm["records"] = [r for r in hm["records"] if r["spec"] != "Aura"]
hf = WORK / "t_hinge_missing.json"; tmp.append(hf); hf.write_text(json.dumps(hm), encoding="utf-8")
degenerate("F3_hinge_record_missing", iso_all, hf)

for p in tmp:
    p.unlink(missing_ok=True)
print("temporary files deleted:", len(tmp))
