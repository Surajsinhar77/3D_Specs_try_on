"""Write the VIEWS.json for the EyeBuyDirect frames, from the lead agent's own look at every photo.

Usage: C:\\Python313\\python.exe -I ebd_views.py OUT_DIR

EyeBuyDirect's four frame photos were LOOKED AT one by one (contact sheets and full size) at
22:15-22:19 on 2026-12-13. In all 10 kept frames the same order holds:
  _0 front (straight on, temples open going back), _1 three-quarter (from the front-left, temples
  open), _2 side (left side, nearly edge-on to the front), _3 inside (from behind and a little above,
  temples open toward the camera; inner temple prints readable).
No photo shows a person. The notes per frame are what was seen.
"""
import json
import os
import sys

NOTES = {
    "ebd-aura-jet-black-18089": "black acetate, opaque, full-rim round (P3-like); 2-dot rivets",
    "ebd-bristol-matte-black-13603": "matte black acetate, opaque, full-rim rectangle; wide rim",
    "ebd-effect-black-22005": "glossy black acetate, opaque, full-rim aviator shape with double bridge (top bar)",
    "ebd-hubris-matte-black-19037": "matte black plastic front, opaque, full-rim round; temples wood-pattern brown (temples patterned, front solid)",
    "ebd-jasmine-black-22401": "glossy black acetate front, opaque, full-rim cat-eye; gold metal temple cores/accents",
    "ebd-morla-black-21868": "glossy black acetate, opaque, thick full-rim round (keyhole-like bridge); 3-dot rivets",
    "ebd-november-matte-black-19161": "matte black plastic, opaque, full-rim rectangle",
    "ebd-romy-black-21070": "glossy black acetate, opaque, thick full-rim square",
    "ebd-spencer-black-21053": "matte charcoal/dark gray plastic (listed 'Black'), opaque, full-rim rectangle, large; temples lighter gray",
    "ebd-surrey-burgundy-23893": "glossy deep burgundy acetate, looks opaque (JUDGEMENT; hinge pin faintly visible near the hinge in _3), full-rim oval with thick flared end-pieces",
    "ebd-tower-black-20717": "glossy black acetate, opaque, full-rim square",
}
VIEW = {"_0": "front", "_1": "three-quarter", "_2": "side", "_3": "inside (from behind, slightly above)"}

out = sys.argv[1]
root = r"E:\hare krishna\stratup\try-ON\eyewear-reconstruction\data\shop-frames\eyebuydirect"
for frame, note in NOTES.items():
    d = os.path.join(root, frame)
    views = {}
    for f in sorted(os.listdir(d)):
        if not f.endswith(".jpg"):
            continue
        key = os.path.splitext(f)[0][-2:]
        views[f] = {"view": VIEW[key], "seen": f"SEEN 2026-12-13: frame alone, no person; {note}"}
    with open(os.path.join(out, frame + "-views.json"), "w", encoding="utf-8") as fh:
        json.dump(views, fh, indent=1)
    print(frame, len(views))
