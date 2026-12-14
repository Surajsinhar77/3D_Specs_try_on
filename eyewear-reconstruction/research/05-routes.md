Status: FINISHED 21:20:09

# Item 5. Two routes: choose them, and prove they run

Agent for item 5, started 20:39:25 (the lead's clock). Deadline 22:45, no new runs after 22:25.
Code: `scripts/05-routes/` (README there). Results: `results/05-routes/`. Logs: `logs/05-*.log`.

Labels: MEASURED (our run, file named), SEEN (I looked at the picture), SOURCE (a file or page, quoted),
JUDGEMENT (my own reading), NOT TRIED.

EVERY route result in this file is on computer-made renders of a real scan, with exact cameras; not
real photos. The frame (OmniObject3D glasses_002, a purple resin novelty frame with cat ears) is
OUTSIDE the first scope of item 1 (decorations; children's novelty frame). Nothing here is proof for
real photos or for a conventional full-rim frame.

## S. Summary

Simple English. Every route number below is on computer-made renders of a real scan, with exact
cameras; not real photos; and on a novelty frame outside the first scope. The scale was given to both
routes, not found by them.

- **Baseline chosen: the calibrated visual hull** (r21's M2 code with exact silhouettes, the same idea
  as M2b here). Because, for item 2's input (many photos with known cameras), it is the route r21 and
  r22 support best: real size from the cameras, kept thin rims when the silhouette is clean, 1 to 2
  minutes on this CPU, and it is what Fittingbox's patent describes. (SOURCE r21 R.2, R.3, W.1;
  JUDGEMENT.)
- **Alternative chosen: a small part model fitted to the outlines** (front with two lens openings and
  rim band, bridge, two temples; parameters fitted on the CPU so its projected outline matches the
  masks). Because it is r21's top judgement (never built) and the only route that gives a light,
  clean, part-named file by design. Built here for the first time (JUDGEMENT).
- **Did each run? YES, both ran on this laptop's CPU, with no install and no input set by eye.**
  - Baseline, best of 2 tries (classic hull): 4.5 s, peak commit 1.2 GB. Every part came out (rims and
    lens openings present; bridge, hinges, temples distorted, i.e. too fat). Gate 1: A -1.73, B -0.58,
    DBL +2.85, front width +1.02, temple +3.10 mm (all fail). Gate 3: Chamfer 1.40 mm, H95 3.49, F@0.5
    0.51, F@1 0.75 (all fail). Gate 4: held-out IoU 0.73 to 0.87 (limit 0.90, fail). File 11.1 MB,
    462,584 triangles, one piece with no part names (fails 3 MB / 150,000). Try 1 (r21's frozen
    settings) was far worse (IoU 0.35 to 0.60, no openings, 25.8 MB).
  - Alternative, best of 3 tries (with hinge lugs): 7.6 minutes, peak commit 0.9 GB. Five named parts
    (rims, bridge, two temples); by the checklist: lens openings present (IoU 0.94), rims distorted (0.61), bridge, temples and hinges missing (coverage 0.38 to 0.43) [checker 04]; file 55 KB and 2,116 triangles (meets
    the file limits). Gate 1: A +1.38 (fail), B +0.35 (PASS), DBL +0.60 (fail by 0.1), front width
    -6.17 (fail: the cat ears and hinge blocks are not modelled), temple +19.9 (fail). Gate 3: Chamfer
    1.24 mm, H95 3.72, F@0.5 0.30, F@1 0.55 (all fail). Gate 4: held-out IoU 0.66 to 0.72 (fail). Tries
    2 and 3 were designed after seeing try 1 and 2 on this same frame, so they are optimistic.
- **Neither route passed.** The hull follows the outline better (IoU 0.73 to 0.87 against 0.66 to
  0.72) but is fat, heavy and has no parts; the part model is light, clean and named, with good lens
  openings, but its simple temples and missing decorations cost shape accuracy. Both are about 5 to 6 times the 0.25 mm Chamfer limit (5.6 and 5.0) [checker 04].
- **Segmentation on real photos (A6): EfficientSAM-Ti (Apache-2.0, 41 MB, ONNX) runs on this CPU in
  about 1.6 to 2.7 s per image** (peak commit 1.8 GB). With one box placed by me (an input set by eye),
  it separated the thin frame from the background well in 3 of 6 real pictures (the owner's front
  photo was the best: thin rims and temples traced, lenses left out), partly in 3 (leaks onto a hand
  or a basket; blurred near temples missed). With no input by eye (whole-picture box) it failed in 6 of
  6 (it picked the background). So it does not yet meet item 1's "no input set by eye".
- **Limits of this evidence:** one frame, a novelty one (cat ears, temples turned inward), outside the
  first scope; computer-made renders with exact masks and cameras; 12 low views instead of item 2's
  40; scale given; the scan's own accuracy unknown; this scan was in item 7's tier-1 test set and is now seen (P.2); the lead moved it to the tuning set at 21:21:08. Nothing here is proof for real photos.
- **Found on the way:** the OmniObject3D GLB and its official renders do not share one frame (the
  renders show the object 7.7% larger); the alignment had to be fitted (P.2). Item 6's written scale
  for this object (0.0044) differs from the file (0.0058).
- **Recommended next (JUDGEMENT):** keep both routes and combine them as r21 suggested: the hull (or the
  masks) to give the outline and rough shape, the part model fitted to it for clean named parts; give
  the part model curved temples, hinge blocks and an optional "decoration" layer; test on a first-scope
  frame (Objaverse full-rim models) with item 2's 40 views, then on real photos with masks from a
  segmenter prompted automatically.

## P. Plan and pass limits (written 20:46, before any route run)

**P.1 Choice of the two routes**

- **Baseline: the calibrated visual hull (r21's M2 code, `try-ON/scripts/frame3d/m2_visual_hull.py`,
  its FROZEN 18:43 settings), fed with silhouettes from the renders' alpha channel.**
  - Evidence: for item 2's capture mode (several photos with KNOWN cameras from the ChArUco board,
    02-input 2.2) r21 judged two routes that use known cameras: M2/M2b visual hull and M5 (hull plus
    lenses). M2b kept the thin silver rims that lit M2 lost (J2: minimum held-out IoU 0.953 against
    0.108; Chamfer 0.60 mm against 7.36 mm, r21 R.2, R.3, W.1), gave real size from the cameras
    without the printed size (J1: A -0.30, DBL +0.40 mm), ran in 63 to 108 s on this CPU, and is what
    Fittingbox's patent describes (r21 W.1). M1 (the best shapes) needs 3 fixed product photos plus
    the printed size, which is not item 2's input, and failed on the frame not made by r21 (J4). M4
    (TripoSR) was 3.3 to 23.9 mm off and is dropped (D10). M3 found points on 3 to 10% of a frame.
  - Why M2's code and not M2b's: M2b differs from M2 only by its backlit capture and its lens split
    by brightness. The renders here have an exact alpha mask (the "backlit" advantage, a clean
    silhouette, is given by the alpha) and the scan has no lenses. So the carving code of M2 with
    alpha masks is the same idea as M2b here. M5's lens step does not apply (no lenses).
  - Known limits before the run (r21 W.1): a hull cannot see hollows (front 2.4 to 2.6 mm too deep on
    r21's acetate frame), F@1 stayed 0.45 to 0.85, files 7 to 16 MB, one piece with no parts.
  - Label: SOURCE (r21 numbers, all on r21's own computer-made pictures) and JUDGEMENT (the choice).
- **Alternative: a part model fitted to several outlines** (r21's top judgement W "My reading", never
  built). A small parametric frame in mm, minimal as the brief asks:
  - front: two lens openings mirrored about the bridge, each a closed curve r(theta) (mean radius,
    width and height, 2 cosine and 2 sine terms), a rim band of width w around it, front depth t;
    face-form bend (each half turned about a vertical axis at the bridge); bridge = a bar between the
    inner rim edges at a fitted height and thickness;
  - temples: straight swept bars (height, width) from a hinge point at the outer rim edge, with
    length, opening angle and pantoscopic tilt;
  - nose pads: not modelled (the scan has moulded pads in the plastic front; D10's rule for separate
    pads does not apply); cat ears: not modelled (outside the first scope).
  - Pose: the frame stands upright on the table (item 2), so "up" is known (Blender world +Z); yaw and
    position are found automatically by a coarse search, then refined. No input set by eye.
  - Fit: all parameters optimised on the CPU (scipy Powell) so that the model's projected points
    match the masks in the 12 build views: symmetric distance-transform chamfer (mask distance at the
    model's projected points, plus the distance from every mask pixel to the nearest projected model
    point). Plain NumPy/OpenCV/SciPy: no install, no Mitsuba.
  - Then the GLB is built from the fitted parameters, parts named rim_L, rim_R, bridge, temple_L,
    temple_R.
  - Label: JUDGEMENT (design), r21 W for the idea.

**P.2 Input, split and truth (fixed before any run)**

- Input: `data/omniobject3d-glasses/glasses_002/renders/000.png` to `015.png` (512 x 512 RGBA) and
  `transforms.json` (Blender camera-to-world, camera_angle_x 0.8576 rad, so f = 560 px). Masks =
  alpha above 127.
- Split, fixed in the brief at 20:39 and in `scripts/05-routes/common.py` (HELD_OUT = [3, 7, 11, 15]):
  views 0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14 build; views 3, 7, 11, 15 held out for gate 4 only,
  never used to build, fit, tune or align.
- Cameras (MEASURED, `results/05-routes/inspect.json`): all 16 at radius 1.2 render units, elevation
  0.4 to 29.4 degrees, all round in azimuth. This is close to item 2's low orbit, without the top,
  side and straight-front views.
- Truth: `model.glb` (100,000 triangles, OmniObject3D scan simplified by the mirror) in mm.
  - Axes: the GLB is glTF Y-up; mapped to the renders' Blender Z-up by (x, y, z) -> (x, -z, y),
    chosen by projection (mean IoU 0.618 against 0.151 and 0.338 for the other two candidates,
    MEASURED, `inspect.json`).
  - FOUND: the GLB and the renders do not share one exact frame. Projected as given, the scan's
    silhouettes matched the alpha masks with IoU 0.54 to 0.70 only. A similarity fitted on the 12
    BUILD views only (`scripts/05-routes/align_truth.py`, distance-transform chamfer, Powell) gave
    scale 1.0769, rotation 0.054 degrees, shift under 0.001 render units; after it the scan's IoU is
    0.941 to 0.961 on all 16 views, 0.942 to 0.959 on the 4 held-out views (MEASURED,
    `results/05-routes/truth_alignment.json`, `logs/05-align-truth.log`; overlays
    `truth_align_000.png`, `_003.png`, `_007.png`, SEEN: red scan on green mask, edges agree within
    about a pixel). The dataset's own metadata gives an "all_view_alpha_consistency_median" of 0.858,
    which also says the two are not perfectly aligned (SOURCE, metadata.json).
  - mm: metadata.json "scale": 0.005810900147511153 render units per raw unit, "raw_max_abs":
    68.836151 (0.4 / 68.836 = 0.0058109, consistent). Raw units are taken as mm (JUDGEMENT, not
    stated in the files; the frame comes out 127.5 mm wide, plausible). NOTE: item 6's D1 wrote
    "scale": 0.004411293038105047 for this object; the metadata.json on disk says 0.0058109 (the
    0.0044 value is not in this file). I used the file.
  - So the renders' frame has 159.80 mm per render unit (= 1 / (0.0058109 x 1.0769)). Every route's
    output is put in mm with this same number. THE SCALE IS THEREFORE GIVEN TO THE ROUTES, from the
    truth alignment; it is not recovered by them. In the product the scale comes from the ChArUco
    board and the screen pitch or card (item 3), with its own error, which is NOT tested here.
  - Project axes (item 8 / r21 P.6): +Y up (Blender +Z), the front faces +Z (the tall end of the
    frame's depth axis, Blender +X here), +X = wearer's left; origin = box centre. Truth file:
    `results/05-routes/truth_mm.glb`; extent 127.53 x 57.05 x 94.60 mm (front width x height x
    overall depth, MEASURED).
- Truth dimensions by r21's `measure.py` (unchanged; wrapper `measure_wrap.py`), MEASURED
  (`results/05-routes/floor_truth_vs_itself.json`): A 42.48 mm, B 42.58, DBL 20.30, front width
  127.53, temple (r21's L15 rule) 38.49, rim thickness 3.75, front depth 4.43, overall depth 94.60.
  - The temple number is r21's own rule (skeleton from 15 mm behind the front), not ISO's rule from
    the hinge screw; on this scan it reads 38.5 mm though the frame is 94.6 mm deep, so the skeleton
    rule picks a short piece here (JUDGEMENT; the same rule is applied to both sides, so the error
    is still model minus truth under one rule, but it is NOT the ISO temple length).
- **Floor test (MEASURED, same file, 20:45:21 to 20:45:29):** truth against itself: every
  dimension error 0.000 mm (front depth -0.002), Chamfer 0.042 mm, H95 0.083 mm (the sampling floor;
  r21's floor was 0.057 mm), F@0.5 = F@1 = 1.0, every region present, both openings IoU 1.0.
- The reference: the scan has no published accuracy (06 D1), and it is a different object class
  from the first scope. Under item 7 this is tier 1 (development only, never proof).
- CONFLICT, reported: item 7 (7.2) puts the 5 OmniObject3D scans in the tier-1 TEST set ("not looked
  at while a method is built"). The brief for this item uses glasses_002 for the feasibility run.
  So glasses_002 is now SEEN by both routes and should be moved out of the tier-1 test set, or
  marked as seen, when the test set is fixed (JUDGEMENT; for the lead to decide; I did not edit
  item 7).

**P.3 Pass limits (item 1's, copied before any run; error = model minus truth)**

- Gate 1: A, B, DBL (d), total front width: within Â±0.5 mm each. Temple length: within Â±2.0 mm (here
  under r21's L15 rule, see P.2).
- Gate 3: Chamfer at most 0.25 mm; H95 at most 1.0 mm; F@0.5 at least 0.80; F@1 at least 0.95 (after
  r21's rigid fit, no scaling). Parts: every region present (coverage at least 0.90 within 1 mm):
  rim L and R, bridge, hinge L and R, temple L and R, lens openings L and R (front-projection IoU at
  least 0.90). Nose pads: not applicable (moulded, see measure_wrap.py).
- Gate 4 (computer-made pictures, known cameras): silhouette IoU at least 0.90 on EACH of the 4
  held-out views. Floor: the truth itself reaches 0.942 to 0.959 there (P.2), so 0.90 is reachable.
- Time at most 10 minutes per frame on this laptop's CPU; GLB at most 3 MB and 150,000 triangles; zero
  inputs set by eye. Peak memory: reported; the brief's own cap is about 3 GB per run.
- Gate 2 angles (face form, pantoscopic, temple opening) are NOT measured here: measure.py has no
  angle measure and none was written in this time box (section N).
- A route "passes" only if every limit holds. Each number is also reported alone.
- Tries: at most 3 per route (rule 25); each change must be a different idea, written with its reason
  BEFORE it is run. Pre-registered for the baseline: try 1 = r21's frozen settings (MISS_K 3: a voxel is
  carved only when 3 views say "outside", chosen by r21 for 49 noisy views). If try 1 fails, try 2 =
  the classic hull (MISS_K 1), because the alpha masks here are exact and only 12 views exist, so the
  noise-robust rule of r21 should leave the hull too fat (JUDGEMENT, written before try 1).

## R. Results per run

All numbers MEASURED on computer-made renders of a real scan, exact cameras; not real photos. Scale
given (P.2). Judged by `scripts/05-routes/eval_route.py` (r21's measure.py for gates 1 and 3, my
region checklist, silhouette IoU on the 4 held-out views for gate 4).

**R.A1 Route A (baseline, r21 M2 visual hull), try 1: r21's frozen settings (MISS_K 3), 20:48:43 to
20:48:51** (`results/05-routes/route_a/try1_missk3/`, `logs/05-route-a-try1_missk3.log`; eval in
`eval/verdict.json`, `eval/measure.json`; the first run at 20:48:23 gave the same mesh but its memory
reader returned 0, fixed and run again)
- Runs on this CPU: yes. Wall clock 8.3 s (M2's own time 7.8 s). Peak memory: working set 1,017 MB,
  commit 1,788 MB.
- File: 25,795,400 bytes, 1,074,676 triangles, 65 separate pieces, watertight: FAILS the 3 MB /
  150,000 limits (8.2 and 7.2 times over).
- Gate 1: A, B, DBL not measurable (no lens opening found in the front projection); front width
  -119.41 mm (only 8.12 mm of model inside the "front region", because lumps of uncarved space stick
  out in front of the frame and become the front); temple (L15) +28.18 mm. FAIL.
- Gate 3: Chamfer 8.87 mm, H95 52.17 mm, F@0.5 0.118, F@1 0.299. Regions: rims distorted (0.67,
  0.70), bridge, both hinges and both temples missing (coverage 0.32 to 0.49 after the rigid fit),
  both lens openings missing. FAIL.
- Gate 4: held-out IoU 0.484 (view 3), 0.604 (7), 0.350 (11), 0.450 (15); mean on the build views
  0.688. FAIL.
- SEEN (`eval/sheet_heldout.png`): the whole frame is inside the model (no green, i.e. no part of the
  held-out mask is missed), but large red lumps of uncarved space hang around it, the biggest under
  the frame in view 11. Reason (JUDGEMENT): with MISS_K 3, a voxel survives unless 3 of the 12 views
  see it outside; space seen by few views is never carved. r21 chose MISS_K 3 for 49 noisy views.
- Verdict: fails every gate. As pre-registered, try 2 follows.

**R.A2 Route A, try 2: the classic hull (MISS_K 1), 20:50:09 to 20:50:14.** Different idea, written
in P.3 before try 1: the alpha masks are exact and only 12 views exist, so a voxel is carved as soon
as ONE view sees it outside. Nothing else changed. (`results/05-routes/route_a/try2_missk1/`,
`logs/05-route-a-try2_missk1.log`)
- Runs on this CPU: yes. Wall clock 4.5 s (silhouettes 0.12 s, carving 2.9 s). Peak memory: working
  set 448 MB, commit 1,218 MB.
- File: 11,103,084 bytes, 462,584 triangles, 5 pieces, watertight: FAILS the file limits (3.5 and
  3.1 times over). One mesh: no named parts, no lens part (the scan has none), one colour.
- Gate 1 (model minus truth): A -1.73 mm (40.75 against 42.48), B -0.58, DBL +2.85 (23.15 against
  20.30), front width +1.02 (128.55 against 127.53), temple (L15) +3.10. All five outside their
  limits (Â±0.5, temple Â±2.0). FAIL. Also rim thickness +3.38 mm, front depth +2.69 mm, overall depth
  +9.36 mm (not gate-1 items; same direction as r21: a hull is too thick where no view sees between
  parts).
- Gate 3: Chamfer 1.404 mm (limit 0.25), H95 3.494 mm (limit 1.0), Hausdorff 53.7 mm, F@0.5 0.511
  (limit 0.80), F@1 0.753 (limit 0.95); precision at 1 mm 0.694, recall at 1 mm 0.822. Regions: rim
  R 0.900 and rim L 0.911 present; bridge 0.698, temple R 0.734, temple L 0.793, hinge R 0.782,
  hinge L 0.617 distorted; lens openings present (IoU 0.936 L, 0.950 R). FAIL.
- Gate 4: held-out IoU 0.828 (view 3), 0.866 (7), 0.731 (11), 0.804 (15); limit 0.90 each (the truth
  itself reaches 0.942 to 0.959). Build views mean 0.885. FAIL.
- SEEN (`eval/sheet_heldout.png`): the held-out masks are fully covered (no green), the frame's
  shape is right in all 4 views, with a thin red border all round (the hull is fatter than the frame)
  and a few floating red bits (space no build view carved; one under the frame in view 11, one
  behind the temples in views 3 and 15). This matches the low precision and the +9.4 mm overall depth.
- Verdict: runs, fast, every part present or distorted, nothing missing; fails gates 1, 3, 4 and the
  file limits. A third try was not spent: the remaining errors (fat edges, uncarved bits from only 12
  views, no parts) are properties of a hull from 12 low views, which r21 also found with 49 views
  (W.1); no different idea inside the hull route was left that this time box could test
  (JUDGEMENT).

**SEEN before route B (20:51, build views only, `results/05-routes/build_views_sheet.png`):** the frame
stands upright on its rims and temple tips; ONE temple is folded flat behind the front (it crosses
the lenses in the back views 0, 2, 6, 12), the other is open and goes back, bending down at its end.
So the scan is not a frame with a symmetric pair of open temples; the part model's temples were given
independent angles for this reason (written in `route_b_parts.py` before its first run).

**R.B1 Route B (alternative, part model fitted to outlines), try 1, 20:53:09 to 20:57:00**
(`results/05-routes/route_b/try1/`, `logs/05-route-b-try1.log`, judging `logs/05-route-b-try1-eval.log`,
`eval/verdict.json`; fitted numbers `params.json`)
- Runs on this CPU: yes. Wall clock 231.2 s (8,602 loss evaluations, about 27 ms each). Peak memory:
  working set 103 MB, commit 883 MB. No install; no input set by eye.
- Pose search worked by itself: 5 of the 12 yaw starts ended at psi 2.1 to 2.2 degrees with the lowest loss (7.98 px), 6 at about 182 degrees (10.0 to 10.1 px) and 1 at 103 degrees (15.5 px) [corrected from the log by checker 04]. psi near 0 means the
  front faces Blender +X, the same direction found from the truth's shape in P.2 (an independent
  agreement) (MEASURED, log).
- File: 54,260 bytes, 2,100 triangles, 5 named parts (rim_L, rim_R, bridge, temple_L, temple_R),
  inside the file limits.
- Gate 1: A +1.38 mm (43.85 against 42.48), B -19.68 (22.90 against 42.58), DBL +1.70, front width
  +3.55, temple (L15) +17.26. FAIL. (B and the openings are cut by the temples: see SEEN.)
- Gate 3: Chamfer 2.268 mm, H95 8.776 mm, F@0.5 0.208, F@1 0.432. Regions: rims distorted (0.56,
  0.63), bridge, temples and hinges missing (0.28 to 0.43), lens openings missing (IoU 0.457, 0.452).
  FAIL.
- Gate 4: held-out IoU 0.586 (view 3), 0.657 (7), 0.490 (11), 0.538 (15); build views mean 0.649. FAIL.
- SEEN (`build_sheet.png`, build views 0, 4, 5, 13 only; the held-out sheet was made by the judging
  script at the same time): the rims sit on the real rims (the round openings line up); BOTH temples
  came out turned about 40 degrees inward (fitted yaw -38.7 and -45.3 degrees) and 13.9 mm wide
  (fitted th_w): flat slabs that half cover the folded temple and half the open one, a compromise of
  two local fits; the cat ears are missing (not modelled, as planned). The slabs lie within 15 mm of
  the front, so measure.py's front projection sees them across the openings, which is why B and the
  openings fail.
- Verdict: runs, small and clean file with named parts, pose found automatically; fails gates 1, 3, 4.

**Try 2 of route B, idea written at 20:59:55 BEFORE it ran.** Different idea, not a re-tune: (1) the
part sizes are kept inside physical ranges for real frames (temple width 1.5 to 6 mm, height 2 to 8,
rim width 1.5 to 8, front depth 2 to 8, r0 12 to 30, temple segment lengths 40 to 130 and 5 to 50 mm;
JUDGEMENT, typical frames, not read from the truth); (2) the front is fitted first; (3) each temple is
then found by an EXHAUSTIVE grid over its own yaw (-100 to +30 degrees) and pitch (-10 to +45 degrees)
in 5-degree steps with the other temple fixed, two rounds, instead of 4 starting yaws; (4) the final
joint fit keeps each temple within Â±10 degrees of its grid result, so the two temples cannot drift to
one shared compromise. Reason: try 1's failure (SEEN above) was two temples meeting in the middle and
growing wide to cover both. HONEST NOTE: this change was decided after seeing try 1's build-view
overlay AND its gate numbers on this same (only) frame, so try 2 is not an independent test: its
numbers are optimistic for a new frame.

**R.B2 Route B, try 2 (mode v2), 21:00:20 to 21:05:36** (`results/05-routes/route_b/try2/`,
`logs/05-route-b-try2.log`, `eval/verdict.json`, `build_sheet.png`)
- Runs on this CPU: yes. Wall clock 315.6 s (11,666 evaluations). Peak memory: working set 103 MB,
  commit 883 MB. File 54,268 bytes, 2,100 triangles, 5 named parts (inside the limits).
- The exhaustive temple grid chose yaw -40 / -45 degrees, pitch 5 degrees for the two temples (log),
  and the final fit kept them at -41.3 and -46.6 degrees; temple width went to its upper bound 6.0 mm.
- Gate 1: A +1.10 mm, B -20.18, DBL +2.85, front width -1.78, temple (L15) +20.83. FAIL.
- Gate 3: Chamfer 2.508 mm, H95 7.796 mm, F@0.5 0.194, F@1 0.355 (precision at 1 mm 0.368, recall
  0.343). Regions: rim L distorted (0.53), all others missing (0.09 to 0.48); openings missing (IoU
  0.429, 0.457). FAIL (worse than try 1 on shape).
- Gate 4: held-out IoU 0.524 (view 3), 0.638 (7), 0.476 (11), 0.491 (15); build mean 0.646. FAIL.
- SEEN (`build_sheet.png`, build views): the rims again sit on the real rims; the two temples, now
  6 mm wide, again run inward behind the front, and in build views 0 and 4 they follow the real
  temples closely; the ends of the temples and the cat ears do not match (green left over in view
  13).
- CORRECTION of my 20:51 reading above (kept as written): that both independent temple searches
  (try 1 starts, try 2 exhaustive grid) land on about -40 to -47 degrees, and that the fit then
  matches back view 0 and side view 4, says the scan's two temples are most likely BOTH turned
  inward, crossing behind the front, not "one folded, one open" (JUDGEMENT from the fits; also
  consistent with the truth's short L15 temple of 38.5 mm and its 94.6 mm overall depth). Not checked
  against the truth's geometry part by part.
- Why B fails in both tries (JUDGEMENT): measure.py takes everything within 15 mm of the front as
  "front". The model's temples start at the rim's edge and turn inward at once, so they cross the
  lens openings inside that 15 mm and close them in the front projection (B about 22 mm instead of
  42.6). The real frame has hinge blocks that run straight back first, so its temples turn inward
  farther behind.

**Try 3 of route B, idea written at 21:07:58 BEFORE it ran (mode v3).** Different idea, a change of
the model's structure: a HINGE LUG. Each temple first runs straight back from the rim edge by a fitted
length Lh (0.5 to 25 mm, start 10 mm), then turns by its yaw. Everything else as try 2. Reason: the
SEEN above (real frames have hinge blocks; the model's temples turned at the rim edge). Same honest
note as try 2: decided after seeing tries 1 and 2 on this same frame, so not an independent test.

**R.B3 Route B, try 3 (mode v3, hinge lug), 21:08:17 to 21:15:56** (`results/05-routes/route_b/try3/`,
`logs/05-route-b-try3.log`, `eval/verdict.json`, `build_sheet.png`, `eval/sheet_heldout.png`)
- Runs on this CPU: yes. Wall clock 458.6 s = 7.6 minutes (12,396 evaluations), inside the 10-minute
  limit. Peak memory: working set 103 MB, commit 883 MB. File 54,644 bytes, 2,116 triangles, 5 named
  parts (rim_L, rim_R, bridge, temple_L, temple_R; the lug is part of each temple), inside the limits.
  No install; no input set by eye.
- Fitted (params.json): lens centres Â±32.19 mm, mean opening radius 21.70 mm, rim width 3.61 mm,
  front depth 4.02 mm, hinge lugs 20.0 and 18.1 mm, temple yaw -48.4 and -54.8 degrees (both turned
  inward), temple bar 5.7 x 5.2 mm. Final loss 1.836 px (try 2: 2.473; try 1: 2.386).
- Gate 1 (model minus truth): A +1.38 mm (43.85 against 42.48): FAIL; B +0.35 (42.93 against 42.58):
  PASS; DBL +0.60 (20.90 against 20.30): FAIL by 0.10 mm; front width -6.17 (121.35 against 127.53):
  FAIL; temple (L15) +19.87: FAIL. Also rim thickness -0.18, front depth -0.32, overall depth -2.50
  (not gate-1 items).
- Gate 3: Chamfer 1.243 mm (limit 0.25), H95 3.720 mm (1.0), Hausdorff 9.97 mm, F@0.5 0.298 (0.80),
  F@1 0.553 (0.95); precision at 1 mm 0.601, recall 0.512. Regions: rims distorted (0.61, 0.61);
  bridge 0.41, temples 0.43, hinges 0.38 and 0.40: missing; lens openings PRESENT (IoU 0.937 L, 0.944
  R). FAIL.
- Gate 4: held-out IoU 0.717 (view 3), 0.709 (7), 0.658 (11), 0.678 (15); limit 0.90 (truth's own
  0.942 to 0.959). Build views mean 0.724. FAIL.
- SEEN (`build_sheet.png` and `eval/sheet_heldout.png`): the rims, the bridge and both inward-turned
  temples now lie on the real ones in all 8 pictures; what is left over in green is the two cat ears
  (not modelled), the curve of the real temples (the model's are straight bars with one bend) and the
  thin edges. In red, small overshoots at the temple ends and the lugs.
- Why front width fails by 6.2 mm (JUDGEMENT): measure.py's front width is the x extent of everything
  within 15 mm of the front; on the real frame that includes the cat ears' outer tips and the hinge
  blocks, which stick out sideways; the model has neither.
- Why the shape scores stay low although the overlay looks close (JUDGEMENT): the frame's parts are
  2 to 6 mm thick, so a misplacement of 1 to 2 mm (3 to 6 px here) already halves the share of points
  within 0.5 mm; the ears (missing) and the straight temples (real ones curve) add the rest.
- Verdict: runs in 7.6 minutes on the CPU, small clean file with named parts and real lens openings,
  fully automatic; B passes, DBL misses by 0.1 mm; fails A, front width, temple, gates 3 and 4. Tries
  used: 3 of 3 (rule 25). Not tuned further.

## SEG. Segmentation check on real photos (A6)

**SEG.1 Model chosen, and why.** EfficientSAM-Ti, ONNX encoder + decoder (Apache-2.0, 41.4 MB
together), from item 6's usable list (C2). Preferred over MobileSAM because its ONNX files come from
Hugging Face (fast here) while MobileSAM's encoder sits on a GitHub release (about 33 KB/s on this
PC, 06 C3), and because it ships its own decoder in ONNX. onnxruntime 1.26 is already on this PC.
No SAM-family file was on the PC (section C). Label: SOURCE (06 C2, C3) and JUDGEMENT (the choice).

**SEG.2 Images (fixed before the run), all REAL camera pictures:**
- LeRobot `front_episode_000020.mp4` (Apache-2.0), frames at 3 s, 10 s and 20 s (640 x 480): t3 the
  glasses lie on a wooden table, unoccluded, about 195 px wide; t10 held between two robot grippers
  in the air; t20 one gripper holds a rim, one temple hangs to the table (SEEN).
- The owner's photos (read only, not copied; 1280 x 720, thin dark metal round frame held in front of
  white paper): `2-front/20261213-001931_002_front.jpg`, `5-three-quarter/20261213-001931_005_side-left.jpg`,
  `3-back-inside/20261213-001931_011_back.jpg`. Chosen because the frame is on the white paper and no
  face is in the picture (I looked at each; `4-edge-top-or-bottom/..._009_top.jpg` was looked at and
  NOT used because part of a face shows). Hands hold the frame in all three, and the paper does not
  cover the whole background.
- Prompts: "auto" = one box = the whole picture minus 2% at each edge (no input set by eye); "eye" =
  one box around the glasses that I placed by eye after looking at the picture (written in
  `seg_check.py`: t3 [125, 368, 325, 450], t10 [165, 220, 380, 412], t20 [238, 200, 460, 452], owner 002
  [360, 180, 750, 455], 005 [375, 140, 930, 460], 011 [340, 215, 1040, 690], as x0, y0, x1, y1 px). The eye
  box is an INPUT SET BY EYE: item 1 wants zero, so the eye-box results do not meet item 1's
  automation rule.
- Saved pictures: only a crop of the eye box (+20 px) with the mask in red, in `results/05-routes/seg/`;
  no picture goes into this document.

**SEG.3 Run (MEASURED, 20:58:05 to 20:58:22, nothing else of mine running; `scripts/05-routes/seg_check.py`,
`logs/05-seg-check.log`, `results/05-routes/seg/seg_results.json`).**
- Runs on this CPU: yes, onnxruntime CPU provider, default threads. Loading both files 0.68 s.
- Time per image: encoder 1.55, 1.60, 1.71 s on the 640 x 480 frames; 2.44, 1.87, 2.14 s on the
  1280 x 720 photos (the model resizes inside). Decoder 0.03 to 0.31 s per prompt. So about 1.6 to 2.7
  s per image with one prompt.
- Peak memory of the process: working set 1,143 MB, commit 1,814 MB.
- Model size: 41,365,489 bytes (encoder 24,799,761 + decoder 16,565,728).

**SEG.4 What the masks show (SEEN: I opened all 12 crops in `results/05-routes/seg/`).**
- **Auto prompt (whole picture, no input by eye): FAILED on 6 of 6.** In every picture the mask is
  the BACKGROUND, not the glasses: the table and wall (LeRobot t3, t10, t20: 53 to 66% of the picture),
  the white paper around the frame (owner 005 and 011: 42% and 36%), or scattered blobs on the paper
  (owner 002: 19%). The glasses are the part left OUT of the mask. Only 4 to 35% of each auto mask
  lies inside the eye box. (Model's own predicted IoU 0.64 to 0.96, so its score does not warn of the
  failure.)
- **Eye box prompt (one box set by eye):**
  - LeRobot t3 (glasses on the table, unoccluded): the whole pair is separated from the table,
    both temples included; the lens areas are filled in with the frame (one solid object, lenses not
    separated from the rims). Frame separated: YES, but rims and lenses are one region.
  - LeRobot t10 (between grippers): the glasses are found, lenses partly filled, but the mask LEAKS
    onto the basket behind (a large region). PARTLY, with a background leak.
  - LeRobot t20 (one temple hanging to the table): the rim and the thin hanging temple are traced
    well to the tip; the part behind the gripper is cut off. YES for what is visible.
  - Owner 002 (front, thin metal frame on paper): both thin rims, the bridge and both temples are
    traced as thin lines, lens interiors left out; the shine on the right lens is not included. YES:
    the best result of the 12.
  - Owner 005 (three-quarter): rims and both temples traced, but the mask LEAKS onto the right hand
    (a thumb-sized blob) and into the lower part of one lens. PARTLY.
  - Owner 011 (back, temples coming toward the camera, out of focus): both rims, the bridge and the
    pads are traced well; the near, blurred temples are MISSED (one fully, the other in fragments).
    PARTLY.
- Summary (JUDGEMENT from the 6 pictures): with a box set by eye, EfficientSAM-Ti separates a thin
  real frame from a plain background well (owner 002, LeRobot t3 and t20) and partly where hands,
  grippers or clutter touch the frame (leaks in 2 of 6, missed blurred temples in 1 of 6). With no
  input set by eye (whole-picture box) it fails in 6 of 6. So, as run here, it does NOT meet item 1's
  "no input set by eye". Not measured: pixel accuracy (no hand-made true masks exist for these
  pictures), so these are judgements from looking, not numbers.
- Idea, NOT TRIED: the auto masks are near-perfect BACKGROUND masks on the plain-paper pictures (005,
  011), so their complement (minus hands) may give the frame without any input by eye; or a box from
  a detector, or the ChArUco board's known position (item 2), could replace the eye box.

## N. Not answered

- **Real photos for the routes:** NOT TRIED. Both routes ran only on computer-made renders of a real
  scan with exact cameras and exact alpha masks. In real photos the masks come from segmentation
  (SEG shows how hard that is) and the cameras from the ChArUco board (item 2), each with errors not
  present here.
- **Scale recovery:** not tested. The mm per render unit was GIVEN to both routes from the truth
  alignment (P.2). The board/screen/card scale of item 3 and its error were not part of this run.
- **A first-scope frame:** not tested. glasses_002 is a novelty frame with cat ears and one temple
  folded behind the front; no conventional full-rim frame with an open, symmetric pair of temples was
  run. The other 4 OmniObject3D scans and the Objaverse models were not run (time box; feasibility only).
- **Item 2's full capture (40 views with top, sides, straight front and back):** not available here;
  the 16 official renders are a low orbit (0.4 to 29.4 degrees). Results with 40 views: NOT TRIED.
- **Gate 2 angles** (face form, pantoscopic, temple opening) and the ISO temple length (from the
  hinge-screw axis): not measured; measure.py has no such measures and none was written here.
- **The scan as truth:** its own accuracy is unknown (06 D1); raw units were taken as mm
  (JUDGEMENT). The GLB and the official renders did not share one frame (scale 1.0769 found by
  alignment); why, is not known (the mirror's conversion, or the official render normalisation).
- **Item 6's scale number:** item 6 D1 wrote 0.004411293038105047 for glasses_002's "scale"; the
  metadata.json on disk says 0.005810900147511153. Not resolved here (I did not edit item 6).
- **The test-set conflict with item 7** (P.2): for the lead.
- **GLB loading in three.js r160:** NOT TRIED for this item's files; they were read back only by r21's
  `glb_io.py` (inside measure.py) and drawn by my own silhouette code.
- **Segmentation accuracy in numbers:** no hand-made true masks exist for the 6 pictures, so only my
  judgement from looking. An automatic prompt (complement of the background mask, a detector, or the
  board's known position): NOT TRIED. SAM 2.1, MobileSAM, BiRefNet: NOT TRIED (one model only, as asked).
- **Repeatability:** each route was run once per try; no second run to see the spread of the fit.
- **Route A's third try:** not spent (R.A2 gives the reason). Route B: 3 of 3 tries used.
- **Materials and lenses** (item 9): not part of this item. The scan has no lenses, so the lens split
  of M2b/M5 was not exercised.

## C. Clean-up and downloads

- Rule-23 search before any segmentation download (`scripts/05-routes/find_existing_seg.ps1`, log
  `logs/05-find-seg-20261213-204216.txt`, 20:42:16 to 20:43:28): E:\, D:\, C:\Users, C:\Program Files
  (and x86), C:\Python313, C:\ProgramData, files over 1 MB named like EfficientSAM, MobileSAM, SAM 2,
  SAM ViT, U2Net, IS-Net, BiRefNet, Silueta: none found (not found by me).
- Downloaded (`scripts/05-routes/get_efficientsam.ps1`, log `logs/05-get-efficientsam.log`), into
  `models/efficientsam/`, in the data/SOURCES.md style:
  - https://huggingface.co/yunyangx/EfficientSAM/resolve/main/efficientsam_ti_encoder.onnx, 20:46:40,
    24,799,761 bytes, SHA-256 84ED466FFCC5C1F8D08409BC34A23BB364AB2C15E402CB12D4335A42BE0E0951,
    Apache-2.0 (HF card "license: apache-2.0", 06 C2).
  - https://huggingface.co/yunyangx/EfficientSAM/resolve/main/efficientsam_ti_decoder.onnx, 20:46:43,
    16,565,728 bytes, SHA-256 A62F8FA5EA080447C0689418D69E58F1E83E0B7ADF9C142E2BD9BCC8045C0B11,
    Apache-2.0.
  - https://raw.githubusercontent.com/yformer/EfficientSAM/main/LICENSE, 20:46:43, 11,357 bytes, SHA-256
    C71D239DF91726FC519C6EB72D318EC65820627232B2F796219E87DCF35D0AB4, saved as `LICENSE.txt` (its first
    line: "Apache License, Version 2.0, January 2004").
  - Sizes match item 6's C2 (24,799,761 and 16,565,728 bytes). No login. 11 s in all.
- Nothing installed (no pip). LeRobot frames made with the ffmpeg already on this PC
  (`C:\Users\Lenovo\Documents\windows-retail-app\builds\x64\release\src\ffmpeg.exe`, read only),
  written to `work/05-tmp/lerobot/`.
- **Clean-up (21:19:03 to 21:19:04), each listed before deleting:**
  - `work/05-tmp/` (4 files, 1,036,188 bytes): the 3 LeRobot frames (353,087 + 344,708 + 336,306) and
    measure.py's hidden-point cache (2,087 bytes, redirected here by measure_wrap.py).
  - `models/efficientsam/` (3 files, 41,376,846 bytes): both ONNX files and LICENSE.txt. Deleted after
    the measured run, as the plan's rule 9 asks for model files; re-download from the two URLs above
    (11 s here), checked by the SHA-256 values above.
  - `scripts/05-routes/__pycache__/` (1 file, 11,498 bytes).
  - The empty folders `work/` and `models/` (made by me in this item) were removed.
  - E: free before 9,452,171,264 bytes, after 9,494,614,016 bytes: 42,442,752 bytes (about 42 MB)
    freed (read from the disk). At the start of the item (20:41:17) E: had 9,538,232,320 bytes free.
- **Kept:** `results/05-routes/` (62 files, 43,322,146 bytes; the three big files are route A's two
  GLBs, 25,795,400 and 11,103,084 bytes, kept as failed runs on record, and the truth file
  truth_mm.glb, 2,400,784 bytes), the scripts in `scripts/05-routes/`, and 13 logs `logs/05-*`.
- **One write outside this project folder, found at the end:** importing r21's measure.py made Python
  rewrite its bytecode cache `try-ON/scripts/frame3d/__pycache__/measure.cpython-313.pyc` (40,983
  bytes, 20:45:22). It is Python's automatic cache of the unchanged measure.py; I left it (deleting it
  would be another change there). No source file outside this item's folders was changed.
- **Programs:** at 21:18:33 the only process with "eyewear-reconstruction", "05-routes" or "05-tmp"
  in its command line was PID 21664, `scripts/watch-progress.ps1`, started 19:58:57: the lead's
  progress window, not mine, left running. My route-B windows had closed themselves (logs end with
  "window end"). Nothing installed; nothing written to C: or D: by me (TEMP and TMP pointed at
  `work/05-tmp` for every program).

Status: FINISHED 21:20:09
