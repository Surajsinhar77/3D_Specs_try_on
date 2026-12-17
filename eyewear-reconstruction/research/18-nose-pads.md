# 18. Nose pads (part 6): output list, minimum input, data check (plan, before any build)

Written 2026-12-16 after the clock read 14:53:59. Owner's word: "start nose pads". Order follows the playbook
(memory/component-rnd-playbook.md; 12-lens.md sections 8-9): output list -> minimum input -> data check shown to the
owner -> fixed rules -> run -> look at every result -> record learnings. Status: PLAN; nothing built.
Dependency: nose pads sit on the inside of the front at the bridge, so they come after the front (done) and use its
bridge outline and nose-rest point as references (never recomputed). Depth (how far pads stand back) belongs to part 7.

## 1. Output list (what the nose-pad record should say per frame)

1. pad_type: "integrated" (moulded into the front, no separate pads) or "adjustable pads on pad arms".
2. bridge_fit: the seller's fit label (EyeBuyDirect "low-nose-bridge"; Zenni "Universal Bridge Fit" / "Adjustable
   Nosepads"), as written.
3. references from the front (copied, never recomputed): bridge_outline_mm, nose_rest_point_mm,
   bridge_height_above_lens_bottom.
4. integrated: the 2D shape of the nose rest (the inner bridge contour where the nose sits), as a PHOTO SHAPE
   (0..1), scaled only by front numbers already accepted.
5. adjustable: pad size, pad position, pad-arm shape: from a sourced prior or NOT MEASURABLE (no seller gives them).
6. 3D: pad angles (frontal, splay, vertical) and how far pads stand back: NOT MEASURABLE here (no top view, no
   calibrated views); part 7 (depth and curve) may add them.

## 2. Minimum input

Seller page text and attributes (pad type, fit label); the front record (references); the photo that shows the
bridge from behind (EyeBuyDirect "inside" view; Zenni front / three-quarter views, and Zenni's extra close-up where
it exists).

## 3. Data check (done 2026-12-16; scratch probes in work/17-study, read only)

- Seller text on the 29:
  - EyeBuyDirect uses the attribute "nosepads" on 332 of 1026 products in the saved pages; none of our 21 has it.
    It uses "low-nose-bridge" on 374; only Hubris has it among ours.
    [See section 10 N-F4 for the counts by material group and why section 6 shows 249.]
  - Zenni "Feature" lines: 7 of 8 "Universal Bridge Fit"; #4444921 "Adjustable Nosepads" (its page also lists
    "Standard Nosepads / Enhanced Nosepads" as options).
- Photos (work/17-study/nose-sheet.jpg, looked at): all 21 EyeBuyDirect inside views show the nose rest moulded into
  the front (pad flares at the bridge, clearest on Mandi, Kenneth, Pacific); no metal pad arm on any. Zenni #4444921
  shows gold pad arms. The other 7 Zenni: the centre crop of the three-quarter view did not show the bridge well;
  their front views must be looked at before the type is set from photos (seller text says "Universal Bridge Fit").
- Front record: bridge_outline_mm (39 to 77 points per spec, LENS ANCHOR), nose_rest_point_mm (origin),
  bridge_height_above_lens_bottom (LENS ANCHOR); depth 5.0 mm GUESS (no top view).
- Zenni front views looked at (bridge crop, same day): the 7 "Universal Bridge Fit" frames have a moulded bridge with
  the nose rest built in, no pad arms; #4444921 shows gold pad arms with pads.
