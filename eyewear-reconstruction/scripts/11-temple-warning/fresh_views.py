"""Item 11: VIEWS.json for the fresh EyeBuyDirect frames, from my own look at every photo (contact sheets,
2026-12-14 00:16 to 00:23). Same order as item 6b in all 10: _0 front, _1 three-quarter, _2 side,
_3 inside (from behind, slightly above). No photo shows a person.
Usage: python fresh_views.py OUT_DIR
"""
import json
import os
import sys

NOTES = {
    "ebd-botanist-black-19655": "black acetate front, opaque, full-rim rectangle; temples multi-colour pattern (front solid, temples patterned, like item 6b's Hubris)",
    "ebd-suze-matte-black-24858": "matte black plastic, opaque, full-rim rectangle",
    "ebd-pacific-black-17061": "black acetate, opaque, full-rim rectangle; 2-dot rivets",
    "ebd-mandi-black-12743": "black acetate, opaque, full-rim rectangle; 1-dot rivets",
    "ebd-francisco-black-23466": "black acetate, opaque, full-rim rectangle",
    "ebd-emory-black-12579": "matte black / very dark wood-texture acetate front, opaque, full-rim rectangle; dark brown wood-pattern temples",
    "ebd-kenneth-black-21986": "glossy black acetate, opaque, thick full-rim square",
    "ebd-finn-black-21730": "glossy black acetate, opaque, full-rim square",
    "ebd-gaston-black-21992": "glossy black acetate, opaque, full-rim square (large)",
    "ebd-firefly-matte-navy-16015": "matte navy plastic, opaque, full-rim rectangle",
}
VIEW = {"_0": "front", "_1": "three-quarter", "_2": "side", "_3": "inside (from behind, slightly above)"}
ROOT = r"E:\hare krishna\stratup\try-ON\eyewear-reconstruction\data\shop-frames-fresh\eyebuydirect"

out = sys.argv[1]
for frame, note in NOTES.items():
    d = os.path.join(ROOT, frame)
    views = {}
    for f in sorted(os.listdir(d)):
        if f.endswith(".jpg"):
            views[f] = {"view": VIEW[os.path.splitext(f)[0][-2:]], "seen": f"SEEN 2026-12-14: frame alone, no person; {note}"}
    with open(os.path.join(out, frame + "-views.json"), "w", encoding="utf-8") as fh:
        json.dump(views, fh, indent=1)
    print(frame, len(views))
