"""3D model (GLB) tests (step after part 10). Input: results/23-glb/models/ (folder changeable with run_all.py --glb DIR).
The GLB is read here in Python, independently of the JavaScript that wrote it: header + glTF JSON chunk; sizes from the
POSITION accessors' min / max (metres). Rules: research/23-glb.md 6-9; scripts/23-glb/*.mjs."""
import json, re, struct
from framework import test, load, ROOT

GLB = {"dir": "results/23-glb/models"}
PARTS = {"front", "lens_right", "lens_left", "hinge_right", "hinge_left", "temple_right", "temple_left"}
# extra parts added 2026-12-17 after the owner's Bristol comparison (allowed only when the data says so: B07)
EXTRA = r"hinge_housing_(right|left)|arm_mark_(right|left)_\d+|nose_pad_(right|left)|print_(right|left)|logo_(right|left)"
CODE = ["scripts/23-glb/ledger_adapter.mjs", "scripts/23-glb/part_strategies.mjs", "scripts/23-glb/frame_builder.mjs",
        "scripts/23-glb/validator.mjs", "scripts/23-glb/glb_writer.mjs", "scripts/23-glb/worker.mjs", "scripts/23-glb/run_build.mjs",
        "scripts/23-glb/viewer/index.html", "scripts/23-glb/viewer/start-viewer.ps1", "scripts/23-glb/make_prints.py",
        "scripts/23-glb/embed_prints.py", "scripts/23-glb/arm_profile.py", "scripts/23-glb/look_check.py",
        "scripts/23-glb/build_frames.py", "scripts/23-glb/fold_planner.mjs", "scripts/23-glb/text_measure.py"]


def folder():
    return ROOT / GLB["dir"]


def models():
    return sorted(folder().glob("*.glb"))


def read_glb(p):
    b = p.read_bytes()
    magic, version, length = struct.unpack_from("<4sII", b, 0)
    clen, ctype = struct.unpack_from("<I4s", b, 12)
    return {"magic": magic, "version": version, "length": length, "bytes": len(b), "json": json.loads(b[20:20 + clen]) if ctype == b"JSON" else None}


def mesh_boxes(g):
    """name -> (min[3], max[3]) in mm from the POSITION accessors; also returns node transforms found."""
    out, transforms = {}, []
    for n in g["nodes"]:
        if any(k in n for k in ("matrix", "translation", "rotation", "scale")):
            transforms.append(n.get("name"))
        if "mesh" not in n:
            continue
        lo, hi = [1e9] * 3, [-1e9] * 3
        for prim in g["meshes"][n["mesh"]]["primitives"]:
            a = g["accessors"][prim["attributes"]["POSITION"]]
            lo = [min(x, y * 1000) for x, y in zip(lo, a["min"])]; hi = [max(x, y * 1000) for x, y in zip(hi, a["max"])]
        out[n.get("name")] = (lo, hi, n.get("extras", {}))
    return out, transforms


def ledger():
    import test_final
    return {r["identity"]["product_id"]: r for r in load(test_final.FINAL["path"])["records"]}


@test("B01", "glb", "FORMAT", "2026-12-17", "every .glb is a glTF 2.0 binary under 3 MB with its build report, whose validation passed; index.json lists exactly these models",
      "23-glb.md 6 rule 5; docs/11 D10 (files under 3 MB)")
def _():
    f = []
    ms = models()
    if not ms:
        return ["no model in the folder"]
    for p in ms:
        h = read_glb(p); rep = folder() / f"{p.stem}-build.json"
        if h["magic"] != b"glTF" or h["version"] != 2 or h["length"] != h["bytes"] or h["json"] is None:
            f.append(f"{p.name}: not a valid glTF 2.0 binary")
        if h["bytes"] >= 3 * 1024 * 1024:
            f.append(f"{p.name}: {h['bytes']} bytes (budget 3 MB)")
        if not rep.exists() or not json.loads(rep.read_text(encoding="utf-8"))["validation"]["pass"]:
            f.append(f"{p.name}: build report missing or validation failed")
    idx = json.loads((folder() / "index.json").read_text(encoding="utf-8"))
    if sorted(m["product_id"] for m in idx) != [p.stem for p in ms]:
        f.append("index.json does not list exactly the models in the folder")
    return f


