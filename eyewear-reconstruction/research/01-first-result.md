# Item 1. The first result

Status: FINISHED 20:01:01 (written by the lead; desk work, no new search)

The owner's point 1: "Choose the first measurable output ... List the dimensions that matter and set
an initial acceptable error for each. Stop when: the first output, dimensions, error measure, and
excluded frame types are written down." Plus addition A2 (automation, time, file, success rate) from
`docs/02-RESEARCH-PLAN.md`.

Labels: SOURCE (a standard or paper, exact words), MEASURED (our run, file named), JUDGEMENT (the
lead's own choice or reading).

## 1.1 Already known (not redone)

- **ISO 8624 defines the frame's measures.** a: horizontal boxed lens size, the box "that circumscribes
  the lens shape"; b: vertical boxed lens size; c: boxed centre distance; d: distance between lenses;
  l: overall length of side, "from the intersection of the dowel screw's axis with the median plane of
  the joint to the end of the side ... the drop having been straightened". SOURCE: r21 desk-a 2.2
  (ISO 8624:2020 sample).
- **ISO 12870:2016 clause 4.4 tolerances:** "a) horizontal boxed lens size: ±0,5 mm; b) distance
  between lenses: ±0,5 mm; c) overall length of side: ±2,0 mm". These apply "when measured with a
  linear measuring device that is accurate to at least 0,1 mm". SOURCE: r21 desk-a 2.4.
- **r21's measuring rules and pass limits,** fixed before its runs (r21 P.6, P.7):
  - B, front width, rim thickness and front depth: ±0.5 mm;
  - Chamfer at most 0.25 mm, 95th percentile at most 1.0 mm, F-score at 0.5 mm at least 0.80 and at
    1.0 mm at least 0.95;
  - every listed part present;
  - at most 10 minutes per frame.

  Most of these are r21's own choices (JUDGEMENT).
- **A patent's targets:** about ±0.5 mm for fit, ±0.25 mm on nose-pad surfaces; "rendering alone ... as
  poor as +/−1 mm or more". This is the writer's estimate, not a test. SOURCE: r21 desk-a 1.21.
- **The frame file:** at most 3 MB and 150,000 triangles. SOURCE: Khronos 3D Commerce mobile budget,
  r21 desk-a 3.11; D10 and D9 amended in try-ON docs/11.
- **r22's real-photo rule:** a model "fits" a held-out photo if IoU with 2 px tolerance is at least
  0.60 AND the mean edge distance is at most 1.0 mm (r22 A.5, JUDGEMENT). The lesson from r21: SSIM
  alone is not a valid check for thin frames (0.955 on a model with its rims missing).
- **The visible opening is not the printed lens size.** ISO's a is the lens shape in the frame's
  groove. A photo shows the visible inner edge of the rim, which is smaller (r22 A.4, JUDGEMENT).

## 1.2 The first output (recommended)

**Recommended: a complete 3D model of one conventional full-rim frame, in a GLB file at real size,
together with its measurement report.** The model has: the front with both lens openings and lenses,
the bridge, the nose-pad area, both hinges and both temples. The front contour alone is not chosen
as the first output.

Because:
- The goal's output list is a complete model (front, lens openings, bridge, hinges, temples,
  thickness, curvature). Try-on needs the temples (docs/11 D9 target 6, arms behind the ears) and the
  nose contact (target 10). A contour alone cannot feed try-on.
- The front contour is still measured first. The front dimensions are the first thing judged (gate
  1 below), so a contour comes out on the way. It does not need its own project.
- The only sub-millimetre result found anywhere is for a 2D contour. It used a fixed 4-camera rig and
  worn glasses, which is not our input (01 A1). No full 3D model of a real frame with an accuracy in
  mm was found (r21 desk-b, "Not found"). So there is no outside result to copy for either choice.

Against, and how it is handled: a full model is harder, and the temples and nose pads are partly
hidden in photos. Item 4 labels each such part "inferred", and item 8 makes the output say so.

The order of judging, each part reported alone:
1. Gate 1: the front dimensions.
2. Gate 2: the temples, the angles and the depth.
3. Gate 3: the surface shape and the parts checklist.
4. Gate 4: agreement with the held-out photos.

## 1.3 Dimensions, limits and error measure

The error is always the model minus the reference, signed, in mm (or in degrees). It is measured by
one script on both the model and the reference, as in r21 P.6. A limit is judged only where the
reference itself is known to one fifth of the limit (item 7; 01 A8). Otherwise the value is reported
as "cannot be judged".

**Gate 1, the front**
- **A, lens width:** ±0.5 mm (ISO 12870 4.4 a). The model reports two numbers: A visible (measured
  from the photos) and A boxed (A visible plus a groove allowance, labelled INFERRED until item 4
  shows the groove can be seen). Each is judged against a reference that measures the same thing:
  a caliper on the visible opening, or the printed size for A boxed.
