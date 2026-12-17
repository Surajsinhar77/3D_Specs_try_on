"""Final-check scenario check (2026-12-17): plant one error per copy of final-29.json, confirm the named test catches it.
Copies go to work/scen-final-*.json and are deleted; the real final-29.json is only read. Q09 scans the code files
themselves, so it cannot be planted through a data copy (not tested here)."""
import copy, json, pathlib, subprocess

ROOT = pathlib.Path(__file__).resolve().parents[2]
base = json.loads((ROOT / "results/22-final-check/final-29.json").read_text(encoding="utf-8"))
R = base["records"]
flagged = next(i for i, x in enumerate(R) if x["weight_diagnostic"].get("flag") == "review")


def extra_field(d):
    d["records"][0]["verdict"] = "validated"


def part_changed(d):
    d["records"][0]["parts"]["front"]["depth"]["value"] = 6.0


def identity_count(d):
    d["records"][0]["consistency"]["identity_one_to_one"]["records_per_file"]["hinge"] = 2


def status_upgraded(d):
    for x in d["records"]:
        x["part_status"]["hinge"]["status"] = "COMPLETE"


def labels_changed(d):
    c = d["records"][0]["label_summary"]["counts"]; c["SELLER"] = c.get("SELLER", 0) + 5


def flag_removed(d):
    w = d["records"][flagged]["weight_diagnostic"]; w["flag"] = "none"; w["cause"] = "thicker front"


def report_missing(d):   # amended 2026-12-17: the build calls the test functions; plant a false stored result
    d["records"][0]["consistency"]["cross_part_tests"]["tests"]["T02"] = False


def pointer_removed(d):
    d["records"][0]["pending"]["hinge"] = "none recorded"


def lens_pending_changed(d):   # added 2026-12-17 (part 10 save): no Q test compares this text; only the snapshot S10 can
    d["records"][0]["pending"]["lens"] = "none"


cases = [("extra verdict field", extra_field, "Q01"), ("copied part value changed", part_changed, "Q02"),
         ("identity count edited", identity_count, "Q03"), ("hinge status upgraded", status_upgraded, "Q04"),
         ("label count edited", labels_changed, "Q05"), ("review flag removed, cause written", flag_removed, "Q06"),
         ("stored cross result falsified", report_missing, "Q07"), ("hinge pending pointer removed", pointer_removed, "Q08"),
         ("lens pending text changed", lens_pending_changed, "S10")]
for name, plant, want in cases:
    d = copy.deepcopy(base); plant(d)
    p = ROOT / f"work/scen-final-{want}.json"; p.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
    r = subprocess.run([r"C:\Python313\python.exe", str(ROOT / "tests/run_all.py"), "--final", str(p)], capture_output=True,
                       text=True, encoding="utf-8", errors="replace", cwd=str(ROOT))
    failed = [ln.split()[1] for ln in r.stdout.splitlines() if ln.startswith("FAIL")]
    print(f"{name:36s} -> failed {failed} | expected {want}: {'CAUGHT' if want in failed else 'NOT CAUGHT'}")
    p.unlink()