@test("B02", "glb", "CROSS", "2026-12-17", "each GLB holds exactly the 7 named parts, each with its labels (extras), no node transform; its overall size equals the build report's read-back",
      "23-glb.md 1 (labels inside the file) and 9 (read-back)")
def _():
    f = []
    for p in models():
        g = read_glb(p)["json"]; boxes, tr = mesh_boxes(g)
        extra = [n for n in set(boxes) - PARTS if not re.fullmatch(EXTRA, n)]
        if not PARTS <= set(boxes) or extra:
            f.append(f"{p.name}: missing {sorted(PARTS - set(boxes))} unknown {sorted(extra)}")
        if tr:
            f.append(f"{p.name}: node transforms on {tr}")
        if any(not (b[2] or {}).get("labels") for b in boxes.values()):
            f.append(f"{p.name}: a part without labels")
        lo = [min(b[0][i] for b in boxes.values()) for i in range(3)]; hi = [max(b[1][i] for b in boxes.values()) for i in range(3)]
        size = [h - l for l, h in zip(lo, hi)]
        rb = json.loads((folder() / f"{p.stem}-build.json").read_text(encoding="utf-8"))["readback"]["size_mm"]
        if any(abs(a - b) > 0.01 for a, b in zip(size, rb)):
            f.append(f"{p.name}: size {size} vs read-back {rb}")
    return f


@test("B03", "glb", "CROSS", "2026-12-17", "sizes read from the GLB equal the ledger: front = outline spans and depth, lenses = seller A x B, front face at z 0 and arms behind it (-z)",
      "23-glb.md 6 rule 5; the adapter (z toward the camera)")
def _():
    L = ledger(); f = []
    for p in models():
        boxes, _ = mesh_boxes(read_glb(p)["json"]); r = L[p.stem]["parts"]
        o = r["front"]["outer_outline_mm"]["value"]
        span = lambda k: max(q[k] for q in o) - min(q[k] for q in o)
        fr = boxes["front"]
        if abs((fr[1][0] - fr[0][0]) - span(0)) > 0.1 or abs((fr[1][1] - fr[0][1]) - span(1)) > 0.1:
            f.append(f"{p.name}: front size differs from the outline")
        if abs(fr[1][2]) > 0.001 or abs(-fr[0][2] - r["front"]["depth"]["value"]) > 0.1:
            f.append(f"{p.name}: front face not at z 0 or depth wrong")
        A, B = r["lens"]["lens_width"]["value"], r["lens"]["lens_height"]["value"]
        for s in ("right", "left"):
            b = boxes[f"lens_{s}"]
            if abs((b[1][0] - b[0][0]) - A) > 0.1 or abs((b[1][1] - b[0][1]) - B) > 0.1:
                f.append(f"{p.name}: lens_{s} is not A x B")
            t = boxes[f"temple_{s}"]                       # model z = -ledger z: the arm's front-most point is the pivot
            if t[1][2] > -r["hinge"][s]["pivot_z"]["value"] + 0.001:
                f.append(f"{p.name}: temple_{s} starts in front of the hinge pivot")
        if not (boxes["lens_right"][1][0] < 0 < boxes["lens_left"][0][0]):
            f.append(f"{p.name}: right lens not on -x (wearer's right) or left lens not on +x")
    return f


@test("B04", "glb", "KNOWN", "2026-12-17", "each build report holds every required validation check, all passed (sizes, pivots, openings, lens inside the outline, outward faces of all 7 parts)",
      "23-glb.md 9 (the inward temples were caught by the outward-face check)")
def _():
    need = ["front width = outline x span", "front height = outline y span", "front depth", "openings do not overlap",
            "lens_right width = A", "lens_left height = B", "temple_right centre line length = seller L",
            "temple_left starts at the hinge pivot", "lens_right edge inside the front outer outline",
            "lens_left edge inside the front outer outline"] + [f"{n} faces point outward (signed volume > 0)" for n in sorted(PARTS)]
    f = []
    for p in models():
        rep = json.loads((folder() / f"{p.stem}-build.json").read_text(encoding="utf-8"))
        names = {c["name"]: c["pass"] for c in rep["validation"]["checks"]}
        miss = [n for n in need if n not in names]
        bad = [n for n, ok in names.items() if not ok]
        if miss or bad:
            f.append(f"{p.name}: missing {miss[:3]} failed {bad[:3]}")
    return f


