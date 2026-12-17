"""Run every test of every part. A change is ACCEPTED only if every test passes (exit code 0).

Usage (from any folder):
  python tests/run_all.py                     run all tests, write a report
  python tests/run_all.py --front FILE        run with another front result (e.g. a candidate)
  python tests/run_all.py --accept            ONLY after the owner accepts: save the current results as the snapshot
  python tests/run_all.py --list              list every test with why it exists
Reports: results/tests/report-<date>-<time>.json
"""
import sys, json, datetime
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import framework
import test_lens, test_front, test_hinge, test_temple, test_tip, test_nose, test_depth, test_look, test_details, test_final, test_glb, test_cross, test_meta   # add new parts here

args = sys.argv[1:]
if "--front" in args:
    test_front.FRONT["path"] = args[args.index("--front") + 1]
if "--nose" in args:
    test_nose.NOSE["path"] = args[args.index("--nose") + 1]
if "--depth" in args:
    test_depth.DEPTH["path"] = args[args.index("--depth") + 1]
if "--look" in args:
    test_look.LOOK["path"] = args[args.index("--look") + 1]
if "--details" in args:
    test_details.DETAILS["path"] = args[args.index("--details") + 1]
if "--final" in args:
    test_final.FINAL["path"] = args[args.index("--final") + 1]
if "--glb" in args:
    test_glb.GLB["dir"] = args[args.index("--glb") + 1]
if "--tip" in args:
    test_tip.TIP["path"] = args[args.index("--tip") + 1]
if "--temple" in args:
    test_temple.TEMPLE["path"] = args[args.index("--temple") + 1]
if "--hinge" in args:
    test_hinge.HINGE["path"] = args[args.index("--hinge") + 1]
if "--list" in args:
    for t in framework.REGISTRY:
        print(f'{t["id"]} [{t["part"]}/{t["kind"]}] {t["why"]}  (added {t["added"]}; evidence: {t["evidence"]})')
    sys.exit(0)
if "--accept" in args:
    snap = test_cross.snapshot_values()
    snap["accepted"] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    (HERE / "snapshots").mkdir(exist_ok=True)
    (HERE / "snapshots" / "accepted.json").write_text(json.dumps(snap, indent=1), encoding="utf-8")
    print("snapshot saved", snap["accepted"])

results, failed = [], 0
for t in framework.REGISTRY:
    try:
        f = t["fn"]()
    except Exception as e:                       # a crash is a failure, never a pass
        f = [f"CRASH: {type(e).__name__}: {e}"]
    ok = not f
    failed += 0 if ok else 1
    results.append({k: t[k] for k in ("id", "part", "kind", "why")} | {"pass": ok, "failures": f[:20], "n_failures": len(f)})
    print(f'{"PASS" if ok else "FAIL"} {t["id"]} [{t["part"]}/{t["kind"]}] {t["why"]}')
    for line in f[:8]:
        print("     -", line)
now = datetime.datetime.now()
out = framework.ROOT / "results" / "tests"; out.mkdir(parents=True, exist_ok=True)
rep = {"time": now.strftime("%Y-%m-%d %H:%M:%S"), "front_file": test_front.FRONT["path"],
       "total": len(results), "failed": failed, "verdict": "ACCEPTED" if failed == 0 else "REJECTED", "tests": results}
(out / f"report-{now:%Y%m%d-%H%M%S}.json").write_text(json.dumps(rep, indent=1), encoding="utf-8")
print(f'\n{len(results) - failed} of {len(results)} passed -> {rep["verdict"]}')
sys.exit(0 if failed == 0 else 1)
