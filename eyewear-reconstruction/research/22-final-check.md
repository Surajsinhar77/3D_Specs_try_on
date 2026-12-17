# 22. Final check (part 10): output list, minimum input, data check, small test (plan, before any build)

Written 2026-12-17 after the clock read 12:43:07. Owner's word: "yes continue don't make any mistake, recall everything".
Order as the playbook: output list -> minimum input -> data check -> fixed rules -> run. Status: PLAN; nothing built.
The agreed wording (docs/06-SCALE-LESSONS.md E, item 10): "put all parts together into one spec and check the weight
against the seller's weight."
Scope, from the root-cause note (docs/05-ROOT-CAUSE-OF-FAILURE.md 2 point 7): "The 3D model is the output. Wrong: the
output is the list of numbers and labels per spec; 3D is drawn from it." So this part assembles records and checks
them; it does NOT build a GLB (the goal's GLB, docs/00-GOAL.md, is drawn from these records later, on the owner's word).
Before writing, each planned value was checked against the mistake rules (mistake 44): exact names; no mm from photo
pixels; "can" only after a test; nothing derived for one part from another part's number; priors only for their own
material; no "seen" claim without a record.

## 1. Output list (per frame)

1. spec: the 9 part records assembled into ONE record, every value and label COPIED from its part file (never
   recomputed, never relabelled): lens, front, hinge, temple (arm), temple tip, nose pads, depth and curve, look, small
   details.
2. consistency: the results of the cross-part checks for this frame (same frame and product id in all 9 files;
   references equal their source: the existing tests X01-X03, T02, P02, N02, D03, G05), passed / failed.
3. label_summary: how many values carry each label (SELLER, LENS ANCHOR / PHOTO SHAPE placed by LENS ANCHOR,
   PHOTO-DERIVED / PHOTO-BASED ESTIMATE, GUESS, NOT MEASURABLE, BY EYE, RENDER CHOICE, ...), so a reader sees how much
   of each frame is data and how much is guessed.
4. weight_check (a CHECK of the assembled guesses, not a measurement): seller weight; predicted weight with its range;
   result "inside range" / "outside range" / "not checkable" with the reason; frames off by more than 20 % flagged for
   review.
5. pending: every part's pending items for this frame, gathered (nothing dropped).

## 2. Minimum input

The 9 accepted part files (results/12-lens ... results/21-small-details), sizes.json (seller weight and material), the
saved seller pages (how the weight is defined), and sourced densities.

## 3. Data check (done 2026-12-17; scripts/22-final-check/data_check.py -> results/22-final-check/data_check.json;
weight_definition.py -> weight_definition.json)

- The 9 part files: 29 records each. What carries mm (counted by script): lens sizes SELLER; front outline / width /
  height LENS ANCHOR; front depth GUESS 5.0 (29); hinge pivot x SELLER SEPARATION 8 / GUESS 21, y and z GUESS 29;
  temple length SELLER, temple height GUESS 22 / PHOTO-BASED ESTIMATE 7 (8.8 mm GUESS includes the far-temple strip);
  tip single-arm height GUESS 22 / PHOTO-DERIVED ESTIMATE 7 (corrected, strip removed: 16-temple-tip.md 14-15), tip
  side-to-side thickness ACETATE SHEET PRIOR 4.0 on 17 (acetate only); nose pad setback and angles NOT MEASURABLE;
  depth and curve: five values NOT MEASURABLE; look and small details: no mm.
- Seller weight listed on 29 of 29: acetate 15-33 g, "Plastic" 10-23 g, "Acetate, Metal" 16 g (Jasmine).
  Frames by shop and material: EyeBuyDirect Acetate 15, Plastic 5, Acetate+Metal 1; Zenni Plastic 6, Acetate 2.
- Weight definition: all 21 saved EyeBuyDirect pages carry, in the page code, "All EBD frame weights displayed are
  without the lenses" (weight_definition.json; a first pattern matched an FAQ sentence "we do not offer frames without
  lenses" and was tightened before counting). Zenni: not stated on any of the 8 pages (search 2026-12-17 found no Zenni
  statement either). So Zenni weights may or may not include the demo lenses.