@test("B05", "glb", "FORMAT", "2026-12-17", "render choices used exist in render-choices.json with a note; every RENDER CHOICE label in a GLB is on a part whose report lists it",
      "23-glb.md 6 rule 2 (anything the ledger lacks = a labelled RENDER CHOICE, never a frame size)")
def _():
    C = json.loads((ROOT / "results/23-glb/render-choices.json").read_text(encoding="utf-8")); f = []
    for k in ("hinge_block_mm", "temple_thickness_when_not_measurable_mm", "lens_position", "temple_end_cap"):
        if k not in C or not C[k].get("note"):
            f.append(f"render-choices.json: {k} missing or without a note")
    for p in models():
        rep = json.loads((folder() / f"{p.stem}-build.json").read_text(encoding="utf-8"))
        if any(u not in C for u in rep["render_choices_used"]):
            f.append(f"{p.name}: a render choice used that is not in the file")
        boxes, _ = mesh_boxes(read_glb(p)["json"])
        if not any("RENDER CHOICE" in l["label"] for b in boxes.values() for l in b[2].get("labels", [])):
            f.append(f"{p.name}: no RENDER CHOICE label although render choices were used")
    return f


@test("B07", "glb", "CROSS", "2026-12-17", "each extra part exists only when the ledger says so: hinge housing by part 9's hinge words, arm marks = part 9 count x 2, nose pads only for moulded pads, a print panel only for a readable print and then with its image embedded and equal to the PNG",
      "owner's Bristol comparison 2026-12-17 (nose pads, arm dots, hinge, print were missing); render-choices.json")
def _():
    L = ledger(); f = []
    for p in models():
        g = read_glb(p)["json"]; names = {n.get("name") for n in g["nodes"]}; r = L[p.stem]["parts"]
        hw = r["details"]["hinge_hardware_seen"]["value"]
        want_h = bool(re.search(r"long metal (hinge )?housing|hinge barrel|hinge plate|hinge piece|^(gold|silver) hinge", hw, re.I))
        if want_h != ({"hinge_housing_right", "hinge_housing_left"} <= names) or (not want_h and any(n.startswith("hinge_housing") for n in names)):
            f.append(f"{p.name}: hinge housing vs words '{hw}'")
        m = re.match(r"^(\d+)\s+.*?\b(dot|star)s?\b", r["details"]["arm_outer_decoration"]["value"], re.I)
        n_marks = sum(1 for n in names if n and n.startswith("arm_mark_"))
        if n_marks != (2 * int(m.group(1)) if m else 0):
            f.append(f"{p.name}: {n_marks} arm marks vs data '{r['details']['arm_outer_decoration']['value']}'")
        moulded = "moulded" in r["nose"]["pad_type"]["value"]
        if moulded != ({"nose_pad_right", "nose_pad_left"} <= names):
            f.append(f"{p.name}: nose pads vs pad type")
        readable = r["details"]["temple_print"].get("readability") == "readable"
        if readable != any(n and n.startswith("print_") for n in names):
            f.append(f"{p.name}: print panel vs readability")
        if readable:
            rep = json.loads((folder() / f"{p.stem}-build.json").read_text(encoding="utf-8")).get("print_embedded") or {}
            png = ROOT / "results/23-glb/prints" / f"{p.stem}.png"; b = p.read_bytes(); jl = struct.unpack_from("<I", b, 12)[0]
            # image found by NAME (amended 2026-12-17: the last image was used, which became the logo image once a
            # second panel existed)
            img = next((i for i in g.get("images", []) if i.get("name") == f"print_{p.stem}"), None)
            if not img or not rep.get("read_back_equal"):
                f.append(f"{p.name}: print image not embedded")
            else:
                v = g["bufferViews"][img["bufferView"]]; start = 20 + jl + 8 + v.get("byteOffset", 0)
                if b[start:start + v["byteLength"]] != png.read_bytes():
                    f.append(f"{p.name}: embedded image differs from the PNG")
        # brand word panel (added 2026-12-17): only for part 9 plain words, on the side named there, image embedded
        lm = re.match(r"^(\S+) \(word only\), wearer's (left|right) inner temple$", str(r["details"]["brand_logo"]["value"]))
        have = sorted(n for n in names if n and n.startswith("logo_"))
        if have != ([f"logo_{lm.group(2)}"] if lm else []):
            f.append(f"{p.name}: logo panels {have} vs part 9 brand '{r['details']['brand_logo']['value']}'")
        if lm:
            rep = json.loads((folder() / f"{p.stem}-build.json").read_text(encoding="utf-8")).get("logo_embedded") or {}
            png = ROOT / "results/23-glb/prints" / f"{p.stem}-logo.png"; b = p.read_bytes(); jl = struct.unpack_from("<I", b, 12)[0]
            img = next((i for i in g.get("images", []) if i.get("name") == f"logo_{p.stem}"), None)
            if not img or not rep.get("read_back_equal"):
                f.append(f"{p.name}: logo image not embedded")
            else:
                v = g["bufferViews"][img["bufferView"]]; start = 20 + jl + 8 + v.get("byteOffset", 0)
                if b[start:start + v["byteLength"]] != png.read_bytes():
                    f.append(f"{p.name}: embedded logo image differs from its PNG")
    return f


