"""Part 9 correction (2026-12-17, owner's 'yes fix the issue'; results/view-label-corrections.json). The EyeBuyDirect
'inside (from behind)' photo is a front-top view with the arms folded (camera in front). In
results/21-small-details/details-observed.json this script:
- renames the per-frame key inside_view -> folded_top_view (the exact name of the view);
- swaps the side words: 'right inner temple' (image right) -> "wearer's left inner temple", 'left inner temple' -> "wearer's
  right inner temple";
- 'inside view' -> 'folded-arm front-top view'; 'also seen from behind' -> 'also seen in the folded-arm front-top view';
- front_face_marks.seen_from_behind 'yes' -> 'no such view' (that view shows the FRONT face again, not the back).
Every changed value is kept in an 'amendments' list (old -> new). Idempotent (a second run changes nothing)."""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
p = ROOT / "results/21-small-details/details-observed.json"
d = json.loads(p.read_text(encoding="utf-8"))
log = []
# FIX 2026-12-17: the first version was NOT idempotent (a second run swapped the sides back, because "wearer's left inner
# temple" contains "left inner temple"); found by running it twice on a backup; the file was restored from the backup.
if any(a.get("by") == "owner's 'yes fix the issue'" for a in d.get("amendments", [])):
    print("already amended: nothing changed"); sys.exit(0)


def fix_text(s):
    if not isinstance(s, str):
        return s
    t = re.sub(r"(?<!wearer's )right inner temple", "\0L", s)
    t = re.sub(r"(?<!wearer's )left inner temple", "\0R", t)
    t = t.replace("\0L", "wearer's left inner temple").replace("\0R", "wearer's right inner temple")
    t = t.replace("inside view", "folded-arm front-top view").replace("also seen from behind", "also seen in the folded-arm front-top view")
    return t


for pid, o in d["by_product_id"].items():
    if "inside_view" in o:
        o["folded_top_view"] = o.pop("inside_view"); log.append({"product_id": pid, "field": "inside_view", "change": "key renamed folded_top_view"})
    for k in ("brand_logo", "origin_marking", "note", "edge_pieces"):
        if k in o and fix_text(o[k]) != o[k]:
            log.append({"product_id": pid, "field": k, "old": o[k], "new": fix_text(o[k])}); o[k] = fix_text(o[k])
    if isinstance(o.get("compliance_marking"), list):
        new = [fix_text(x) for x in o["compliance_marking"]]
        if new != o["compliance_marking"]:
            log.append({"product_id": pid, "field": "compliance_marking", "old": o["compliance_marking"], "new": new}); o["compliance_marking"] = new
    fm = o.get("front_face_marks")
    if isinstance(fm, dict) and fm.get("seen_from_behind") == "yes":
        log.append({"product_id": pid, "field": "front_face_marks.seen_from_behind", "old": "yes", "new": "no such view"})
        fm["seen_from_behind"] = "no such view"
if log:
    d["what"] += (" AMENDED 2026-12-17 (owner's 'yes fix the issue'; results/view-label-corrections.json): the 'inside' "
                  "photo is a front-top view with the arms folded: key folded_top_view, wearer's sides, no view from behind.")
    d["fields"] = d["fields"].replace("inside_view", "folded_top_view")
    d.setdefault("amendments", []).append({"date": "2026-12-17", "by": "owner's 'yes fix the issue'", "changes": log})
    p.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding="utf-8")
print(len(log), "changes")
for c in log[:12]:
    print(" ", json.dumps(c, ensure_ascii=True)[:170])
