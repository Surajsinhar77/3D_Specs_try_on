"""Part 6 correction (2026-12-17, owner's 'yes fix the issue'; results/view-label-corrections.json): the EyeBuyDirect
photo labelled 'inside (from behind, slightly above)' is a front-top view with the arms folded, so the back of the bridge
is NOT seen. Rewrites results/18-nose-pads/look-29.json views_looked_by_shop['EyeBuyDirect'] and keeps the old value in
an 'amendments' list (never deleted). Idempotent. Pad TYPE evidence for the 21: the whole-frame side photos
(results/21-small-details/evidence/side-full/front-half-<n>.png, looked at full size 2026-12-17): no metal pad arm seen
on any of the 21 EyeBuyDirect frames (pads, where visible, sit on the frame without arms)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
p = ROOT / "results/18-nose-pads/look-29.json"
d = json.loads(p.read_text(encoding="utf-8"))
new = {"views": "front view + folded-arm front-top view (the photo labelled 'inside (from behind, slightly above)' at "
                 "collection is a front-top view with the arms folded: results/view-label-corrections.json): the FRONT of "
                 "the bridge from above; the back of the bridge is NOT seen. Pad type evidence: the whole-frame side photos "
                 "(front half, full size, 2026-12-17): no metal pad arm on any of the 21",
       "rear_of_bridge_seen": False}
old = d["views_looked_by_shop"]["EyeBuyDirect"]
if old != new:
    d.setdefault("amendments", []).append({"date": "2026-12-17", "field": "views_looked_by_shop.EyeBuyDirect", "old": old,
                                           "new": new, "why": "view label corrected (results/view-label-corrections.json)",
                                           "by": "owner's 'yes fix the issue'"})
    d["views_looked_by_shop"]["EyeBuyDirect"] = new
    p.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding="utf-8")
    print("amended:", json.dumps(old)[:120], "->", json.dumps(new)[:120])
else:
    print("already amended")