- Density (search 2026-12-17): cellulose acetate 1.27-1.34 g/cm3 (Dutch plastics identification database) and
  1.25-1.35 (CAMEO, MFA Boston); TR-90 about 1.10-1.15 (retailer pages only, no datasheet value read). The shops'
  "Plastic" does not say which plastic, so no density can be assigned to it (mistake 44: priors only for their own
  material).
- Earlier weight use: the tip part already used the seller weight in a sensitivity test of the temple thickness
  (16-temple-tip.md 14 rule 6: implied front thickness 3-8 mm, metal 1.5 / 2.25 / 3.0 g assumed). Not repeated here.
- Existing cross-part tests (run_all.py --list): X01-X03 (lens-front), T02 (temple root = hinge pivot), P02 (tip =
  temple references), N02 (nose = front references), D03 (depth = front), G05 (details marks vs hinge). Missing: one
  check that all 9 files hold the same 29 frames with the same product ids.

## 4. Small test before any "can" (scripts/22-final-check/exp_weight.py -> exp/exp_weight.json; rules in its docstring,
fixed before the run)

T1 weight from the assembled records vs the seller weight, on EyeBuyDirect "Acetate" frames only (weight known to
exclude lenses; density sourced): mass = 1.30 g/cm3 x [ (front outer outline area - both lens openings) x front depth
5.0 GUESS + 2 x seller temple length x single-arm height x 4.0 mm ACETATE PRIOR ] + metal 2.25 g (the tip part's assumed
range 1.5-3.0 g). No fitted parameter. Baseline: the set's median seller weight. PASS: smaller mean absolute error than
the baseline AND Spearman >= 0.5.
- Checked on 3 frames by hand BEFORE the run (mistake 45 i): lens uv spans 0-1; Aura outer area 4386 mm2 = 71 % of its
  134.8 x 46 mm box, lens 81 % of 50 x 41; temple 2 x 140 x 6.24 x 4 = 6989 mm3; 1.30 x 12.22 + 2.25 = 18.1 g.
