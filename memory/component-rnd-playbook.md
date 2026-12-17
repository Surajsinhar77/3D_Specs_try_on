---
name: component-rnd-playbook
description: Before R&D on any new spec component or new data set, read the lens formulas and learnings (12-lens.md sections 8 and 9) and follow the same order.
metadata:
  type: project
---

Component order (restored 2026-12-15, owner's yes; the old order, exact names): 1 Lens (done), 2 Front (done;
rims, bridge shape, outer outline), 3 Hinge (incl. hinge type plain or spring, and mounting style), 4 Temple (arm), 5 Temple tip, 6 Nose pads,
7 Depth and curve, 8 Look, 9 Small details (logos, screws), 10 Final check. Hinge is a separate part,
before the temple (the temple turns around the hinge pin); the front's "front_outer_edge_point_mm" is only an
input to it. Order = physical dependency, never data availability (mistake 39). Use the part names exactly as written there.
Why and evidence: `eyewear-reconstruction/docs/06-SCALE-LESSONS.md` section E.

The lens R&D (2026-12-14) is the model for every next component (front, temple, nose pads, look, ...)
and every new data set. Its formulas and learnings are in
`eyewear-reconstruction/research/12-lens.md`, section 9 (section 8 = complete output, schema lens-v1).
Root cause of earlier failures: `eyewear-reconstruction/docs/05-ROOT-CAUSE-OF-FAILURE.md`.

**Why:** owner, 2026-12-14: "this thing will going to work as a gold" for future components and data sets.

**How to apply:** for a new component or data set, first read section 9 and check each learning against
the new data (background, frame colour, arm crossing, tint, seller conflicts, photo angle) BEFORE any
run. Same order: output list -> minimum input -> data check shown to the owner -> fixed rules -> run ->
look at every result -> record formulas and learnings. Sizes from data, photos for shape only
([[mistakes-made-in-the-first-discussion]] 36, 37).

Test suite (2026-12-15): run `eyewear-reconstruction/tests/run_all.py` before accepting any change; add the new part's test file (test_<part>.py) when the part starts; every new failure becomes a test; `--accept` only after the owner accepts.