@test("B06", "glb", "FORMAT", "2026-12-17", "no product name or product id in the 3D-model code or the viewer (the viewer reads index.json)",
      "same scan as T08/P06/N06/D06/K07/G07/Q09")
def _():
    S = {}
    for sz in (ROOT / "data").glob("shop-frames*/*/*/sizes.json"):
        j = json.loads(sz.read_text(encoding="utf-8")); S[j["product_name"]] = str(j["product_id"])
    keys = set(S) | set(S.values()); f = []
    for rel in CODE:
        body = (ROOT / rel).read_text(encoding="utf-8")
        for lit in re.findall(r"""["'`]([^"'`\n]{3,})["'`]""", body):
            if lit in keys:
                f.append(f"{rel}: literal {lit}")
        for pid in S.values():
            if re.search(rf"(?<![0-9]){pid}(?![0-9])", body):
                f.append(f"{rel}: id {pid}")
    return sorted(set(f))


# ---- added 2026-12-17 after the owner's second Bristol review (moulded pads, curved arm, colours; "we had automation
# script add this all test case should be pass next time before building any frame"). Build with
# scripts/23-glb/build_frames.py: it runs arm_profile -> build -> embed -> look_check -> these tests.

def positions(p, g, mesh_name):
    """POSITION floats (metres, model axes) of one named mesh, read from the GLB's binary chunk"""
    b = p.read_bytes(); jl = struct.unpack_from("<I", b, 12)[0]; base = 20 + jl + 8
    node = next(n for n in g["nodes"] if n.get("name") == mesh_name)
    a = g["accessors"][g["meshes"][node["mesh"]]["primitives"][0]["attributes"]["POSITION"]]
    v = g["bufferViews"][a["bufferView"]]; off = base + v.get("byteOffset", 0) + a.get("byteOffset", 0)
    return [struct.unpack_from("<3f", b, off + 12 * i) for i in range(a["count"])]


def material_of(g, mesh_name):
    node = next(n for n in g["nodes"] if n.get("name") == mesh_name)
    return g["meshes"][node["mesh"]]["primitives"][0].get("material")


@test("B08", "glb", "CROSS", "2026-12-17", "moulded nose pads are one piece with the front: same material as the front (no see-through material) and set into the front's back face (their depth range overlaps the front's)",
      "part 6 'integrated (moulded into the front)'; owner's second review 2026-12-17 (the pads were separate see-through grey blobs)")
def _():
    f = []
    for p in models():
        g = read_glb(p)["json"]; names = {n.get("name") for n in g["nodes"]}
        if not {"nose_pad_right", "nose_pad_left"} <= names:
            continue
        boxes, _ = mesh_boxes(g); fm = material_of(g, "front")
        for s in ("right", "left"):
            n = f"nose_pad_{s}"; m = material_of(g, n)
            if m != fm:
                f.append(f"{p.name}: {n} material {m} is not the front's {fm}")
            if "KHR_materials_transmission" in (g["materials"][m].get("extensions") or {}):
                f.append(f"{p.name}: {n} is see-through")
            if not boxes[n][1][2] > boxes["front"][0][2]:                 # model z: the front spans [-depth, 0]
                f.append(f"{p.name}: {n} does not reach into the front (pad z max {boxes[n][1][2]:.2f}, front back {boxes['front'][0][2]:.2f})")
    return f


@test("B09", "glb", "CROSS", "2026-12-17", "an arm follows its side-photo profile when one was traced AND its overlay was checked by eye: the GLB's own arm heights at every station equal the build report's (0.01 mm), the station count matches, and the arm is not straight where the photo arm is not; without an accepted trace the report says straight",
      "owner's second review 2026-12-17 (the real arm is curved, the model was straight); arm_profile.py; arm-profile-eye-checks.json")
