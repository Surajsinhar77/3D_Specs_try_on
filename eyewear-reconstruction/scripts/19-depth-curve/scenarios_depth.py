"""Depth scenario check (2026-12-16): plant one error per copy of depth-29.json, confirm the named test catches it.
Copies go to work/scen-depth-*.json and are deleted; the real depth-29.json is only read."""
import copy, json, pathlib, subprocess

ROOT = pathlib.Path(__file__).resolve().parents[2]
base = json.loads((ROOT / "results/19-depth-curve/depth-29.json").read_text(encoding="utf-8"))
zen = next(i for i, x in enumerate(base["records"]) if x["side_view"] == "true side")


def angle_number(d):
    d["records"][zen]["projected_front_to_temple_angle"]["value"] = 86.0


def wrong_unit(d):
    d["records"][0]["overall_front_depth"]["unit"] = "px"


def reference_changed(d):
    d["records"][0]["model_uses"]["front_depth"]["value"] = 6.0


def hinge_derived(d):
    d["records"][0]["hinge_z"] = {"value": 5.0, "unit": "mm", "source": "from front depth"}


def view_changed(d):
    d["records"][zen]["side_view"] = "angled"


cases = [("angle given a number", angle_number, "D02"), ("depth unit px", wrong_unit, "D01"),
         ("model reference changed", reference_changed, "D03"), ("hinge z derived", hinge_derived, "D04"),
         ("side view class changed", view_changed, "D05")]
for name, plant, want in cases:
    d = copy.deepcopy(base); plant(d)
    p = ROOT / f"work/scen-depth-{want}.json"; p.write_text(json.dumps(d), encoding="utf-8")
    r = subprocess.run([r"C:\Python313\python.exe", str(ROOT / "tests/run_all.py"), "--depth", str(p)], capture_output=True,
                       text=True, encoding="utf-8", errors="replace", cwd=str(ROOT))
    failed = [ln.split()[1] for ln in r.stdout.splitlines() if ln.startswith("FAIL")]
    print(f"{name:28s} -> failed {failed} | expected {want}: {'CAUGHT' if want in failed else 'NOT CAUGHT'}")
    p.unlink()
