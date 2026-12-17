"""GLB scenario check (2026-12-17): copy results/23-glb/models/ to work/scen-glb-<case>/, plant one error per copy, run
run_all.py --glb <copy>, confirm the named test catches it, delete the copy. The real models are only read.
B06 scans code, not the model folder: planted by a temporary code file is not done (not plantable through a data copy)."""
import json, pathlib, shutil, struct, subprocess

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "results/23-glb/models"


def glb_json_edit(p, fn):
    b = bytearray(p.read_bytes()); clen = struct.unpack_from("<I", b, 12)[0]
    g = json.loads(b[20:20 + clen]); fn(g)
    j = json.dumps(g, separators=(",", ":")).encode(); j += b" " * ((4 - len(j) % 4) % 4)
    rest = b[20 + clen:]; out = bytearray(struct.pack("<4sII", b"glTF", 2, 12 + 8 + len(j) + len(rest)))
    out += struct.pack("<I4s", len(j), b"JSON") + j + rest
    p.write_bytes(bytes(out))


def first_glb(d):
    return sorted(d.glob("*.glb"))[0]


def drop_report(d):
    (d / f"{first_glb(d).stem}-build.json").unlink()


def remove_labels(d):
    def fn(g):
        for n in g["nodes"]:
            if n.get("name") == "front":
                n.pop("extras", None)
    glb_json_edit(first_glb(d), fn)


def scale_lens(d):
    def fn(g):
        for n in g["nodes"]:
            if n.get("name") == "lens_right":
                a = g["accessors"][g["meshes"][n["mesh"]]["primitives"][0]["attributes"]["POSITION"]]
                a["max"][0] += 0.002
    glb_json_edit(first_glb(d), fn)


def failed_check(d):
    p = d / f"{first_glb(d).stem}-build.json"; r = json.loads(p.read_text(encoding="utf-8"))
    r["validation"]["checks"] = [c for c in r["validation"]["checks"] if "faces point outward" not in c["name"] or "temple" not in c["name"]]
    p.write_text(json.dumps(r), encoding="utf-8")


def unknown_choice(d):
    p = d / f"{first_glb(d).stem}-build.json"; r = json.loads(p.read_text(encoding="utf-8"))
    r["render_choices_used"].append("lens_tint"); p.write_text(json.dumps(r), encoding="utf-8")


def print_not_embedded(d):                       # added 2026-12-17 (B07 had no planted case)
    p = d / f"{first_glb(d).stem}-build.json"; r = json.loads(p.read_text(encoding="utf-8"))
    r["print_embedded"] = {"read_back_equal": False}; p.write_text(json.dumps(r), encoding="utf-8")


def see_through_pads(d):                         # the owner's second review: pads drawn as separate see-through blobs
    def fn(g):
        g["materials"].append({"name": "pad_glass", "extensions": {"KHR_materials_transmission": {"transmissionFactor": 0.5}}})
        for n in g["nodes"]:
            if (n.get("name") or "").startswith("nose_pad_"):
                g["meshes"][n["mesh"]]["primitives"][0]["material"] = len(g["materials"]) - 1
    glb_json_edit(first_glb(d), fn)


def arm_heights_changed(d):                      # the arm no longer matches its profile
    p = d / f"{first_glb(d).stem}-build.json"; r = json.loads(p.read_text(encoding="utf-8"))
    r["arm_profile_mm"]["left"]["heights"][10] += 0.5; p.write_text(json.dumps(r), encoding="utf-8")


def model_changed_after_look(d):                 # any change to the GLB after its look check
    glb_json_edit(first_glb(d), lambda g: g["asset"].setdefault("extras", {}).update({"planted": True}))


def logo_panel_removed(d):                       # the brand words part 9 recorded are missing (owner's closed-arm review)
    glb_json_edit(first_glb(d), lambda g: [n.update({"name": "unnamed_panel"}) for n in g["nodes"] if (n.get("name") or "").startswith("logo_")])


def skeleton_back_to_guess(d):                   # the arm built from part 4's guess although the photo trace is accepted
    p = d / f"{first_glb(d).stem}-build.json"; r = json.loads(p.read_text(encoding="utf-8"))
    r["arm_skeleton"]["left"]["from_photo"] = False; p.write_text(json.dumps(r), encoding="utf-8")


def arms_closed_flat(d):                         # both arms at 90 degrees: they pass through each other
    def fn(g):
        for n in g["nodes"]:
            for sp in ((n.get("extras") or {}).get("fold") or {}).get("sides", {}).values():
                sp["signed_deg"] = 90.0 if sp["signed_deg"] > 0 else -90.0
    glb_json_edit(first_glb(d), fn)


cases = [("build report missing", drop_report, "B01"), ("labels removed from the front", remove_labels, "B02"),
         ("lens accessor widened by 2 mm", scale_lens, "B03"), ("temple outward checks dropped", failed_check, "B04"),
         ("render choice not in the file", unknown_choice, "B05"), ("print image not embedded", print_not_embedded, "B07"),
         ("see-through separate nose pads", see_through_pads, "B08"), ("arm height off its profile", arm_heights_changed, "B09"),
         ("model changed after the look check", model_changed_after_look, "B10"), ("both arms closed flat at 90 degrees", arms_closed_flat, "B11"),
         ("brand words panel missing", logo_panel_removed, "B07"), ("arm skeleton back to the guess", skeleton_back_to_guess, "B09")]
for name, plant, want in cases:
    d = ROOT / f"work/scen-glb-{want}"
    if d.exists():
        shutil.rmtree(d)
    shutil.copytree(SRC, d); plant(d)
    r = subprocess.run([r"C:\Python313\python.exe", str(ROOT / "tests/run_all.py"), "--glb", str(d)], capture_output=True,
                       text=True, encoding="utf-8", errors="replace", cwd=str(ROOT))
    failed = [ln.split()[1] for ln in r.stdout.splitlines() if ln.startswith("FAIL")]
    print(f"{name:34s} -> failed {failed} | expected {want}: {'CAUGHT' if want in failed else 'NOT CAUGHT'}")
    shutil.rmtree(d)
