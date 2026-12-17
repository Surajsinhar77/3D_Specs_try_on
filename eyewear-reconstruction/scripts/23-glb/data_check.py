"""Part 11 (GLB) data check BEFORE any plan says "can" (2026-12-17). Reads only results/22-final-check/final-29.json.
For each geometry input the 3D model needs: present on how many frames, its form (list length / keys) and its labels.
Writes results/23-glb/data_check.json."""
import collections, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
R = json.loads((ROOT / "results/22-final-check/final-29.json").read_text(encoding="utf-8"))["records"]


def get(o, path):
    for k in path:
        if not isinstance(o, dict) or k not in o:
            return None
        o = o[k]
    return o


ITEMS = {
    "front outer outline": ("front", "outer_outline_mm"),
    "front rim_all_around": ("front", "rim_all_around"),
    "front lens centres": ("front", "lens_centres_mm"),
    "front depth": ("front", "depth"),
    "front curve and tilt": ("front", "front_curve_and_tilt"),
    "lens width": ("lens", "lens_width"), "lens height": ("lens", "lens_height"),
    "lens shape": ("lens", "lens_shape"),
    "hinge right": ("hinge", "right"), "hinge left": ("hinge", "left"),
    "temple right": ("temple", "right"), "temple left": ("temple", "left"),
    "tip right": ("tip", "right"), "tip single arm height": ("tip", "single_arm_height"),
    "nose pad type": ("nose", "pad_type"), "nose pad position right": ("nose", "pad_position_right"),
    "look render": ("look", "render"),
    "details front marks": ("details", "front_face_marks"),
}
res = {"date": "2026-12-17", "items": {}}
for name, (part, key) in ITEMS.items():
    forms, labels, present = collections.Counter(), collections.Counter(), 0
    for r in R:
        v = get(r["parts"][part], [key])
        if v is None:
            continue
        present += 1
        if isinstance(v, dict) and "value" in v:
            val = v["value"]; labels[str(v.get("source", ""))[:60]] += 1
            forms[f"list[{len(val)}]" if isinstance(val, list) else type(val).__name__] += 1
        elif isinstance(v, dict):
            forms["dict keys " + ",".join(sorted(v.keys()))[:120]] += 1
        else:
            forms[type(v).__name__] += 1
    res["items"][name] = {"present": present, "forms": dict(forms), "labels": dict(labels)}
r0 = R[0]["parts"]
res["examples"] = {"rim_all_around": json.dumps(r0["front"].get("rim_all_around"))[:600],
                   "lens_centres_mm": r0["front"].get("lens_centres_mm"),
                   "lens_shape_keys": {k: (type(v).__name__ if not isinstance(v, dict) else list(v)) for k, v in r0["lens"]["lens_shape"].items()},
                   "hinge_right": json.dumps(r0["hinge"]["right"])[:500],
                   "temple_right_keys": list(r0["temple"]["right"].keys()),
                   "tip_right_keys": list(r0["tip"]["right"].keys()),
                   "look_render_keys": list(r0["look"]["render"].keys())}
out = ROOT / "results/23-glb/data_check.json"; out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(res, indent=1, ensure_ascii=False), encoding="utf-8")
for k, v in res["items"].items():
    print(f"{k:26s} present {v['present']:2d} | {list(v['forms'].items())[:2]} | {list(v['labels'].items())[:2]}".encode("ascii", "replace").decode())
for k, v in res["examples"].items():
    print(k, "->", str(v)[:400].encode("ascii", "replace").decode())
