"""Look scenario check (2026-12-16): plant one error per copy of look-29.json, confirm the named test catches it.
Copies go to work/scen-look-*.json and are deleted; the real look-29.json is only read.
Added 2026-12-17 (part 8 save): one case that no K test checks (a patterned temple's render silently set to the front's
colour) must be caught by the snapshot test S08 alone; after the save the earlier cases also trip S08."""
import copy, json, pathlib, subprocess

ROOT = pathlib.Path(__file__).resolve().parents[2]
base = json.loads((ROOT / "results/20-look/look-29.json").read_text(encoding="utf-8"))
glossy = next(i for i, x in enumerate(base["records"]) if x["finish"]["value"] == "glossy")
nometal = next(i for i, x in enumerate(base["records"]) if not x["render"]["metal_parts"])


def mixed_field(d):
    d["records"][0]["material_class"] = "opaque plastic"


def seller_reworded(d):
    d["records"][0]["seller"]["colour_name"]["value"] = "Deep Black"


def photo_colour_given(d):
    d["records"][0]["photo_colour_estimate"]["value"] = [0.02, 0.02, 0.02]


def observed_changed(d):
    d["records"][glossy]["observed"]["finish"]["value"] = "matte"


def finish_wrong(d):
    d["records"][glossy]["finish"]["value"] = "matte"


def metal_invented(d):
    d["records"][nometal]["render"]["metal_parts"].append({"part": "hinge", "base_colour": [0.9, 0.9, 0.9], "metallic": 1, "roughness": 0.3})


def temple_render_changed(d):
    i = next(i for i, x in enumerate(d["records"]) if "placeholder" in x["render"]["temples"]["base_colour_source"])
    r = d["records"][i]["render"]
    r["temples"] = dict(r["temples"], base_colour=r["front"]["base_colour"], base_colour_source="same as the front")


cases = [("extra mixed field", mixed_field, "K01"), ("seller colour reworded", seller_reworded, "K02"),
         ("photo colour given", photo_colour_given, "K03"), ("observed finish changed", observed_changed, "K04"),
         ("finish against the rule", finish_wrong, "K05"), ("metal part without observation", metal_invented, "K06"),
         ("patterned temple render changed", temple_render_changed, "S08")]
for name, plant, want in cases:
    d = copy.deepcopy(base); plant(d)
    p = ROOT / f"work/scen-look-{want}.json"; p.write_text(json.dumps(d), encoding="utf-8")
    r = subprocess.run([r"C:\Python313\python.exe", str(ROOT / "tests/run_all.py"), "--look", str(p)], capture_output=True,
                       text=True, encoding="utf-8", errors="replace", cwd=str(ROOT))
    failed = [ln.split()[1] for ln in r.stdout.splitlines() if ln.startswith("FAIL")]
    print(f"{name:32s} -> failed {failed} | expected {want}: {'CAUGHT' if want in failed else 'NOT CAUGHT'}")
    p.unlink()
