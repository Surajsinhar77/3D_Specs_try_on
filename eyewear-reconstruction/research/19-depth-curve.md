# 19. Depth and curve (part 7): output list, minimum input, data check (plan, before any build)

Written 2026-12-16 after the clock read 17:53:38. Owner's word: "start depth and curve". Order as the playbook
(memory/component-rnd-playbook.md): output list -> minimum input -> data check shown to the owner -> fixed rules ->
run. Status: PLAN; nothing built. Working solution first, no extra machinery (owner 2026-12-16).
Dependency: depth and curve sit on the parts already built (lens, front, hinge, temple, tip, nose pads); they replace
the guesses those parts left: front depth 5.0 mm GUESS, "flat, no tilt" GUESS (front-29), hinge z = 5 mm GUESS
(hinge-29), temple straight back and side tilt GUESS (temple-29), pad_setback_z and pad_angles NOT MEASURABLE
(nose-29).

## 1. Output list (per frame)

1. pantoscopic_angle (deg): tilt of the front against the temple, seen from the side.
2. front_depth_total (mm): front-to-back size of the whole front in the side view (rim thickness + how far the
   front curves back; one side photo cannot split the two).
3. rim_thickness (mm): front-to-back thickness of the rim material.
4. face_form_angle (deg): how much the front wraps round the face (seen from above).
5. front_base_curve: the front's curvature (base 4, 6, ...).
6. Derived for earlier parts (copied, labelled): hinge z, pad_setback_z, temple pose.
7. Not in scope here: temple spread and inward curve (no top view; stay NOT MEASURABLE).

## 2. Minimum input

front-29 (outline, references), hinge-29, temple-29 and bend_iso.json (the side-view traces and the side scale
L / arm path px, as the temple and tip parts used), the side photos, and sourced typical values where no photo can
give a number.

## 3. Data check (done 2026-12-16; scripts/19-depth-curve/data_check.py -> results/19-depth-curve/data_check.json)

- Seller text on the 29: no word about curve, tilt, wrap, base or depth on any page. The only hit is a customer
  review on November ("I wish the curve for the ear set back a little farther"): not a size.
- Views: Zenni 8 true side views; EyeBuyDirect 20 angled side views and 1 unclear (bend_iso.json 'view'). No top
  view on any frame.