def _():
    import hashlib
    P = json.loads((ROOT / "results/23-glb/arm-profiles.json").read_text(encoding="utf-8"))["frames"]
    E = json.loads((ROOT / "results/23-glb/arm-profile-eye-checks.json").read_text(encoding="utf-8"))["checks"]
    f = []
    for p in models():
        rep = json.loads((folder() / f"{p.stem}-build.json").read_text(encoding="utf-8"))   # the report is the file itself
        prof = P.get(p.stem)
        if not prof or prof["status"] != "traced":
            if not rep.get("arm_profile", "").startswith("straight"):
                f.append(f"{p.name}: no accepted trace but the report says '{rep.get('arm_profile')}'")
            continue
        eye = E.get(p.stem); ov = ROOT / prof["overlay"]
        if not eye or eye["overlay_sha256"] != hashlib.sha256(ov.read_bytes()).hexdigest():
            f.append(f"{p.name}: the current arm overlay was not checked by eye (arm-profile-eye-checks.json)")
        if not rep.get("arm_profile", "").startswith("side photo shape"):
            f.append(f"{p.name}: trace accepted but the arm was built '{rep.get('arm_profile')}'"); continue
        # arm skeleton (added 2026-12-17, 23-glb.md 17): with an accepted trace the bend / drop come from the photo, and
        # the length to bend equals the folded-photo fit when one exists (fold-photo-fit.json)
        FIT = json.loads((ROOT / "results/23-glb/fold-photo-fit.json").read_text(encoding="utf-8"))["frames"].get(p.stem, {})
        for s in ("right", "left"):
            sk = (rep.get("arm_skeleton") or {}).get(s)
            if not sk or not sk["from_photo"]:
                f.append(f"{p.name}: temple_{s} skeleton not from the photo although the trace is accepted"); continue
            want = FIT.get("arm_length_to_bend_l1_mm")
            if want is not None and abs(sk["l1_mm"] - want) > 0.01:
                f.append(f"{p.name}: temple_{s} length to bend {sk['l1_mm']} vs fitted {want}")
            if abs(sk["drop_deg"] - prof["skeleton"]["drop_deg"]) > 0.01:
                f.append(f"{p.name}: temple_{s} drop {sk['drop_deg']} vs side photo {prof['skeleton']['drop_deg']}")
        g = read_glb(p)["json"]
        for s in ("right", "left"):
            pos = positions(p, g, f"temple_{s}"); R = rep["arm_profile_mm"][s]
            if len(pos) != 4 * R["stations"]:
                f.append(f"{p.name}: temple_{s} has {len(pos)} corners for {R['stations']} stations"); continue
            hs = [1000 * sum((a - b) ** 2 for a, b in zip(pos[4 * i], pos[4 * i + 3])) ** 0.5 for i in range(R["stations"])]
            bad = [i for i, (h, w) in enumerate(zip(hs, R["heights"])) if abs(h - w) > 0.01]
            if bad:
                f.append(f"{p.name}: temple_{s} heights differ from the report at {len(bad)} stations")
            photo_wave = prof["segment0_height_ratio_min_max"][1] > 1.1
            model_wave = max(R["heights"]) / R["arm_height_H"] > 1.1
            if photo_wave != model_wave:
                f.append(f"{p.name}: temple_{s} wave {model_wave} vs photo {photo_wave}")
    return f


@test("B10", "glb", "CROSS", "2026-12-17", "the look check ran on THIS model with THIS viewer (same sha256) and passed for every part in its photo-box list; the viewer has a reflection environment; the tolerance fails the two colour errors the owner found (planted)",
      "owner 2026-12-17: colours were not checked before showing the model; look_check.py; look-check/<id>-photo-boxes.json")
