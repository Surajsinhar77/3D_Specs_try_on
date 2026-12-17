---
name: build-only-through-pipeline
description: 3D frame models are built only with build_frames.py; every test incl. the automatic look check (colour AND shape) must pass before a model is shown
metadata:
  type: feedback
---

Owner, 2026-12-17 (after his second Bristol review): "we had automation script add this all test case should be pass
next time before building any frame". Again 22:08 after the closed-arm fix: "add the automation test script so that
whenever new spec build this test case should pass". Build every 3D model with
`eyewear-reconstruction/scripts/23-glb/build_frames.py <names>` (print images -> arm profile -> build -> embed -> look
check -> all tests); show a model only after it ends ACCEPTED.

**Why:** the first models were shown with dark metal, see-through pads that are really black moulded plastic, a
straight arm, and later a closed-arm text cut 5 mm off while every COLOUR check passed. Geometry and colour checks alone
miss shape errors; only the owner's eye found them, one view at a time.

**How to apply:**
- A new frame needs: look-check photo boxes (placed by eye on zoomed crops), an eye check of its arm-profile overlay,
  and, when it has a folded-arm photo and a drawn print / brand word, a closed-arm SHAPE check per panel or a written
  reason (test B12).
- Compare render and photo only with a matched camera (near-flat lens, elevation measured independently) and the same
  measurement definition (visible pixels); vary one factor at a time.
- Values fitted on a photo go in data files (fold-photo-fit.json), never in code, and are labelled FITTED: that photo
  then guards them, it does not validate them.
- Say every known difference from the photos in the message that shows the model.
Before changing any GLB rule or test, read its block in eyewear-reconstruction/research/23-glb.md section 19 (evidence register
GLB-F1..F14: why, evidence, guarding test, when it may change; picture evidence in results/23-glb/evidence/register/).
See [[mistakes-made-in-the-first-discussion]] (af)-(an), [[code-design-patterns]].