- Looked at (Zenni #125221 side photo; sheet_true_side.jpg): the front edge and the temple are both visible, so the
  front-to-temple angle can be measured on true side views. Risk seen: the front reaches the photo border on
  #125221, so its foremost point may be cut; depth needs a per-frame "not cut" check.
  [CORRECTED 2026-12-16, section 6: both claims failed the experiment: the angle line fits only 3 of 8; the front is
  cut on 0 of 7. Corrected output in section 7.]
- Typical values found by search (search summaries only: all 4 pages refused automatic access, HTTP 403, not
  opened; quotes NOT verified):
  - face form of dress frames about 4-5 deg, fitted values 0-10 deg, a default of about 5 deg is used when none is
    given (lens.com "wrap angle"); sport / wrap frames 12-25 deg.
  - pantoscopic tilt about 7 deg typical (AAO); patents give 8-12 deg as the standard value, 3-7 deg "normal" in
    another. Sources disagree; a photo measurement is better than any of them.
  - base curve: "the majority of frames ... shaped to a +6.00 curve" (Eyecare Business 2011) vs "most of our frames
    have 4-base" (Oakley): CONFLICT, no single prior.
  - acetate front: "a traditional acetate front is 4-5 mm" (Tura): fits the current 5 mm guess as rim thickness.

## 4. What this part can and cannot give (honest scope)

- CAN (photo, 8 Zenni true side views): pantoscopic angle (an angle is kept in a true side view, no scale needed);
  front_depth_total where the front is not cut by the photo border (side scale, PHOTO-DERIVED ESTIMATE, as the temple
  height).
- CANNOT measure: face form angle, base curve, rim thickness on its own (no top view). These get a SOURCE PRIOR or
  GUESS label; base curve has conflicting sources.
- EyeBuyDirect (angled side views): no reliable angle or scale; GUESS = the Zenni median, as the temple part did.

## 5. Proposed rules (to fix with the owner before the run)

1. Pantoscopic angle: angle between the front's back edge line and the temple's straight-part axis (from
   bend_iso.json), on true side views only; others GUESS = median of the measured.
2. front_depth_total: front strip width in px x side scale, only if the front does not touch the photo border;
   else NOT MEASURABLE; others GUESS.
3. Face form, base curve, rim thickness: SOURCE PRIOR or GUESS, labelled; never presented as measured.
4. Earlier parts' fields are not rewritten here; the new values are given as a part-7 record that the final model
   reads (earlier outputs stay as accepted).
5. Tests in tests/test_depth.py, like the other parts; no name rules or hand lists.

## 6. Review 1 (owner's paste, 2026-12-16) checked point by point, with an experiment (written after the clock read 18:04:45)

Experiment, rules fixed before the run: scripts/19-depth-curve/exp_angle.py -> results/19-depth-curve/exp/exp_angle.json,
exp_angle.jpg (looked at).
- E1 (maths, orthographic camera turned 0-15 deg off true side): the projected front-to-temple angle changes by at
  most 0.15 deg for a turn up to 10 deg (0.33 deg at 15). Camera alignment is NOT the problem.
- E2 (the 8 Zenni true side photos): the front's back edge fitted a straight line (RMS <= 2 px) on only 3 of 8; one
  frame (#220421) has no usable temple trace. PASS RULE (>= 6 of 8) FAILED. Angles 80.1-97.7 deg; two (#2018921
  94.2, #2025621 97.7) would mean the front leans forward, not plausible. Seen on exp_angle.jpg: the fitted points
  follow the endpiece side on #125221, #2030321 and #4417721, but the cat-eye rim slant on #2025621, the far rim and lens
  edges seen through the clear lens on #2018921, and the gold pad arms on #4444921. Cause SEEN in the pictures, not
  tested further: the side silhouette's back edge is frame design + parts seen through the lens, not the front plane.
- Front cut by the photo border: 0 of 7 measured (fraction of rows at column <= 1: 0.0 on all). My plan line 3 "the
  front reaches the photo border on #125221" was WRONG (one look, not checked).

Verdicts:
1. "Rename to projected front-to-temple angle; pantoscopic tilt needs the wearer reference": CORRECT. Pantoscopic
   tilt is an as-worn angle; the frame's own angle between front and temple is a different quantity (named "angle of
   side" in BS 3521 in the search of 2026-12-16; page not opened). My plan used the wrong name (mistake 40 again).
   "Keep the projected angle as a photo-derived estimate on Zenni": NOT SUPPORTED by the experiment: it failed its
   rule (3 of 8) because the front line itself is not defined in a side silhouette. So: NOT MEASURABLE for now.
   "Do not transfer the Zenni median": agreed as a measurement; there is no measured median anyway.
2. "No mm depth from the temple scale": CORRECT, with the reason corrected. The joint-vs-screw offset is CONFIRMED but
   small (15-temple.md 10: about -1 to +2 mm on 140 mm, 1-2 %). The real reasons: (a) the front's foremost point can
   be the bridge, up to about 70 mm farther from the camera than the near temple, so the arm's scale need not hold
   there (unknown camera distance, no bound); (b) E2 shows the side silhouette also holds the far rim, lens edges and
   pad arms (profile widths 41-106 px are not one physical size). So front depth in mm: NOT MEASURABLE; a px value is
   not kept either (it is not one quantity; no use for the model).
3. "Define front depth": CORRECT. Overall front extent, rim cross-section thickness and front curve are kept as
   separate fields; the photos give none of them.
4. "Do not copy total front depth into hinge depth or pad setback": CORRECT. My plan item 6 derived local positions
   of other parts from one combined number (the mistake-39 rule again). Hinge z, pad_setback_z, pad_angles and temple
   pose keep their accepted labels.
5. "Remove base curve; the Tura 4-5 mm is material-specific": PARTLY RIGHT. "Frame base curve" IS used for frames by
   makers (Oakley's 4-base / 6-base frames, search 2026-12-16), so it is not only a lens term; but it is not
   measurable here, its sources conflict, and it overlaps face form, so it is removed from the output: CORRECT.
   Tura's 4-5 mm is a traditional ACETATE front: my plan applied it to all frames: WRONG (the same mistake the tip
   fixed in review 4, where the 4.0 mm prior went on acetate only).
6. Face form 5 deg: CORRECT that it is not a frame result; the source page was not even opened (403). Not used.

Same mistakes repeated in my plan (fixed here first): wrong name for a value (40); a millimetre claim from a photo
scale outside its plane, and "CAN measure" written before any test (36, 37, 6); a value for one part derived from
another part's number (39); a material prior applied to all materials (tip review 4); a "risk seen" from one look
that the data then disproved (41).

## 7. Corrected output for the current 29 (replaces sections 1, 4 and 5; nothing built)

- Projected front-to-temple angle: NOT MEASURABLE (E2 failed its rule; cause seen in exp_angle.jpg).
- Pantoscopic tilt: NOT MEASURABLE (as-worn quantity; unworn product photos).
- Overall front depth (mm): NOT MEASURABLE.
- Rim cross-section thickness: NOT MEASURABLE (no material prior applied as a frame value).
- Face form angle: NOT MEASURABLE.
- Base curve: removed.
- Hinge z, pad_setback_z, pad_angles, temple pose: unchanged; earlier labels kept.
- For a working model the earlier accepted guesses stay as they are (front depth 5.0 mm GUESS, "flat, no tilt"
  GUESS); part 7 adds no new number for these 29 frames.
- What would make them measurable later (pending, not dropped): a top view or calibrated views with a known scale
  in the plane of the front; then validation against physical measurements on a held-out set.

## 8. Methods list, build v1 and tests (written after the clock read 18:24:26)

Owner (2026-12-16): "why you are moving ... to next category? have everything test and build you have completed for
this depth and curve?" Answer: NO. Only one experiment had run; no other method checked, no output, no tests. Done now.

Methods, each decided by a test or by maths (scripts/19-depth-curve/exp_angle.py, exp_methods.py; rules fixed before
the run; results/19-depth-curve/exp/):
- M1 Zenni true side, front back-edge line vs temple axis (angle): TRIED, FAILED its rule (3 of 8 fits, rule 6);
  cause seen in exp_angle.jpg (design shapes, far rim, pad arms). Camera turn up to 10 deg is not the cause (E1 <= 0.15 deg).
- M2 Zenni true side, front strip width x arm scale (depth in mm): RULED OUT (review point 2 + E2 picture: the scale
  need not hold at the front's foremost point; the silhouette is not one physical size).
- M3 EyeBuyDirect angled side views (angle): RULED OUT by maths E3: the turn is not known; a 20-45 deg turn would
  change the angle by 0.3-2.9 deg; and M1 shows the front line is not defined anyway.
- M4 EyeBuyDirect inside view from behind and above (wrap): RULED OUT by maths E5: wraps 3, 5, 8, 12 deg give the same
  curve for camera heights 34.8, 20.0, 12.3, 8.1 deg; the height is not known.
- M5 front view foreshortening (wrap): RULED OUT by maths E7: a wrap under about 9 deg shortens a lens by under 1 %,
  inside the seller's whole-mm rounding (0.97 % at 8 deg; 1.52 % at 10 deg).
- M6 three-quarter views (wrap, angle): NOT TRIED. Reason: 3 unknown camera rotations; the same non-identifiability as
  M4 (stated, not computed).
- M7 seller data: TRIED (data_check.py): no curve, tilt, wrap, base or depth on any of the 29 pages.
- M8 typical values from sources: NOT USED as frame values (pages not opened, 403; review point 5-6).

Build v1: scripts/19-depth-curve/build_depth.py -> results/19-depth-curve/depth-29.json (schema depth-v1), 29 records
(8 true side, 20 angled, 1 view ambiguous, from bend_iso.json). The five fields NOT MEASURABLE, each with its own
reason; the build STOPs if exp_angle.json ever says the angle is usable (section 7 must then be revised first).
model_uses = the front's GUESSES copied exactly (front depth 5.0 mm, "flat, no tilt"). Nothing derived for hinge,
pads or temple. Read after the build: one wording of mine said "a 30-45 deg camera turn" as if measured; corrected to
"the turn is not known; if it is 20-45 deg ..." (mistake 40 again, found on reading the output) and rebuilt.
Tests tests/test_depth.py D01-D06 (cases.json entries), registered in run_all.py (--depth option): 69 of 69 pass,
S01-S06 included (earlier parts unchanged). Planted errors (scripts/19-depth-curve/scenarios_depth.py): angle given a
number -> D02; depth unit px -> D01; model reference changed -> D03; hinge z derived -> D04; side view class changed
-> D05: 5 of 5 caught, each by its own test only.
Not done (waits for the owner's word): the accepted snapshot for part 7 (run_all --accept + a snapshot test).
PENDING (not dropped): a top view or calibrated views with a known scale in the front's plane, then a held-out check.

## 9. Saved, and the evidence register (written after the clock read 21:34:11)

Owner (2026-12-16): "if everything correct check all the dependency and test case then you can save with each line
with valid reason with evidence".

### 9a. Dependency and test checks before saving (scripts/19-depth-curve/check_deps.py -> results/19-depth-curve/check_deps.json; rules fixed before the run)
- R1 repeatable: exp_angle.py, exp_methods.py and build_depth.py run again in dependency order give byte-identical
  outputs (exp_angle.json fbcf0514..., exp_angle.jpg 6db15d55..., exp_methods.json b368ebf8..., depth-29.json
  3ce0bfd2...).
- R2 dependency on the front: a copy of front-29 with one frame's depth 5.0 -> 6.0, run through run_all.py --front,
  fails D03 alone. First run FAILED this check: D03 read the front from a fixed path, so a copy could not reach it (a
  change to the real front file would still have been caught, but that was not provable). Fixed: D03 reads
  test_front.FRONT["path"]; re-run: caught.
- R3 inputs, SHA-256: front-29.json c7e3f057..., bend_iso.json 1303708b..., exp_angle.json fbcf0514...,
  exp_methods.json b368ebf8... (full values in check_deps.json).
- R4: 69 of 69 tests passed before saving, with S01-S06 passing (earlier parts unchanged). The first run's list of
  snapshot tests was empty because of a slicing bug in the check script itself (fixed; the tests had passed).
- Planted errors re-run after the D03 change: 5 of 5 caught, each by its own test only.
- Saved: tests/snapshots/accepted.json at 2026-12-16 21:33:59 (time written by run_all.py --accept). Item by item
  against the 17:16:25 snapshot: lens, front, hinge, temple, tip, nose EQUAL; depth NEW (29). New test S07 guards it;
  70 of 70 pass.

### 9b. Evidence register: every line of the part 7 output with its reason and evidence

D-F1. projected_front_to_temple_angle = NOT MEASURABLE (29 of 29).
- Reason: in a side photo the front's back edge is not the front plane; it follows design shapes, the far rim and
  lens edges seen through the clear lens, and pad arms.
- Evidence: exp_angle.json E2: back-edge line fits (RMS <= 2 px) on 3 of 8 Zenni true side views, rule (fixed before
  the run) 6 of 8; #220421 no usable temple trace; angles 80.1-97.7 deg, two above 90 (front leaning forward, not
  plausible). exp_angle.jpg (looked at): the points follow the endpiece side on #125221, #2030321 and #4417721; the
  cat-eye slant on #2025621; the far rim / lens edges on #2018921; the pad arms on #4444921. Camera alignment is not
  the cause: E1, a turn up to 10 deg changes the angle by at most 0.15 deg. Angled views: E3 (maths), the turn is not
  known; 20-45 deg would change the angle by 0.3-2.9 deg.
- Check: re-run exp_angle.py, exp_methods.py; D02.
- Challenge: a method that passes a fixed rule on the true side views and a held-out physical check; dated amendment.

D-F2. pantoscopic_tilt = NOT MEASURABLE (29 of 29).
- Reason: pantoscopic tilt is an as-worn angle tied to the wearer's head and gaze; these are unworn product photos.
  The frame's own front-to-temple angle is a different quantity (D-F1).
- Evidence: review 1 point 1 (owner's paste, citing ISO/TR 18476 and OptiCampus; pages not opened by me); search of
  2026-12-16 (summary only, page not opened): BS 3521 names the frame's angle between the front's normal and the
  temple "angle of side".
- Check: D02.

D-F3. overall_front_depth (mm) = NOT MEASURABLE (29 of 29).
- Reason: the only mm scale in a side photo comes from the arm (seller temple length / arm path px); it holds near
  the arm's plane, but the front's foremost point can be the bridge, about half a front width (about 65-70 mm)
  farther from the camera, at an unknown camera distance; and the side outline also holds the far rim, lens edges
  and pad arms, so its width is not one physical size.
- Evidence: 15-temple.md 10 (root = joint proxy; screw-to-joint offset changes l1 by about -1 to +2 mm on 140 mm:
  small, not the main reason); exp_angle.jpg; exp_angle.json front_profile_px_median 41-106 px on 7 frames (kept only
  as experiment output, not in the record).
- Check: D02. Challenge: calibrated views with a known scale in the front's plane, validated on held-out frames.

D-F4. rim_cross_section_thickness (mm) = NOT MEASURABLE (29 of 29).
- Reason: no photo shows the rim's front-to-back thickness on its own; a material value (Tura "a traditional acetate
  front is 4-5 mm", search summary, page 403) fits acetate only and is not a frame measurement.
- Evidence: review 1 point 5; 16-temple-tip.md 17-18 (the 4.0 mm prior was applied to acetate only after review 4).
- Check: D02.

D-F5. face_form_angle = NOT MEASURABLE (29 of 29).
- Reason: wrap is seen from above; no top view exists, and the other views cannot separate wrap from camera angle.
- Evidence: data_check.json (no top view on any frame); exp_methods.json E5: wraps 3, 5, 8, 12 deg give the same
  inside-view curve at camera heights 34.8, 20.0, 12.3, 8.1 deg (height unknown); E7: a wrap under about 9 deg
  shortens a lens by under 1 % (0.97 % at 8 deg), inside the seller's whole-mm rounding; three-quarter views not tried
  (3 unknown rotations, stated, not computed).
- Check: D02.

D-F6. base curve: NOT in the output.
- Reason: not measurable here, sources conflict ("most frames ... +6.00 curve" Eyecare Business 2011 vs "most of our
  frames have 4-base" Oakley; search summaries, pages 403 / not opened), and it overlaps face form. "Frame base curve"
  is a real frame term (Oakley 4-base / 6-base frames), so the reason is "not measurable", not "lens-only term".
- Check: D04 (no base-curve field allowed).

D-F7. model_uses = front depth 5.0 mm GUESS and "flat, no tilt" GUESS, copied exactly from front-29.json.
- Reason: the 3D model needs working values; part 7 found no measured replacement, so the accepted guesses stay
  (owner: working solution first).
- Evidence: front-29.json fields depth / front_curve_and_tilt (13-front.md: "GUESS (no top view)").
- Check: D03 (equal to the front record, labels kept; proven to catch a changed front, 9a R2).

D-F8. Nothing derived for other parts (hinge z, pad_setback_z, pad_angles, temple pose stay in their own files).
- Reason: a combined front number says nothing about another part's local position (review 1 point 4; mistake 39).
- Check: D04 (field whitelist; planted "hinge z derived" caught).

D-F9. side_view per frame: true side 8 (Zenni), angled 20, view ambiguous 1 (EyeBuyDirect).
- Reason: the view class decides which reason applies.
- Evidence: bend_iso.json "view" (temple part); data_check.json.
- Check: D05 (equal to bend_iso.json; planted change caught).

D-F10. Seller data has no curve, tilt, wrap, base or depth on any of the 29 pages.
- Evidence: data_check.json (only hit: a customer review on November, not a size).

D-F11. Pending (not dropped): a top view, or calibrated views with a known scale in the front's plane; then
validation against physical measurements on held-out frames before any value moves from NOT MEASURABLE.

## 10. Note on the view label (written after the clock read 15:27:26)

Experiment E5 (scripts/19-depth-curve/exp_methods.py) calls the EyeBuyDirect photo "inside view (from behind, slightly
above)". It is a front-top view with the arms folded (results/view-label-corrections.json, 2026-12-17). E5's argument
(the apparent sag of the front's top edge depends on the camera's elevation, so wrap is not decidable without it)
holds the same from in front as from behind at the same elevation: the conclusion (NOT MEASURABLE) does not change,
no value of this part changes, and S07 is unchanged (snapshot 15:27:21: depth EQUAL). Only the wording was wrong.
