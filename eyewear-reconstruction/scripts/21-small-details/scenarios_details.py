"""Details scenario check (2026-12-17): plant one error per copy of details-29.json, confirm the named test catches it.
Copies go to work/scen-details-*.json and are deleted; the real details-29.json is only read. G07 scans the code
files themselves, so it cannot be planted through a data copy (not tested here)."""
import copy, json, pathlib, subprocess

ROOT = pathlib.Path(__file__).resolve().parents[2]
base = json.loads((ROOT / "results/21-small-details/details-29.json").read_text(encoding="utf-8"))
R = base["records"]
ebd = next(i for i, x in enumerate(R) if x["temple_print"]["value"] not in ("not readable", "not inspected"))
noinside = next(i for i, x in enumerate(R) if x["inspection"]["folded_top_view"] == "no such view")
withlogo = next(i for i, x in enumerate(R) if isinstance(x["compliance_marking"]["value"], list))
withmarks = next(i for i, x in enumerate(R) if isinstance(x["front_face_marks"]["value"], dict))


def extra_field(d):
    d["records"][0]["logo_and_ce"] = "mixed"


def print_retyped(d):
    d["records"][ebd]["temple_print"]["value"] = d["records"][ebd]["temple_print"]["value"].replace("□", " ")
    d["records"][ebd]["temple_print_vs_seller"]["value"] = "MISMATCH"


def value_without_view(d):
    d["records"][noinside]["compliance_marking"]["value"] = ["CE"]


def ce_in_brand(d):
    d["records"][withlogo]["brand_logo"]["value"] += " CE"


def function_claimed(d):
    d["records"][withmarks]["front_face_marks"]["function"] = "holds the hinge plate"


def mm_added(d):
    d["records"][withmarks]["front_face_marks"]["unit"] = "mm"


def hardware_changed(d):   # added 2026-12-17 (part 9 save): no G test compares these words; only the snapshot S09 can
    d["records"][0]["hinge_hardware_seen"]["value"] = "spring hinge"


cases = [("extra mixed field", extra_field, "G01"), ("temple print retyped", print_retyped, "G02"),
         ("value from a missing view", value_without_view, "G03"), ("CE put in the brand field", ce_in_brand, "G04"),
         ("rivet function claimed", function_claimed, "G05"), ("mm unit added", mm_added, "G06"),
         ("hinge words changed silently", hardware_changed, "S09")]
for name, plant, want in cases:
    d = copy.deepcopy(base); plant(d)
    p = ROOT / f"work/scen-details-{want}.json"; p.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
    r = subprocess.run([r"C:\Python313\python.exe", str(ROOT / "tests/run_all.py"), "--details", str(p)], capture_output=True,
                       text=True, encoding="utf-8", errors="replace", cwd=str(ROOT))
    failed = [ln.split()[1] for ln in r.stdout.splitlines() if ln.startswith("FAIL")]
    print(f"{name:28s} -> failed {failed} | expected {want}: {'CAUGHT' if want in failed else 'NOT CAUGHT'}")
    p.unlink()