- By photo (by eye): 28 integrated (moulded) nose rests, 1 adjustable pads on pad arms (#4444921). Seller states the
  pad type only on #4444921 (agrees); EyeBuyDirect tag absent on the 21 (consistent); fit labels say nothing about
  construction. (Corrected after review 1, section 6: an earlier line said "seller and photo agree on all 29".)

## 4. What this part can and cannot give (honest scope)

- CAN: pad type (seller + photo), fit label (seller), the 2D nose-rest shape (photo shape, mm from the front record).
- CANNOT here: pad size and position of adjustable pads (only a sourced prior, to be searched), pad angles and
  stand-off depth (need a top view; part 7). Only 1 of 29 has adjustable pads, so any adjustable-pad numbers would
  rest on one frame: labelled, not generalised.

## 5. Proposed rules (to fix with the owner before the run)

1. pad_type from the seller first (EyeBuyDirect "nosepads" attribute; Zenni Feature "Adjustable Nosepads"); the
   photo must agree, else "conflict" is written and the frame is flagged, never silently decided.
2. No per-frame names or hand lists in code (tests like T08/P06).
3. References from the front copied exactly (a test like P02).
4. Every value with a label from the agreed vocabulary (SELLER / PHOTO SHAPE / SOURCE PRIOR / GUESS / NOT MEASURABLE).
5. A new test file tests/test_nose.py; every failure found becomes a test.

## 6. Review 1 (owner's paste, 2026-12-16) checked point by point (written after the clock read 15:08:44)

1. "A missing EyeBuyDirect 'nosepads' tag is silence, not a statement": PARTLY RIGHT. Tested over all 1026 unique
   products in the saved pages: the tag is on 245 of 245 metal/titanium frames (metal frames have pad arms) and on 4
   of 559 acetate/plastic frames (the rare ones with pad arms). So the tag tracks separate pads consistently and its
   absence is real evidence; but it is not a stated pad type. Recorded as its own field ("tag absent"), never as
   "seller confirms integrated".
2. "'low-nose-bridge' and 'Universal Bridge Fit' are fit labels, not pad construction": CORRECT. Section 3 above
   wrongly said "seller and photo agree on all 29"; corrected: pad type is stated by the seller only on #4444921
   ("Adjustable Nosepads"); for the rest it comes from the photo, with the EyeBuyDirect tag absence as support.
3. "The front bridge outline is a front-view contour, not the nose-contact surface": CORRECT. The moulded pad flares
   sit behind the rim and are hidden in the front view (seen on the inside views), so no separate front trace is
   possible; the front's bridge outline is referenced with its own label, and the contact surface is NOT MEASURABLE.
4. "Do not apply the front photo's scale to the inside photo": CORRECT (different camera position).
5. "#4444921's front photo shows the projected pad positions and outlines; trace them": PARTLY WRONG. Looked at
   (4444921-eyeglasses-front-view.jpg): the pads face the nose, so from the front they show nearly edge-on as thin
   gold slivers: POSITION yes, outline/size no. The close-up (4444921d.jpg) shows the oval pad shape but oblique and
   unscaled. So: pad position = front-view projected estimate (front scale; depth and perspective uncorrected); pad
   size NOT MEASURABLE; pad shape from the close-up only as an unscaled observation.
6. "Copy front fields as references with their labels": CORRECT.
Added for scale (not in the review): pad type by eye does not scale to 3M specs. The build detects pad arms
automatically in the front photo (non-frame, non-background pieces inside the lens openings on the nose side),
checks it against the by-eye look on the 29, and tests it on the 73 study frames against the EyeBuyDirect tag.

## 7. Build v1 (owner: "yes build nose pads but review this first"; written after the clock read 15:20:11)

Code scripts/18-nose-pads/build_nose.py; output results/18-nose-pads/nose-29.json (schema nose-v1); by-eye observations
results/18-nose-pads/look-29.json (data). Tests tests/test_nose.py N01-N07: 61 of 61 with the rest. Planted errors
(scripts/18-nose-pads/scenarios_nose.py): conflict hidden -> N03; front reference changed -> N02; fit label used as pad
type -> N04; position on a moulded frame -> N05; pad size given -> N05; failed detector decides -> N07: all 6 caught,
each by its own test only. Baseline: lens, front, hinge, temple results unchanged.
Automatic pad-arm detection, tried and failed (both by looking; no third tuning, rule 25):
- v1 (inside the opening, > 3 px from the frame, grey <= 180): no piece on any frame, #4444921 included. Seen:
  the gold pads straddle the inner rim edge (x 487-540 vs the opening ending at x 501), half their pixels > 180.
  [CORRECTED 2026-12-16, section 10 N-F6: x 487-540 not reproduced; re-measure x 517-550, wholly beyond the edge.]
- v2 (band at the nose-side opening edges, coloured or mid-grey, thick pieces): found #4444921's pads (both circles on
  the pads, looked at) but also fired on 13 moulded frames (seen on Aura: frame shine near the bridge) and on Surrey
  (the whole burgundy frame counts as coloured).