- **B, lens height:** ±0.5 mm (r21's own choice, JUDGEMENT).
- **d, distance between lenses (the printed "bridge" number):** ±0.5 mm (ISO 12870 4.4 b).
- **c, distance between the boxed centres:** ±0.5 mm (JUDGEMENT). It is reported because try-on
  places the optical centres from it.
- **Total front width:** ±0.5 mm (r21's own choice). Fittingbox scales its photo models from this one
  number (r21 desk-a 1.11, COMPANY CLAIM), so it matters for size.

**Gate 2, the temples, angles and depth**
- **l, temple length:** ±2.0 mm (ISO 12870 4.4 c), now measured by the ISO rule: from the hinge-screw
  axis, the drop straightened. r21's own rule (from 15 mm behind the front) is dropped.
- **Rim thickness (front face width of the rim) and front depth:** ±0.5 mm (r21's own choice).
- **Face form angle (the front's wrap):** ±2 degrees (JUDGEMENT; ISO 8624 mentions a "significant face
  form angle" but gives no tolerance in what was read).
- **Pantoscopic angle (the temple against the front, side view):** ±2 degrees (JUDGEMENT).
- **Temple opening angle (open, top view):** ±3 degrees (JUDGEMENT; r22 had to assume 5 degrees).
- **Nose-pad position (pad centre against the bridge):** ±1.0 mm (JUDGEMENT; the patent's ±0.25 mm
  is for pad surfaces and is an estimate). If item 4 finds the pads cannot be recovered from the
  photos, this is reported as INFERRED and left out of pass/fail.

**Gate 3, surface and parts** (only where a 3D reference exists)
- Chamfer at most 0.25 mm; 95th-percentile distance at most 1.0 mm; F-score at 0.5 mm at least 0.80;
  at 1.0 mm at least 0.95. Measured after a rigid fit without scaling (r21 P.6, P.7, kept as they
  were).
- Every part on the checklist present: left and right rim, left and right lens opening, bridge, nose
  pads, left and right hinge, left and right temple (r21 P.6.3).

**Gate 4, agreement with the photos** (the "visual comparison" output)
- On held-out real photos: IoU with 2 px tolerance at least 0.60 AND mean edge distance at most
  1.0 mm (r22 A.5, kept). On computer-made pictures with known cameras: silhouette IoU at least 0.90
  (r21 P.7).
- SSIM may be reported but never decides on its own (r21 lesson).
- Item 7 fixes the final numbers for each tier; these are the starting values.

## 1.4 Automation, time, file and success rate (addition A2)

- **Fully automatic.** Zero inputs set by eye or by hand for each frame: only the photos, plus one
  typed measurement if item 3's scale rule allows it. Reason: r22 needed three inputs set by eye (card
  edges, rough lens centres, which way up), and a catalogue of thousands of frames cannot have a
  person in the loop.
- **Time:** at most 10 minutes per frame on this laptop's processor (r21's own limit, kept). The
  builder runs before the try-on, not live (D10). The measured time is always reported.
- **File:** glTF 2.0 binary (GLB), in metres, at most 3 MB and 150,000 triangles (D10, Khronos).
- **Success rate (JUDGEMENT numbers):**
  - at least 90% of the real test frames inside the first scope give a complete model that passes
    gates 1 to 4;
  - zero silent failures: every output that fails a limit carries the system's own "low confidence /
    not reliable" flag;
  - the uncertainty is honest: each reported 95% interval contains the reference value in at least
    90% of the measured dimensions.

  Reason: a confident but wrong frame would mislead a shopper. The owner's rule: "if not working then
  say clearly it is not working".

## 1.5 Frame types in and out of the first result

**In:** conventional full-rim frames with an opaque front, plastic (acetate) or metal, where:
- the rim is at least 2 mm wide seen from the front;
- the front has little wrap (face form angle under about 10 degrees);
- the lenses are clear demo lenses, or there are none.

Both thresholds are JUDGEMENT. 2 mm is chosen because the owner's 1.38 mm wire frame broke into gaps
where the metal shone (r22 C.2), r21's way 2 failed on its thin silver frame with noisy pictures, and
the 2024 paper says frames are "only a few pixels wide in some places" (r21 desk-b C4).

**Out of the first result** (evaluated later in the goal's order; postponed, never dropped,
`memory/nothing-deferred-is-dropped.md`):
- thin metal (rim under 2 mm, such as the owner's own frame);
- transparent or translucent fronts;
- rimless;
- semi-rimless (nylon thread);
- curved sports wraps;
- tinted or mirror lenses;
- decorations and logos as geometry;
- spring-hinge mechanics.

## 1.6 Left to other items

- How each reference is measured, and the tiers: item 7.
- Whether the groove, the nose pads and the temples' hidden sides can be seen: item 4.
- How the look is checked: item 9.
- The scale rule and what is reported without a reference: item 3.