def _():
    import hashlib
    f = []
    viewer = (ROOT / "scripts/23-glb/viewer/index.html").read_bytes()
    if b"scene.environment" not in viewer:
        f.append("viewer: no reflection environment (metal renders dark: hinge 58 vs photo 202)")
    vs = hashlib.sha256(viewer).hexdigest()
    for p in models():
        bx, res = ROOT / f"results/23-glb/look-check/{p.stem}-photo-boxes.json", ROOT / f"results/23-glb/look-check/{p.stem}.json"
        if not bx.exists() or not res.exists():
            f.append(f"{p.name}: look not checked (photo boxes or result missing)"); continue
        B, Rz = json.loads(bx.read_text(encoding="utf-8")), json.loads(res.read_text(encoding="utf-8"))
        if Rz["glb_sha256"] != hashlib.sha256(p.read_bytes()).hexdigest() or Rz["viewer_sha256"] != vs:
            f.append(f"{p.name}: look check is for another model or viewer version: run look_check.py again")
        if {q["part"] for q in B["parts"]} != {q["part"] for q in Rz["parts"]} or not Rz["all_pass"]:
            f.append(f"{p.name}: look check failed: {[q['part'] for q in Rz['parts'] + Rz.get('geometry', []) if not q['pass']]}")
        # shape checks (added 2026-12-17): every listed one ran and passed (colour alone missed the closed-arm text cut)
        if {g["name"] for g in B.get("geometry", [])} != {g["part"] for g in Rz.get("geometry", [])}:
            f.append(f"{p.name}: shape checks listed {[g['name'] for g in B.get('geometry', [])]} but ran {[g['part'] for g in Rz.get('geometry', [])]}")
        tol = B["tolerance_rgb"]                       # planted: the two errors found by the owner must fail
        for ph, rr in (([202, 195, 188], [58, 58, 58]), ([61, 60, 65], [226, 226, 231])):
            if max(abs(a - b) for a, b in zip(ph, rr)) <= tol:
                f.append(f"{p.name}: tolerance {tol} lets a known error pass ({rr} vs {ph})")
    return f


def _fold_clashes(arm_pts, arm_cells, front_back_z, pads, housing_names):
    """independent check of a closed state (numpy): returns a list of clashes"""
    import numpy as np
    out = []
    for s, pts in arm_pts.items():
        body = np.array([p for n, ps in pts.items() if n not in housing_names for p in ps])
        if (body[:, 2] > front_back_z + 1e-3).any():
            out.append(f"{s} arm inside the front (z up to {body[:, 2].max():.2f} vs back face {front_back_z:.2f})")
        allp = np.array([p for ps in pts.values() for p in ps])
        for c, h in pads:
            if ((((allp - c) / h) ** 2).sum(axis=1) < 0.999).any():
                out.append(f"{s} arm inside a nose pad")
    sides = list(arm_pts)
    for a, b in ((sides[0], sides[1]), (sides[1], sides[0])):
        P = np.array([p for ps in arm_pts[a].values() for p in ps])
        for faces in arm_cells[b]:
            inside = np.ones(len(P), bool)
            for o, n in faces:
                inside &= (P - o) @ n < -1e-6
            if inside.any():
                out.append(f"{a} arm inside the {b} arm"); break
    return out


@test("B11", "glb", "CROSS", "2026-12-17", "the closed-arm state stored in each GLB is clash-free when checked here independently: every arm part listed, angles 45-90 degrees, no arm inside the front, a nose pad or the other arm; the same check finds the clash when both arms are forced to 90 degrees (planted)",
      "owner 2026-12-17: 'add one more thing to close the specs' (photo pl5143_3); fold_planner.mjs; render-choices.json fold")
