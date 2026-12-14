"""Write the VIEWS.json for the Zenni frames, from the lead agent's own look at every photo.

Usage: C:\\Python313\\python.exe -I zenni_views.py OUT_DIR

Zenni's files were LOOKED AT (contact sheets) at 22:29-22:35 on 2026-12-13. Same meaning in every
frame (SEEN):
  -eyeglasses-front-view.jpg   front (straight on, temples visible behind)
  -eyeglasses-side-view.jpg    side (right side, temple toward the left of the picture)
  -eyeglasses-angle-view.jpg   three-quarter (from the front-left, temples open)
  -eyeglasses-tinted-view.jpg  other: front again, with tinted demo lenses
  _frame.png                   other: try-on cut-out of the front (transparent background and lens
                               openings; RGBA)
  _lens_arm.png                other: try-on layer: lens outlines and the far temples only
  _angle_frame.png             other: try-on cut-out of the three-quarter view (RGBA)
  _angle_lens.png              other: try-on layer: lens outlines of the three-quarter view
                               (served as .png but the bytes are JPEG)
  d.jpg (4444921 only)         other: close-up from behind and a little to the side, grey background
                               (nose pads and inner hinge visible)
No file shows a person (Zenni's *_Model_*.webp photos of people were never downloaded).
"""
import json
import os
import sys

NOTES = {
    "zenni-2018921": "glossy black plastic, opaque, full-rim rectangle",
    "zenni-220421": "glossy black plastic, opaque, full-rim rectangle (wayfarer-like), star rivets",
    "zenni-2010621": "matte black plastic, opaque, full-rim rectangle, narrow",
    "zenni-125221": "matte black plastic, opaque, thick full-rim square (wayfarer-like)",
    "zenni-2030321": "matte black plastic, opaque, full-rim square; rim thinner than most here (JUDGEMENT, about 2 mm)",
    "zenni-4417721": "glossy black acetate, opaque, full-rim square",
    "zenni-4444921": "glossy black acetate, opaque, full-rim round (panto), gold metal hinges and pad arms",
    "zenni-2025621": "glossy black plastic, opaque, full-rim cat-eye, narrow lenses",
}


def view_of(f):
    n = f.lower()
    if n.endswith("-eyeglasses-front-view.jpg"):
        return "front"
    if n.endswith("-eyeglasses-side-view.jpg"):
        return "side"
    if n.endswith("-eyeglasses-angle-view.jpg"):
        return "three-quarter"
    if n.endswith("-eyeglasses-tinted-view.jpg"):
        return "other (front, tinted demo lenses)"
    if n.endswith("_angle_frame.png"):
        return "other (try-on cut-out, three-quarter, RGBA)"
    if n.endswith("_angle_lens.png"):
        return "other (try-on lens layer, three-quarter; JPEG bytes)"
    if n.endswith("_frame.png"):
        return "other (try-on cut-out, front, RGBA)"
    if n.endswith("_lens_arm.png"):
        return "other (try-on layer: lens outlines + far temples, front)"
    if n.endswith("d.jpg"):
        return "other (close-up from behind, nose pads and hinge)"
    return "other"


out = sys.argv[1]
root = r"E:\hare krishna\stratup\try-ON\eyewear-reconstruction\data\shop-frames\zenni"
for frame, note in NOTES.items():
    d = os.path.join(root, frame)
    if not os.path.isdir(d):
        print(frame, "no folder")
        continue
    views = {f: {"view": view_of(f), "seen": f"SEEN 2026-12-13: frame alone, no person; {note}"}
             for f in sorted(os.listdir(d)) if f.lower().endswith((".jpg", ".png"))}
    with open(os.path.join(out, frame + "-views.json"), "w", encoding="utf-8") as fh:
        json.dump(views, fh, indent=1)
    print(frame, len(views))