- AMENDMENT before the full run: the first example used the temple part's temple_height (8.8 mm GUESS, which includes
  the far-temple strip); changed to the tip part's corrected single-arm height (the physically right size); metal
  2.25 g added (the tip part's own assumption). Written in the script docstring.
- Result (n = 15): mean absolute error 2.17 g vs baseline 3.40 g (median 20 g); Spearman 0.838; mean signed error
  -0.94 g. PASS. [CORRECTED 2026-12-17, section 7 point 1: "the pre-set exploratory criterion was met on 15 frames";
  107 of 180 assumption combinations meet it too, so it validates no dimension.]
- Counter test (exp_weight_counter.py, written AFTER the run, a diagnostic): front area replaced by the set median ->
  3.41 g (= the baseline): the agreement comes from the per-frame front shape placed in mm by the lens anchor, not
  from the constants. Metal 0 -> 3.25 g, 3.18 g too light on average: some mass is not modelled (metal and / or a
  thicker front; the two cannot be separated here).
- [CORRECTED 2026-12-17, section 7 point 3: cause UNDETERMINED; the next words are kept for the record]
  Over 20 %: Morla only (seller 33 g, predicted 23.9 g, -27.6 %). Likely cause (a HYPOTHESIS, not tested, mistake 42):
  a front thicker than the 5.0 mm GUESS; the seller page calls it "chunky black acetate". Next largest: Botanist +18 %,
  Romy -15.5 %, Pacific -13.2 %.
- Limits: 15 frames, one shop, no held-out set (no other frame has built parts); the 4.0 mm thickness default was set
  in the tip part from a source (Mazzucchelli) after a test that also looked at seller weights, so a mild circularity
  cannot be excluded; a PASS here means "the assembled sizes are not contradicted by the seller weight", NOT "the sizes
  are measured".

## 5. What this part can and cannot give (honest scope)

- [WITHDRAWN 2026-12-17, section 7 points 1-2: a review-only diagnostic, not a check of sizes; see 8]
  CAN (tested): a weight check for EyeBuyDirect acetate frames (15), with a predicted range and a review flag.
- CANNOT now: a weight check for Zenni (weight definition not stated; "Plastic" kind unknown), EyeBuyDirect "Plastic"
  (5: kind unknown, no density), Jasmine (metal mass unknown). These get "not checkable" with the reason.
- The weight check does not correct any size (it would be deriving a part's number from another, and the depth vs
  metal split is not decidable): a mismatch is a review flag only.
- No GLB here (docs/05 2 point 7).

## 6. Proposed rules (to fix with the owner before the build)

1. The assembled spec copies every value and label exactly from the 9 accepted files; a test recomputes nothing but
   checks equality with the sources.
2. A new cross test: all 9 files hold the same 29 frames with the same product ids (the one missing check).
3. label_summary counted by script from the copied labels (first word of the source, as the parts write them).
4. weight_check only where the weight definition and the density are both known (EyeBuyDirect acetate); range from
   density 1.27-1.34 and metal 1.5-3.0 g; "outside range" and |error| > 20 % flagged for review, never "fixed".
5. pending lists gathered from every part file's header and records.
6. Tests in tests/test_final.py (id letter checked unused first); no names or hand lists in code; snapshot only with
   the owner's word.

## 7. Review 1 (owner's paste, 2026-12-17) checked point by point (written after the clock read 13:03:11)

Checks by script: scripts/22-final-check/review1_checks.py -> results/22-final-check/review1_checks.json (C1-C5).
Searches 2026-12-17 (summaries; pages not opened unless said).

0. "Mass formula dimensionally consistent; acetate density supported": CONFIRMED. mm2 x mm and mm x mm x mm = mm3;
   / 1000 = cm3; x g/cm3 = g. Density found again: AZoM 1.28, MakeItFrom 1.3, Thermo Fisher listing 1.31, Sigma listing
   1.3 g/mL, CAMEO 1.25-1.35, Dutch plastics tool 1.27-1.34. The review's PubChem and Mazzucchelli links: no density
   value seen in my searches (not checked further; my range stands on the sources above).
1. "Rename the outcome; a good total can come from errors that cancel": CORRECT, and the sweep shows it is not only
   possible but the case (C2): of 180 combinations of the guessed inputs (front depth 3-7 mm, temple thickness 3-5 mm,
   metal 0-3 g, density 1.27-1.34), 107 (59 %) meet the same criterion; the best is depth 7 mm with a 3 mm temple
   (MAE 1.84 g); the T1 setting ranks 26th. The weight therefore CANNOT tell a 5 mm front from a 7 mm one. New wording:
   "the pre-set exploratory criterion was met on 15 frames"; it does NOT validate any dimension. Section 4 "PASS" and
   section 5 "CAN (tested)" are corrected below.
2. "'Range' is a partial sensitivity interval; only 5 of 15 seller weights inside": CORRECT (C1: Aura, Finn, Gaston,
   Surrey, Tower inside). The values vary density and metal only, sizes fixed. Renamed "partial interval (density and
   metal only)"; no frame is called physically inconsistent for being outside it.
3. "Keep Morla's cause undetermined": CORRECT. My "Likely cause" wording was stronger than the evidence (mistake 42):
   front depth, temple size, density, hardware mass or the seller weight could each explain -27.6 %; the weight check
   cannot separate them (C2). Now: "cause undetermined"; the seller's word "chunky" is recorded as a note, not a cause.