def _():
    import numpy as np
    f = []
    for p in models():
        g = read_glb(p)["json"]
        node = next((n for n in g["nodes"] if "fold" in (n.get("extras") or {})), None)
        if not node:
            f.append(f"{p.name}: no closed-arm plan in the file"); continue
        fold = node["extras"]["fold"]; names = [n.get("name") or "" for n in g["nodes"]]
        boxes, _ = mesh_boxes(g); front_back_z = boxes["front"][0][2]
        pads = [(np.array([(lo + hi) / 2 for lo, hi in zip(boxes[n][0], boxes[n][1])]),
                 np.array([(hi - lo) / 2 for lo, hi in zip(boxes[n][0], boxes[n][1])])) for n in ("nose_pad_right", "nose_pad_left") if n in boxes]
        housing = {"hinge_housing_right", "hinge_housing_left"}

        def state(angles):
            pts, cells = {}, {}
            for s, sp in fold["sides"].items():
                want = {n for n in names if n in (f"temple_{s}", f"hinge_housing_{s}", f"print_{s}", f"logo_{s}") or n.startswith(f"arm_mark_{s}_")}
                if set(sp["parts"]) != want:
                    f.append(f"{p.name}: {s} fold parts {sorted(sp['parts'])} vs {sorted(want)}")
                t = np.radians(angles[s]); c, si = np.cos(t), np.sin(t); ax, az = sp["axis_point_mm"][0], sp["axis_point_mm"][2]
                rot = lambda q: np.column_stack([ax + (q[:, 0] - ax) * c + (q[:, 2] - az) * si, q[:, 1], az - (q[:, 0] - ax) * si + (q[:, 2] - az) * c])
                pts[s] = {n: rot(1000 * np.array(positions(p, g, n))) for n in sp["parts"]}
                T = pts[s][f"temple_{s}"]; cl = []
                for i in range(len(T) // 4 - 1):
                    P8 = T[4 * i:4 * i + 8]; cen = P8.mean(axis=0); faces = []
                    for a, b, d in ((0, 1, 2), (4, 5, 6), (0, 1, 5), (1, 2, 6), (2, 3, 7), (3, 0, 4)):
                        n = np.cross(P8[b] - P8[a], P8[d] - P8[a])
                        if np.linalg.norm(n) < 1e-9:
                            continue
                        faces.append((P8[a], -n if (cen - P8[a]) @ n > 0 else n))
                    cl.append(faces)
                cells[s] = cl
            return pts, cells

        planned = {s: sp["signed_deg"] for s, sp in fold["sides"].items()}
        if any(not 45 <= abs(v) <= 90 for v in planned.values()):
            f.append(f"{p.name}: fold angles {planned} outside 45-90")
        pts, cells = state(planned)
        f += [f"{p.name}: {x}" for x in _fold_clashes(pts, cells, front_back_z, pads, housing)]
        forced = {s: 90.0 * (1 if v > 0 else -1) for s, v in planned.items()}       # planted: both arms flat at 90
        pts, cells = state(forced)
        if not _fold_clashes(pts, cells, front_back_z, pads, housing):
            f.append(f"{p.name}: the check found no clash with both arms at 90 degrees (it cannot see clashes)")
    return sorted(set(f))


def _shape_gaps(panels, folded, boxes):
    """which drawn text panels lack a shape check although a folded-arm photo exists (and no written reason)"""
    if not folded or not panels:
        return []
    listed = {g["solo"] for g in boxes.get("geometry", [])}
    reasons = boxes.get("geometry_not_checkable", {})
    return [pn for pn in sorted(panels) if pn not in listed and pn not in reasons]


@test("B12", "glb", "CROSS", "2026-12-17", "every NEW frame gets the shape checks: when a frame has a folded-arm photo (corrected view label) and a drawn text panel (model print or brand word), its look-check box file lists a closed-arm shape check for each panel, or a written reason why it cannot be checked; the rule finds a removed entry (planted)",
      "owner 2026-12-17: 'add the automation test script so that whenever new spec build this test case should pass' (after the closed-arm text cut was found only by his eye); results/view-label-corrections.json")
def _():
    V = json.loads((ROOT / "results/view-label-corrections.json").read_text(encoding="utf-8"))["corrections"]
    folded_labels = {(c["shop"], c["label_as_collected"]) for c in V if "FOLDED" in c["corrected_view"]}
    f = []
    for p in models():
        sz = next(iter((ROOT / "data").glob(f"shop-frames*/*/*-{p.stem}/sizes.json")), None)
        if sz is None:
            f.append(f"{p.name}: no data folder found"); continue
        d = json.loads(sz.read_text(encoding="utf-8"))
        folded = any((d.get("shop"), ph.get("view")) in folded_labels for ph in d.get("photos", []))
        names = {n.get("name") or "" for n in read_glb(p)["json"]["nodes"]}
        panels = {pre for pre in ("print_", "logo_") if any(n.startswith(pre) for n in names)}
        bx = ROOT / f"results/23-glb/look-check/{p.stem}-photo-boxes.json"
        boxes = json.loads(bx.read_text(encoding="utf-8")) if bx.exists() else {}
        gaps = _shape_gaps(panels, folded, boxes)
        if gaps:
            f.append(f"{p.name}: folded photo exists but no closed-arm shape check (or reason) for {gaps}")
        if folded and panels and not _shape_gaps(panels, folded, {"geometry": []}):     # planted: no entries at all
            f.append(f"{p.name}: the rule did not notice missing shape checks (it cannot see gaps)")
    return f