- So pad type is SELLER-LED, with the by-eye look as labelled data; the detector is kept as a diagnostic only.
  At 3M+ specs the by-eye look does not scale: pending.
Result per spec:
- pad_type: 28 "integrated (moulded into the front)" (by-eye look; seller pad type not stated; EyeBuyDirect tag absent
  on the 21, consistent); 1 "adjustable pads on pad arms" (#4444921: seller states it, look agrees). 0 conflicts.
- seller fields kept apart: pad text, tag (present/absent/not applicable), fit label (Hubris "low-nose-bridge"; 7 Zenni
  "Universal Bridge Fit"; the rest "not listed").
- #4444921 pad positions, FRONT-VIEW PROJECTED ESTIMATE (front lens-anchor scale, checked equal to front-29's
  mm_per_px; depth and perspective uncorrected): right (-7.90, -13.80) mm, left (+7.91, -13.52) mm from the nose-rest
  point; symmetric within 0.3 mm, inside the 21 mm bridge gap. Pad size NOT MEASURABLE (edge-on in the front view).
- references from the front copied with their labels; the bridge outline named a front-view contour; contact
  surface, pad angles and stand-off NOT MEASURABLE (part 7 may add depth).
PENDING (not dropped): an automatic pad-arm detector that passes a hold-out (needed at scale); adjustable-pad size and
angles (only 1 frame; needs another view); the nose-contact surface.

## 8. Owner's edge-case check (2026-12-16, before acceptance), amendment 2, schema nose-v2

Written after the clock read 16:26:15. The owner asked for 4 checks before the snapshot and part 7. Each was checked
against the files and the photos, not accepted blindly.

1. Jasmine (seller material "Acetate, Metal"): CONFIRMED moulded. Looked at its inside photo again
   (data/shop-frames/eyebuydirect/ebd-jasmine-black-22401/pl7779_3.jpg, from behind): the bridge is one piece of black
   acetate with moulded flares; there are no pad arms. The metal is the gold hinge rivets and temple cores (the same as
   the 2026-12-13 "seen" note in its sizes.json). Shop data agree: EyeBuyDirect attributes acetate + metal, 'nosepads'
   tag absent (that tag is on 245 of 245 metal frames, 4 of 559 acetate/plastic). No change to the output was needed;
   the re-look is recorded in look-29.json "views_note".
