# Item 7. The accuracy test, written before any method is chosen

Status: FINISHED 20:40:28 (written by the lead; uses items 1, 2, 3 and 6)

The owner's point 7: "Use real frames with independent reference dimensions or reference models. Keep
all photos of one physical frame in the same train, validation, or test group. Report errors by
dimension and frame type, including failed reconstructions and missing geometry ... Stop when: the
reference source, frame split, measurements, metrics, and pass thresholds are specified."

## 7.1 Already have (not redone)

- r21's measuring script (`try-ON/scripts/frame3d/measure.py`):
  - Chamfer, 95th percentile, Hausdorff and F-score at 0.5 and 1 mm after a rigid fit without
    scaling;
  - 8 dimensions and a parts checklist;
  - silhouette IoU and SSIM;
  - a floor test (the true model against itself), which found a bug in r21's own code (r21 P.6,
    P.8).
- r22's held-out rule for real photos, and its rule that a limit is judged only when the reference is
  exact enough (r22 A.5).
- The one-fifth rule (01 A8): a reference must be known to one fifth of the limit, i.e. 0.1 mm for
  ±0.5 mm. ISO 12870 itself asks for a device "accurate to at least 0,1 mm".
- Item 6: no open real data meets that. The only open real frames with a 3D reference are 5
  OmniObject3D scans (novelty and children's plastic frames, CC BY 4.0, no accuracy per scan). There
  are about 215 company-usable Objaverse eyewear models (217 under CC BY or CC BY-SA by item 6's counts; computer-made).

## 7.2 The tiers

**Tier 1: computer-made pictures with exact truth. For development and choosing; never proof.**
- Truth: the 3D model itself, measured by the same script as the output (no reference error at all).
- Frames (selection rule, fixed now, run once at the start of development, before any method is
  tried on them):
  1. List the Objaverse 1.0 "spectacles" and "sunglasses" objects under CC BY or CC BY-SA (06 D2:
     about 215).
  2. Keep those that look like first-scope frames on their thumbnails: full-rim, opaque front,
     visible temples, no brand name on the model. This is done once, by eye, on thumbnails only, and
     recorded.
  3. Draw 30 of them with a fixed random seed (seed = 20261213), plus the Khronos sunglasses and the 5
     OmniObject3D scans.
  4. Fix each file's SHA-256 in `results/07-test-set/tier1.json`.
- Split by frame (never by photo): 10 tuning frames, 26 test frames (the 20 others drawn, the Khronos
  frame, and the 5 OmniObject3D scans, which are real geometry). [CHANGED by the lead at 21:21:08: glasses_002 was run by both item-5 routes (20:46 to 21:20), so it is SEEN: it moves from the test set to the tuning set; tier-1 test = 25 frames, tuning = 11.] The test frames are not looked at
  while a method is built.
- Pictures: item 2's capture (41 views, corrected from 40 after checker 04; ChArUco board) rendered by r21's three.js renderer, with known
  cameras. Each test frame is rendered clean and degraded (noise, blur, light change, lens
  distortion), the degradations fixed now as r21's `degrade.py` levels.
- Scale is known exactly in tier 1. So the scale rule (item 3) is tested by adding the reference's own
  uncertainty, as a simulated card or screen-pitch error drawn from its tolerance.

**Tier 2: real photos of physical frames with an independent reference. The ONLY tier that judges.**
- Frames: at least 15 physical first-scope frames (item 6's smallest useful set: 5 tuning, 10 test).
  20 test frames would raise the two-sided 95% lower limit on the pass rate from 69% to 83% if all pass (one-sided: 74% and 86%; 06 S, Clopper-Pearson arithmetic). All photos of one frame stay in one group.
- Reference for the dimensions:
  - a caliper with a stated accuracy of 0.03 mm or better;
  - each of A visible, B, d, front width and temple length l (ISO rule) measured 3 times, using the
    mean;
  - the spread of the 3 readings is recorded. A dimension whose reference U95 is over one fifth of
    its limit is "cannot be judged" (r22 rule, tightened).
- The printed size is also recorded, for item 3's cross-check, never as the judging reference.
- Reference for the 3D shape: none at 0.1 mm without a metrology scanner (not free, 06 S). So in tier
  2 shape is judged only by gate 4, agreement with held-out real photos: about 1 in 5 photos of each
  frame is held out, chosen by a fixed rule (every 5th photo of the orbit).
- **THE GAP (stated plainly):** tier 2 needs physical frames and a caliper. Neither is open source and
  neither can be bought (owner's rule). Until a set exists, no result of this project can be called
  "validated against the real frame". The owner's 165 photos of one thin metal frame (out of the first
  scope, no 0.1 mm reference) can show a hard real case, but cannot judge.

## 7.3 What is reported, every run

- Per frame and per dimension: model value, reference value, error (model minus reference), the
  model's own U95, and whether the reference lies inside that U95.
- Per frame: gates 1 to 4 of item 1, each pass or fail; the parts checklist (present, distorted,
  missing); the run time; the file size and triangle count; the confidence class the system gave
  itself.
- Per frame type and per tier: how many frames passed every limit, the worst error for each
  dimension, and the number of failed or missing reconstructions. A failed frame counts as a fail; it
  is never dropped.
- Two numbers that check honesty:
  - the share of failing frames that the system itself flagged (item 1: must be 100%, zero silent
    failures);
  - the share of dimensions whose reference lies inside the model's U95 (item 1: at least 90%).
- Floor test first: every reference model measured against itself must give 0 error, as in r21.

## 7.4 Pass thresholds

Item 1's limits. A method passes a tier only if at least 90% of its test frames pass gates 1 to 4,
there are zero silent failures, and the U95 coverage is at least 90%. No limit is changed after a
result.

## 7.5 Not answered here

- Who photographs and measures the 15 physical frames: not decided. This is the owner's call, and
  outside "open source first". The research does not wait on it.
- Whether the 5 OmniObject3D scans are accurate enough to be called truth: no per-scan accuracy is
  published (06 D1). They are kept in tier 1 (development), not tier 2.
- Added by the lead at 21:35:08 after checker 04: glasses_002's metadata.json has "mesh_point_metrics" with a
  median of 0.0031 and a p95 of 0.0064 render units (about 0.54 mm and 1.1 mm at the file's scale).
  What they measure is not documented. If they describe how far the simplified mesh is from the scan,
  the scan cannot be truth for a 0.25 mm Chamfer limit. So the OmniObject3D scans stay development
  frames only, and their gate-3 numbers are read with this in mind.
