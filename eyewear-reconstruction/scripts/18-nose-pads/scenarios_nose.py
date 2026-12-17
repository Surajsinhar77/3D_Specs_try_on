"""Nose-pad scenario check (2026-12-16): plant one error per copy of nose-29.json, confirm the named test catches it.
Copies go to work/17-study/scen-nose-*.json and are deleted; the real nose-29.json is only read."""
import copy
import json
import pathlib
import subprocess

ROOT = pathlib.Path(__file__).resolve().parents[2]
base = json.loads((ROOT / "results/18-nose-pads/nose-29.json").read_text(encoding="utf-8"))
adj = next(i for i, x in enumerate(base["records"]) if x["pad_type"]["value"].startswith("adjustable"))
mould = next(i for i, x in enumerate(base["records"]) if x["pad_type"]["value"].startswith("integrated"))


def conflict_hidden(d):        # seller says pads, look says none -> must be 'conflict', planted as 'integrated'
    x = d["records"][adj]; x["photo_look"]["value"] = "moulded nose rest, no pad arms"


def ref_changed(d):
    d["records"][0]["references_from_front"]["bridge_height_above_lens_bottom"]["value"] = 99.0


def fit_as_type(d):
    d["records"][mould]["pad_type"]["source"] = "SELLER fit label Universal Bridge Fit says moulded"


def position_on_moulded(d):
    d["records"][mould]["pad_position_right"] = {"value": [-5, -10], "unit": "mm", "source": "FRONT-VIEW PROJECTED ESTIMATE"}


def size_given(d):
    d["records"][adj]["pad_size"] = {"value": 12.0, "unit": "mm", "source": "planted"}


def detector_decides(d):
    d["records"][mould]["pad_type"]["source"] = "AUTOMATIC v2 detection"


def look_marked_automatic(d):   # added 2026-12-16 (amendment 2)
    d["records"][mould]["photo_look"]["automated"] = True


zen = next(i for i, x in enumerate(base["records"]) if x["shop"].startswith("Zenni") and x["pad_type"]["value"].startswith("integrated"))


def zenni_rear_claimed(d):
    d["records"][zen]["photo_look"]["rear_of_bridge_seen"] = True


def setback_given(d):
    d["records"][adj]["pad_setback_z"]["value"] = 4.0


def wrong_contact_reason(d):
    d["records"][adj]["contact_surface"]["source"] = "NOT MEASURABLE (moulded pad flares sit behind the rim; no calibrated or top view)"


cases = [("conflict hidden", conflict_hidden, "N03"), ("front reference changed", ref_changed, "N02"),
         ("fit label used as pad type", fit_as_type, "N04"), ("position on a moulded frame", position_on_moulded, "N05"),
         ("pad size given", size_given, "N05"), ("failed detector decides", detector_decides, "N07"),
         ("by-eye look marked automatic", look_marked_automatic, "N08"), ("Zenni rear view claimed", zenni_rear_claimed, "N08"),
         ("setback z given a number", setback_given, "N07"), ("moulded reason on adjustable", wrong_contact_reason, "N07")]
for name, plant, want in cases:
    d = copy.deepcopy(base); plant(d)
    p = ROOT / f"work/17-study/scen-nose-{want}.json"; p.write_text(json.dumps(d), encoding="utf-8")
    r = subprocess.run([r"C:\Python313\python.exe", str(ROOT / "tests/run_all.py"), "--nose", str(p)], capture_output=True,
                       text=True, encoding="utf-8", errors="replace", cwd=str(ROOT))
    failed = [ln.split()[1] for ln in r.stdout.splitlines() if ln.startswith("FAIL")]
    print(f"{name:30s} -> failed {failed} | expected {want}: {'CAUGHT' if want in failed else 'NOT CAUGHT'}")
    p.unlink()