2. Zenni view coverage: VALID. v1 records said only "BY EYE" and did not name the view; the views were only in
   look-29.json's header text. Correction to the owner's wording: I looked at the Zenni FRONT view only (bridge crop),
   not a three-quarter view, so the label says "front view only". Now each record carries views_looked and
   rear_of_bridge_seen (EyeBuyDirect true: inside view; Zenni false: no inside or rear photo, the back of the bridge is
   NOT confirmed), read from look-29.json "views_looked_by_shop" (data, not code).
   [CORRECTED 2026-12-16, section 10 N-F14: WRONG for #4444921, which has a close-up from behind (rear seen).]
3. manual_review tag: VALID in part. "not automatic" existed only as free text, not a countable field. Correction:
   the by-eye look is on all 29, not 28 (#4444921's look is also by eye; its pad type rests on the seller + look).
   Now photo_look has method "manual_review", automated false and a backlog line on all 29; the header
   manual_review_backlog counts 29 by-eye looks, 28 pad types resting on the by-eye look alone.
4. Schema readiness for part 7: VALID in part. v1 had one combined field pad_angles_and_standoff (NOT MEASURABLE)
   on all 29, not separate fields. Now split: pad_setback_z (unit mm; pads or moulded rest behind the front plane) and
   pad_angles (unit deg; adjustable: pad face angles; moulded: flare angle of the rest), both NOT MEASURABLE, on all 29.
5. Found by me during the check: v1 gave #4444921 (adjustable pads) the moulded reason for contact_surface
   ("moulded pad flares sit behind the rim"): wrong. Now the reason follows the pad type ("pad faces are seen nearly
   edge-on in the front view").

Result: field-by-field diff v1 -> v2 (all 29): only pad_setback_z and pad_angles added, pad_angles_and_standoff
removed, photo_look new fields, schema_note, and 1 contact_surface reason. Pad types, pad positions, seller fields and
references identical. v1 kept as results/18-nose-pads/nose-29-v1-superseded.json (SHA-256 a3238e65...).
Tests: N01 and N07 updated (history in cases.json), N08 new; 62 of 62 pass. Planted errors: 10 of 10 caught (4 new:
look marked automatic -> N08; Zenni rear view claimed -> N08; setback z given a number -> N07; moulded reason on the
adjustable frame -> N07). Baseline: lens, front, hinge, temple unchanged.

## 9. Owner's decision (2026-12-16): nose pads v2 ACCEPTED as PROVISIONAL

His words: "Everything in the Nose Pads v2 input/output record is clear and complete. Go ahead and save the accepted
Nose Pads v2 snapshot". Snapshot saved 2026-12-16 16:53:58 (time written by run_all.py --accept): tests/snapshots/
accepted.json now has a "nose" section (29 frames: pad type, its label, method, rear-seen flag, the three
NOT MEASURABLE fields, #4444921 pad positions). Lens, front, hinge, temple and tip sections checked EQUAL to the
14:36:03 snapshot. New test S06 guards it (63 of 63 pass). Pending (not dropped): automatic pad-arm detector passing a
hold-out; adjustable pad size and angles; nose-contact surface; pad setback z (part 7).

## 10. Evidence register: every fact with its reason, evidence and how to challenge it

Written after the clock read 17:04:25 on 2026-12-16, at the owner's word ("yes do all 5 fixes"; his reason: "in future
someone is going to claim incorrect ... before changing we need to understand why someone has written that").
Rule for anyone changing a line below: read its Reason and Evidence, re-run its Check, and write a dated amendment
here with the new evidence before changing code or output. Evidence pictures are INTERNAL R&D ONLY (shop photos).
Kept evidence (re-made 2026-12-16, scripts kept, not scratch):
- results/18-nose-pads/evidence/tag_count.json (scripts/18-nose-pads/tag_count.py; reads try-ON/work/pages/
  www.eyebuydirect.com/*.html with the collectors' own reader, 167 pages)
- results/18-nose-pads/evidence/sheet-ebd-inside.jpg, sheet-zenni.jpg, detector-v2.jpg, detector.json
  (scripts/18-nose-pads/evidence_sheets.py; uses build_nose.py's own detect() through an AST loader)

### 10a. Facts

N-F1. Pad type is decided seller-first, then by the by-eye look; disagreement is written as "conflict".
- Reason: both automatic detectors failed (N-F6, N-F7); the seller states pads only where they exist as an option.
- Evidence: build_nose.py amendment 1; 0 conflicts on the 29.
- Check: test N03 recomputes the rule from the seller fields and look-29.json.
- Challenge: replace only with a detector that passes a hold-out (pending), as a dated amendment.

N-F2. 28 frames are "integrated (moulded into the front)".
- Reason: the photo shows a one-piece bridge with the nose rest built in and no pad arms; seller silent.
- Evidence: the 21 EyeBuyDirect frames by their inside view (from behind), looked at FULL SIZE one by one
  (2026-12-16, after the clock read 17:33:21; correction 2): results/18-nose-pads/evidence/zoom/<product_id>-inside-
  bridge.png, 576 x 600 photo pixels each, not resized (scripts/18-nose-pads/zoom_bridges.py; list in zoom/index.json).
  On all 21 the nose rest is part of the plastic front (moulded pad flares or a plain moulded bridge); no pad arm, no
  pad and no metal at the bridge on any of them. (Effect has a second bar above the bridge; its nose rest is moulded
  too.) The earlier wording rested on sheet-ebd-inside.jpg thumbnails (mistake 41); the full-size look agrees with it.
  The 7 Zenni frames by their FRONT view only:
  sheet-zenni.jpg (moulded bridge, no pad arms; the back of the bridge is not seen, no rear photo exists for them).
- Check: look at the two sheets; N08 checks the views and rear_of_bridge_seen per frame.
- Challenge: a rear photo of a Zenni frame showing pad arms would make it a conflict, not silently change it.

N-F3. #4444921 has adjustable pads on pad arms.
- Reason: the seller states it and two photos show it.
- Evidence: Zenni Feature line "Adjustable Nosepads, Custom engraving, High Rx" (its saved page text); front view
  (gold pads beside the rim) and close-up from behind 4444921d.jpg (metal pad arms with oval gold pads):
  sheet-zenni.jpg.
- Check: N03 (rule), N08 (views: front + close-up from behind, rear_of_bridge_seen true).

N-F4. EyeBuyDirect's 'nosepads' tag follows pad arms, but its absence is not a stated pad type.
- Reason: a missing tag can mean "no pads" or "not tagged".
- Evidence: tag_count.json, 1026 unique products (4527 records with repeats, 0 attribute conflicts between
  repeats): metal-only 245 of 245 tagged; acetate/plastic-only 4 of 559; mixed metal+acetate/plastic 31 of 89; no
  material attribute 52 of 133; total 332.
  So the absence is strong support on acetate/plastic-only frames, WEAK on mixed ones (35 % of mixed frames are
  tagged). Jasmine is mixed (acetate + metal) and untagged; its moulded type rests on its inside photo (N-F15).
- Check: re-run tag_count.py.
- Correction recorded: section 3 gave "332 of 1026", section 6 "245 of 245 metal and 4 of 559 acetate/plastic"
  (= 249). Both are right; section 6 left out mixed (31) and no-material (52) frames: 245 + 4 + 31 + 52 = 332.

N-F5. Fit labels ("low-nose-bridge", "Universal Bridge Fit") are kept literal and never used as pad type.
- Reason: they describe who the frame fits, not how the pads are made.
- Evidence: review 1 point 2 (section 6); a fit label appears on moulded frames.
- Check: N04.

N-F6. Detector v1 (search inside the lens opening) found no piece on any frame.
- Reason found by looking: on #4444921 the gold pad lies OUTSIDE the opening, beside the rim.
- Evidence: detector.json: #4444921's coloured pad piece spans x 517-550 px; the right opening's nose-side edge is at
  x 501 px.
- Correction recorded: section 7 wrote "x 487-540 vs 501, straddling the edge". That was not reproduced. The
  re-measure (chroma > 15 piece) puts the pad wholly beyond the edge, and the earlier mask is not recorded. The
  conclusion is the same and stronger: v1 searched only inside the opening, so it could not find the pad.
- Check: re-run evidence_sheets.py.

N-F7. Detector v2 failed: it fires on moulded frames.
- Evidence (counted by script, detector.json): pieces on both sides on 14 of 28 moulded frames (13 black frames plus
  Surrey #23893, burgundy), at least one piece on 19 of 28; #4444921 both pads found.
  "13 moulded frames + Surrey" in section 7 = these 14.
- WHY it fires on the moulded frames: HYPOTHESIS ONLY, not tested (corrected 2026-12-16 after the clock read 17:33:21,
  mistake 42). The guess: on the black frames the kept pieces are mid-grey pixels from shine or the edge of the
  moulded nose flares; on Surrey every frame pixel is coloured (chroma > 15). This rests only on looking at the small
  detector-v2.jpg thumbnails. A test that could decide it (not run): at full size, check each piece's pixels for
  grey level and position against the frame edge.
- The failure itself does not depend on the cause: 14 of 28 moulded frames are hit on both sides, so v2 cannot tell
  pad arms from moulded bridges.
- Rule 25: no third tuning; detector kept as a diagnostic only (N07).

N-F8. Detector v2 settings: band 15 % of the opening width; coloured = Lab chroma > 15; mid-grey 90-200; piece at
least 0.03 % of the image; thickest point at least 3 px.
- Reason and evidence, setting by setting:
  - grey upper bound 200: #4444921's pad median grey is 179, and half its pixels are above 180 (seen in the build;
    code comment in build_nose.py).
  - 3 px thickness: chosen to drop thin anti-aliased rim edges. A reason only, not measured.
  - chroma 15, band 15 %, area 0.03 %: CHOSEN BY CLAUDE WITHOUT EVIDENCE.
- Since the detector failed and decides nothing, these settings change no output.

N-F9. #4444921 pad positions: right (-7.90, -13.80) mm, left (+7.91, -13.52) mm from the nose-rest point.
- Label: FRONT-VIEW PROJECTED ESTIMATE.
- Reason: the front photo shows where the pads are; mm come only from the front's lens-anchor scale (seller A + DBL
  over the photo lens-centre distance), never from photo pixels alone.
- Evidence: detector v2 piece centroids, both looked at on detector-v2.jpg (circles on the gold pads). The build
  STOPs if its scale differs from front-29's mm_per_px.
- Not corrected: depth and perspective. The pads stand behind the front plane.
- Check: N05.

N-F10. Pad size: NOT MEASURABLE.
- Reason: in the front view the pad faces are nearly edge-on; the close-up from behind is oblique and has no scale.
- Evidence: sheet-zenni.jpg.
- Check: N05.

N-F11. Contact surface, pad_setback_z (mm) and pad_angles (deg): NOT MEASURABLE.
- Reason: no top view and no calibrated view.
- The contact-surface reason follows the pad type: moulded flares sit behind the rim; adjustable pad faces are
  edge-on in the front view.
- Check: N07. Part 7 may fill pad_setback_z and pad_angles.

N-F12. Front references (bridge outline, nose-rest point, bridge height) are copied exactly with their labels; the
outline is named a FRONT-VIEW contour, not the nose-contact surface.
- Reason: review 1 points 3 and 6.
- Check: N02, N07.

N-F13. Test N05's 1.5 mm left-right symmetry limit.
- Reason: a SANITY bound CHOSEN BY CLAUDE, NOT FROM EVIDENCE (no tolerance source found or searched). Frames are
  made left-right symmetric, so a big gap means a wrong piece was picked. 1.5 mm has no reference behind it.
  (Corrected 2026-12-16 after the clock read 17:33:21: this line had said "1.5 mm is about 5 % of a 30 mm
  half-front"; that was WRONG: half of a front is about 65-70 mm, and the percentage was an invented support.)
- Measured on #4444921: 0.28 mm.
- Written in tests/test_nose.py next to the check.

N-F14. rear_of_bridge_seen is recorded per frame.
- EyeBuyDirect: true (inside view). The 7 Zenni moulded frames: false. #4444921: true (close-up from behind).
- Reason: a by-eye look counts only for the views actually looked at.
- Evidence: look-29.json views_looked_by_shop + views_looked_by_product; sizes.json view labels (of the 8 Zenni
  frames only #4444921 has a "close-up from behind").
- The build STOPs if a frame claims a rear view with no inside or from-behind photo in its sizes.json.
- Correction recorded: v2 (section 8) gave #4444921 the Zenni default "no rear photo, back not confirmed": WRONG.
  Found during fix 2; snapshot test S06 caught the change (rear_seen False -> True). The accepted snapshot is NOT
  re-saved without the owner's word.

N-F15. Jasmine (seller material "Acetate, Metal", tag absent) is moulded.
- Evidence: inside view pl7779_3.jpg: one-piece black acetate bridge with moulded flares, no pad arms; the metal is
  at the hinge rivets and temple cores. Looked at full size: evidence/zoom/22401-inside-bridge.png (moulded flares,
  no metal at the bridge).
- Because Jasmine is a mixed frame, the missing tag is only weak support (N-F4); the photo decides.

### 10b. Plans written earlier and NOT done (not dropped silently)

- P-1 (section 6): "test the detector on the 73 study frames against the EyeBuyDirect tag". NOT DONE.
  - Reason: v2 already failed on the 29 (N-F7), so a larger test could only confirm the failure.
  - Stays pending with the detector itself.
- P-2 (section 6): "#4444921 pad shape from the close-up as an unscaled observation". NOT in nose-29.json.
  - Reason: it has no measured value and the output holds only labelled values.
  - Recorded instead in look-29.json "observations_unscaled" (oval gold pads on metal pad arms; oblique, no mm).
    Part 8 (look) may use it.
- P-3 (section 3): Zenni's "Standard Nosepads / Enhanced Nosepads" options on #4444921's page. NOT USED.
  - Reason: they are purchase options for the pad, not geometry or a pad type; the frame's own Feature line already
    states "Adjustable Nosepads".
  - Kept as a page fact only.
- Section 5 rule 1 ("the photo must agree"): replaced by amendment 1 (build_nose.py docstring), because the
  automatic photo detection failed.
- Section 1 output item 4 ("2D shape of the nose rest as PHOTO SHAPE"): NOT DONE for moulded frames.
  - Reason: the moulded flares sit behind the rim and are hidden in the front view (review 1 point 3); the inside
    view has no scale.
  - Only the front-view bridge outline is referenced (N-F12).

### 10c. What changed in the output with these fixes

- #4444921 photo_look: views_looked and rear_of_bridge_seen corrected (N-F14).
- The seller tag source text on the 21 EyeBuyDirect records: now gives all 4 material groups (N-F4).
- Nothing else: pad types, pad positions and the not-measurable fields are unchanged.
- Tests: 62 of 63 pass. S06 fails only on #4444921 rear_seen False -> True, until the owner re-accepts.
- Planted errors: 10 of 10 still caught.
- Owner's word "yes" (2026-12-16): snapshot re-saved 2026-12-16 17:16:25 (time written by run_all.py --accept). Item
  by item against the 16:53:58 snapshot: lens, front, hinge, temple, tip EQUAL; nose: exactly one change,
  #4444921 rear_seen False -> True. Tests 63 of 63.
- Known defects in this section, NOT yet corrected (listed for the owner, no change without his word): N-F13 says
  "1.5 mm is about 5 % of a 30 mm half-front": WRONG, half a front is about 65-70 mm. N-F2 / N-F15 "no pad arms on
  all 21" and N-F7 "pieces sit on the shiny inner edge of the nose flares" were judged on small sheet thumbnails,
  not at full zoom (mistake 41), so N-F7's cause is a HYPOTHESIS (mistake 42).
- The 3 corrections, at the owner's "yes do the 3 corrections" (written after the clock read 17:33:21):
  1. N-F13: the wrong "30 mm half-front" support removed; 1.5 mm stated as having no reference (also in the comment
     in tests/test_nose.py; no test logic changed).
  2. N-F2 / N-F15: the 21 EyeBuyDirect bridges looked at full size (evidence/zoom/): all 21 moulded, no pad arms.
     Pad types unchanged.
  3. N-F7: the cause relabelled HYPOTHESIS ONLY, with the test that could decide it (not run).
  No output file changed (nose-29.json, look-29.json and the snapshot are untouched).
- Still judged on downscaled pictures, NOT corrected (listed, no change without the owner's word): N-F2's 7 Zenni
  front views (sheet-zenni.jpg crops); N-F3 / N-F10 #4444921 close-up (sheet-zenni.jpg); N-F9 "circles on the gold
  pads" (detector-v2.jpg thumbnail).
  -> Checked at full size after the clock read 17:44:04 (owner: "check everything"); pictures, not resized, in
  evidence/zoom/ (scripts/18-nose-pads/zoom_zenni.py). Zenni photos are only 1200 px wide, so a bridge crop is about
  336 x 250 photo pixels: that is their full size. All 3 hold:
  - N-F2: the 7 Zenni fronts (<id>-front-bridge.png): one-piece moulded bridge, no pad arms, no metal.
  - N-F3 / N-F10: 4444921-behind.png (1200 x 772): metal pad arms screwed to the frame, oval gold pads; oblique and
    unscaled, so pad size stays NOT MEASURABLE.
  - N-F9: 4444921-front-bridge.png: both detector centroids sit on the gold pads.
  No output changed. Seen on the same crops, not tested: the detector's pieces on the moulded Zenni frames sit on the
  grey shiny inner edge of the frame; this fits N-F7's hypothesis but does not decide it.

## 11. Correction: the EyeBuyDirect "inside" photo is a front-top view with the arms folded (written after the clock read 15:27:26)

Found 2026-12-17 while drawing the Bristol 3D model (research/23-glb.md 10): the photo labelled "inside (from behind,
slightly above)" at collection is a FRONT-TOP view with the arms FOLDED (evidence in results/view-label-corrections.json:
on all 21 the arm print is cut by the front's rim or the other folded arm; only this reading agrees with the
non-mirrored side photo). So this part's "the back of the bridge is seen" (rear_of_bridge_seen true) on the 21
EyeBuyDirect frames was wrong. Owner: "yes fix the issue".
- look-29.json: views_looked_by_shop.EyeBuyDirect corrected by scripts/18-nose-pads/apply_view_correction.py (old value
  kept in "amendments"): front view + folded-arm front-top view, the back of the bridge NOT seen, rear_of_bridge_seen
  false.
- The pad TYPE (integrated, moulded into the front) stays: the whole-frame side photos (results/21-small-details/
  evidence/side-full/front-half-<n>.png, full size, 2026-12-17) show no metal pad arm on any of the 21 EyeBuyDirect
  frames. The earlier evidence pictures named "inside-bridge" show the FRONT of the bridge from above.
- #4444921: its "close-up from behind" (4444921d.jpg) looked at full size again: truly from behind (open arms toward
  the camera, metal pad arms on the back of the rim, the arm print reads normally): rear_of_bridge_seen true stays.
- build_nose.py: the stop rule no longer trusts a raw view label; a label overruled in view-label-corrections.json is
  not a rear view (dated amendment in the code).
- nose-29.json rebuilt: rear_of_bridge_seen false 28, true 1. Tests: N08 passes (views = the corrected data); S06
  changed only in rear_seen (21 frames); cases.json S06 history. Re-saved 2026-12-17 15:27:21 at the owner's word; nose
  and details CHANGED, the other 8 sections EQUAL (results/21-small-details/evidence/snapshot_compare-viewfix.json).
- Register lines that relied on the rear view (section 10: the moulded look at "inside-bridge" crops) now rest on the
  side photos for the pad type; nothing else of this part used the back of the bridge.