4. "Label summary by first word is brittle; use an explicit map; define what is counted": CORRECT (C4): the first words
   are 36 different strings, including "no", "=", "root", "bend" and file names. Corrected: an explicit label map in a
   dated data file (each part's labels -> one class), unmapped labels counted separately as "unmapped"; the count unit
   = one value/unit/source field (a shape outline counts once, not per point).
5. "A file existing is not 'accepted'; join on a stable identity; check one-to-one": CORRECT.
   - Status (C5, from the notes): lens done (re-locked 2026-12-15); front COMPLETE; hinge, temple, tip, nose pads
     ACCEPTED AS PROVISIONAL; depth and curve, look, small details SAVED at the owner's word. My plan said "the 9 accepted
     part files": wrong for 4 parts. Each part's status goes into the record with its quoted source line.
   - Identity (C3): only lens, look and details carry product_id; the other 6 files carry only the display name
     (spec). Today the 29 names are unique and identical in all 9 files and (shop, product_id) is unique in sizes.json,
     but that is luck, not a rule. Corrected: the join key is (shop, product_id), taken from sizes.json by the record's
     name, and the test checks uniqueness and one-to-one coverage in every file.
6. Not in the review, found here: only 6 of 9 files hold open items as fields (lens known_problem, front known_limits,
   nose backlog per record; depth, look, details a header "pending"); hinge, temple and tip keep theirs only as prose in
   the research notes. So "pending gathered from every part file" was not possible from the files alone. Corrected:
   for those 3 parts the record carries a pointer to the note section (14-hinge.md 11, 15-temple.md 12, 16-temple-tip.md
   19), never a retyped list.
7. "Then a GLB prototype from the assembled record, guesses still marked": AGREED as the next step after part 10, on
   the owner's word (docs/00-GOAL.md: the GLB is the try-on input).

Same mistakes repeated (fixed here first): "PASS" / "CAN" from a test that could not decide what it seemed to decide
(mistakes 40 and 45: the constant-answer baseline was beaten, but the assumption sweep was never run); a cause written
as "likely" (42); "accepted" for provisional parts (a label stronger than its source, 40).

## 8. Corrected output (replaces section 1 and section 5; nothing built)

An R&D evidence ledger, one record per frame (proposed file results/22-final-check/final-29.json):
- identity: shop, product_id (from sizes.json), display name; one-to-one with every part file (checked).
- parts: the 9 source records copied unchanged, each with its part status and the quoted source line of that status
  (dated data file part-status.json).
- consistency: per frame, pass / fail of: identity one-to-one in all 9 files (new) and the existing cross tests X01-X03,
  T02, P02, N02, D03, G05.
- label_summary: counts per label class from an explicit dated map (label-map.json); "unmapped" counted apart; unit =
  one value/unit/source field.
- weight_diagnostic (review only, never used to change a size): seller weight; prediction with its assumptions written
  (depth 5.0 GUESS, temple 4.0 mm prior, single-arm height, density 1.30, metal 2.25 g); residual (g and %); partial
  interval (density and metal only) and whether the seller weight is inside it; flag "review" if |residual| > 20 %,
  cause "undetermined". Not checkable (14) with the reason. Header: the criterion met on 15 frames (MAE 2.17 vs 3.40 g,
  Spearman 0.84) AND the sweep result (107 of 180 combinations also meet it: dimensions not validated).
- pending: copied from the part fields where they exist (6 parts); for hinge, temple, tip a pointer to the note
  section.
Not in the output: no new or changed size; no GLB (next step, on the owner's word).

## 9. Build v1 (owner's "yes continue" to section 8; written after the clock read 13:56:39)

Every number below is counted by scripts/22-final-check/final_counts.py -> results/22-final-check/final_counts.json.

Step 1, data files (dated):
- label-map.json: written from label_inventory.py (118 distinct label heads, 4150 value/source fields) after reading
  the full text of the unclear heads. map_check.py: 3 fields unmapped at first ("ESTIMATE ..." x2 = the lens part's
  mirrored-shape repairs; "no seller word; observation unclear" = a finish with neither source); 3 rules added as a
  dated amendment in the map; 0 unmapped now.
- part-status.json: each part's status with its quoted heading or status line and file:line, every quote checked at
  its line. Finding: the first line of 16-temple-tip.md still says "BUILT v4 ... Waiting for the owner's acceptance"
  (stale; section 19 records the PROVISIONAL acceptance); not edited here, written in part-status.json.
Step 2, build: scripts/22-final-check/build_final.py -> results/22-final-check/final-29.json (schema final-v1).
- identity one-to-one in all 9 files: 29 of 29; cross-part tests (X01-X03, T02, P02, N02, D03, G05): pass on 29 of 29.
- labels over all frames: GUESS OR PRIOR 927, DERIVED OR COPIED 725, NOT MEASURABLE 549, BY EYE 523, SELLER 508,
  PHOTO ESTIMATE 309, SELLER-ANCHORED 292, AUTOMATIC RULE 201, ABSENCE NOTE 87, CANDIDATE 29; per frame 143 fields
  (146 on one frame: the adjustable-pad frame's pad positions); GUESS OR PRIOR 21-36 per frame; SELLER 17-19.
- weight diagnostic: checked 15 (EyeBuyDirect acetate), not checkable 14: Zenni 8 (weight definition not stated; 6 of
  them also "Plastic"), EyeBuyDirect "Plastic" 5 (kind not stated, no density), Jasmine 1 (metal mass unknown).
  Residuals -27.6 % to +18.0 %; review flag 1 (Morla, cause undetermined); seller weight inside the partial interval 5
  (Aura, Finn, Gaston, Surrey, Tower).
Defects found while building, fixed before any save:
- The cross-part results were first read from the newest ACCEPTED test report; every test run writes a new report,
  so the ledger changed after each run (not repeatable). Now the build calls the same test functions (dated amendment
  in build_final.py; Q07 history).
- Q02 / Q03 read the part files from fixed paths, so a changed part copy could not reach them (the D03 / G05 lesson):
  they now follow each part test's path option.
- The not-checkable reason was one mixed sentence ("no sourced density (or metal mass unknown)") for plastic and metal
  frames alike: now one exact reason per material.
- label_inventory.py ended with a console print error on the square sign (its file was written first): print fixed.
Step 3, tests: tests/test_final.py Q01-Q09 (letter Q checked unused first), registered in run_all.py (--final),
cases.json entries. 96 of 96 pass (S01-S09: earlier parts unchanged).
Planted errors (scripts/22-final-check/scenarios_final.py): extra verdict field -> Q01; a copied part value changed ->
Q02; identity count edited -> Q03; hinge status upgraded -> Q04; label count edited -> Q05; review flag removed with a
cause written -> Q06; stored cross result falsified -> Q07; hinge pending pointer removed -> Q08: 8 of 8 caught. Q09
scans code (not plantable through a data copy).
Dependency and repeatability (scripts/22-final-check/check_deps.py -> results/22-final-check/evidence/check_deps.json,
rules in its docstring): R1 the 8 scripts run again in order: all outputs byte-identical, all exit 0; R2 input hashes
recorded; R3 a front copy with one depth changed (5.0 -> 6.0) via --front fails Q02 (and D03, Q07); R4 96 of 96.
final-29.json is byte-identical after a full test run in between (459027a4...).
Not done (waits for the owner's word): the evidence register and the accepted snapshot for part 10.
Next after part 10 (owner's word): the GLB prototype drawn from final-29.json, guessed and provisional fields still
marked.

## 10. Evidence register and save (register written BEFORE the save, after the clock read 13:59:21)

Owner (2026-12-17): "yes" to: write each point with its reason and evidence, then save (as parts 8 and 9).

How to use this section: before changing any value of part 10, find its line (FC-F1 to FC-F20), read the reason and
evidence, re-run the named check, and meet the "Challenge". A change without that is not allowed; a change with it is
a dated amendment here, and a new snapshot needs the owner's word. "3M+" says what holds when the catalogue grows.
Every number is from results/22-final-check/final_counts.json (final_counts.py) unless another file is named.

### 10a. Checks before saving
- Dependency and repeatability: section 9 (check_deps.json all_pass: R1 8 scripts byte-identical, exit 0; R3 a front
  copy with a changed depth fails Q02; R4 96 of 96). final-29.json 459027a4..., byte-identical after a full test run.
- Planted errors: 8 of 8 caught (section 9).

### 10b. Evidence register: every line of the part 10 output with its reason and evidence

FC-F1. identity = (shop, product_id, name); 29 of 29 one-to-one in all 9 part files.
- Reason: 6 part files carry only the display name; a join on names is luck, not a rule (review 1 point 5).
- Evidence: review1_checks.json C3 (only lens, look, details carry product_id; (shop, product_id) unique in sizes.json).
- Check: Q01, Q03 (Q03 follows the part tests' path options).
- Challenge: cannot be loosened; at 3M+ a part file without product_id should gain it (pending: the 6 files).
- 3M+: the key is general; names will collide at scale, ids will not.

FC-F2. parts = the 9 part records copied UNCHANGED.
- Reason: an evidence ledger copies; recomputing or relabelling would create a second truth that can drift.
- Evidence: owner's review 1 ("copy the nine source records without changing them"); Q02 exact equality.
- Check: Q02; R3 proves a changed part is caught.
- Challenge: none; a part changes only in its own part, with its own review and snapshot.

FC-F3. part_status: lens DONE, RE-LOCKED; front COMPLETE; hinge ACCEPTED AS PROVISIONAL; temple ACCEPTED AS A
PROVISIONAL PROTOTYPE; tip ACCEPTED AS PROVISIONAL; nose ACCEPTED AS PROVISIONAL; depth, look, details SAVED (owner's
word); each with its quoted line and file:line.
- Reason: a file existing is not "accepted"; a part is never called more than its note says.
- Evidence: part-status.json; review1_checks.json C5; every quote checked at its line (Q04).
- Check: Q04.
- Challenge: a status changes only with the owner's word, written first in that part's note.

FC-F4. Finding: 16-temple-tip.md line 1 still says "Status: BUILT v4 ... Waiting for the owner's acceptance"; section 19
records the PROVISIONAL acceptance (snapshot 14:36:03). The note was not edited.
- Reason: changing another part's note is not part 10's job; the stale line is written so nobody reads it as current.
- Evidence: part-status.json "finding"; grep of the note.
- Challenge: the owner's word to correct the header line.

FC-F5. consistency.identity_one_to_one: pass 29 of 29, with the record count per file.
- Check: Q03.

FC-F6. consistency.cross_part_tests: X01-X03, T02, P02, N02, D03, G05 pass on 29 of 29; the build CALLS these test
functions (no report file).
- Reason: consistency comes from the tests themselves; reading the newest report made the ledger change after every
  test run (defect found and fixed before the save, section 9).
- Check: Q07 (stored = a fresh call).
- Challenge: a new cross test joins the list with a dated amendment.

FC-F7. label_summary: classes from the explicit label-map.json; unit = one value/unit/source field (an outline counts
once). Totals: GUESS OR PRIOR 927, DERIVED OR COPIED 725, NOT MEASURABLE 549, BY EYE 523, SELLER 508, PHOTO ESTIMATE
309, SELLER-ANCHORED 292, AUTOMATIC RULE 201, ABSENCE NOTE 87, CANDIDATE 29; 0 unmapped of 4150; per frame 143 (one
frame 146), SELLER 17-19, GUESS OR PRIOR 21-36.
- Reason: shows plainly how much of each frame is data and how much is guessed; first-word counting gave 36 strings.
- Evidence: label_inventory.json (118 heads), map_check.json (0 unmapped after the 3-rule amendment), review 1 point 4.
- Check: Q05 (recount).
- Challenge: a new label gets a dated rule in label-map.json; "unmapped" is counted, never guessed.
- 3M+: the map is general (rules on label heads); a new part's labels must be mapped before its frames enter.

FC-F8. weight_diagnostic set: checkable only if the seller states the weight WITHOUT lenses AND the material is exactly
"Acetate": 15 frames (EyeBuyDirect).
- Reason: lens mass and plastic density must be known, or the comparison means nothing.
- Evidence: weight_definition.json: 21 of 21 EyeBuyDirect pages carry "All EBD frame weights displayed are without the
  lenses" (page code); Zenni 0 of 8 state it. Acetate density 1.25-1.35 g/cm3 (CAMEO; Dutch plastics tool 1.27-1.34;
  AZoM 1.28; MakeItFrom 1.3; Thermo Fisher listing 1.31; searches 2026-12-17).
- Check: Q06.
- Challenge: a seller statement for Zenni; a stated plastic kind with a sourced density.

FC-F9. weight prediction: 1.30 g/cm3 x [ (front outer outline area - both lens openings) x 5.0 mm GUESS + 2 x seller
temple length x single-arm height x 4.0 mm ACETATE SHEET PRIOR ] + 2.25 g metal ASSUMED; written per frame.
- Reason: the plainest physics on the assembled sizes; no fitted parameter.
- Evidence: exp_weight.py docstring (rules fixed before the run; amendment before the full run: single-arm height, not
  the 8.8 mm temple height that includes the far-temple strip; metal = the tip part's own assumption 1.5-3.0 g).
- Check: Q06 (numbers = T1).
- Challenge: a measured front depth or temple size changes the inputs in their own parts first.

FC-F10. weight criterion: "the pre-set exploratory criterion was met on 15 frames; it validates NO dimension": MAE
2.17 g vs 3.40 g (constant median 20 g), Spearman 0.838; 107 of 180 combinations of the guessed inputs also meet it.
- Reason: errors in depth, thickness and metal can cancel; the weight cannot tell a 5 mm front from a 7 mm one.
- Evidence: exp_weight.json; exp_weight_counter.json (front area set to the median -> 3.41 g = baseline: the agreement
  comes from the per-frame front shape); review1_checks.json C2; owner's review 1 points 1-2.
- Check: Q06 (header text).
- Challenge: a method that separates depth, thickness and metal (not available now).

FC-F11. residual and flag: residuals -27.6 % to +18.0 %; flag "review" only above 20 %: 1 frame (Morla, -27.6 %), cause
"undetermined".
- Reason: front depth, temple size, density, hardware mass or the seller weight could each explain it (mistake 42).
- Evidence: final_counts.json; review 1 point 3. The seller's word "chunky" is a note, not a cause.
- Check: Q06.
- Challenge: independent evidence for one cause (e.g. a measured front thickness).

FC-F12. partial interval: density 1.27-1.34 and metal 1.5-3.0 g only, sizes fixed; seller weight inside it on 5 of 15
(Aura, Finn, Gaston, Surrey, Tower); outside is NOT "physically inconsistent".
- Evidence: review1_checks.json C1; review 1 point 2.
- Check: Q06.

FC-F13. not checkable 14, one exact reason each: Zenni 8 (weight definition not stated; 6 also "Plastic" kind not
stated); EyeBuyDirect "Plastic" 5 (kind not stated, no sourced density); Jasmine 1 ("Acetate, Metal": metal mass
unknown).
- Reason: written so a later reader does not take "no check" for "passed".
- Evidence: final_counts.json not_checkable_reasons; weight_definition.json; data_check.json materials.
- Check: Q06 (a reason must exist).

FC-F14. pending: copied where the part file holds it (lens known_problem, front known_limits, nose photo_look.backlog,
header "pending" of depth, look, details); hinge, temple, tip: a pointer to their note section.
- Reason: those 3 files have no pending field; a retyped list would drift from the note.
- Evidence: grep of the 9 files (section 7 point 6); part-status.json pending_pointers.
- Check: Q08.
- Challenge: when a part file gains a pending field, it replaces the pointer.

FC-F15. No size is created or changed by part 10; the weight is never used to adjust a part.
- Reason: deriving a part's number from another part's number is forbidden (mistake 44); depth vs metal is not
  separable here.
- Check: Q02 (parts unchanged), Q06.

FC-F16. No GLB in part 10.
- Reason: docs/05 2 point 7: the output is the list of numbers and labels; 3D is drawn from it.
- Next: the GLB prototype from final-29.json, guesses still marked, on the owner's word.

FC-F17. No product names or ids in the part 10 code; data files hold every case decision.
- Check: Q09.

FC-F18. Repeatability: the 8 part-10 scripts give byte-identical outputs; the ledger does not depend on files that every
run rewrites.
- Evidence: check_deps.json R1; section 9 defect fixed.

FC-F19. 3M+ notes: the ledger's rules are general (identity key, copy, label map, status data, weight set by stated
definition and sourced density); what does not scale is every by-eye input of the parts (look, small details) and the
display-name-only part files (FC-F1).

FC-F20. Pending (not dropped): product_id in the 6 part files without it; a structured pending field in hinge, temple and
tip; a Zenni weight definition; plastic kinds and densities; a method to separate front depth, temple size and metal;
the stale tip header line (FC-F4); the GLB prototype.

### 10c. Saved (written after the clock read 14:00:54)

- Saved: tests/snapshots/accepted.json, time written by run_all.py --accept: 2026-12-17 14:00:27.
- Before the save: 96 of 97, the only failure the new S10 ("no accepted final snapshot"), as expected. The "before" copy
  (results/22-final-check/evidence/accepted-before-part10.json, SHA-256 5e9e1b11...) is exactly part 9's saved file.
- Section by section (scripts/20-look/compare_snapshot.py with its output-path argument ->
  results/22-final-check/evidence/snapshot_compare.json): lens, front, hinge, temple, tip, nose, depth, look, details
  EQUAL; final NEW (29). Parts 8's and 9's comparison files checked unchanged (9cd2028f..., 9e556f0b...).
- New test S10 (tests/test_cross.py; cases.json S10): identity, part status, consistency results, label summary, weight
  diagnostic and pending must stay exactly equal; the copied parts are guarded by S01-S09 and Q02.
- Planted errors (scenarios_final.py, one case added): 9 of 9 caught; the new case (lens pending text changed) is caught
  by S10 alone. 97 of 97 pass after the save.
- All 10 parts of the agreed order are now built and saved. Next on the owner's word: the GLB prototype from
  final-29.json.
