# 20. Look (part 8): output list, minimum input, data check, two small tests (plan, before any build)

Written 2026-12-16 after the clock read 21:43:08. Owner's word: "start look". Order as the playbook: output list ->
minimum input -> data check shown to the owner -> fixed rules -> run. Status: PLAN; nothing built.
Before writing, every planned value was checked against the mistake rules (mistake 44): exact name, no mm from
photos, "can" only after a small test, nothing derived from another part's number, priors only for their own
material, no "seen" claim without checking.
Goal text (docs/00-GOAL.md): "Material properties such as metal, plastic, transparency and reflectivity";
"Textures, colours and surface details"; success includes a realistic look. D9 target 9 / D10 (docs/11): materials
set per part, clear lenses with a soft reflection, judged by the owner's eye.
Scope: logos, rivets, screws and printed text belong to part 9 (small details), not here.

## 1. Output list (per frame, per part: front, temples incl. tips, metal parts, nose pads, lens)

1. material_class: opaque plastic | metal | clear lens.
2. metallic: 0 (plastic) or 1 (metal), from the class.
3. photo_colour_estimate (sRGB / CIELAB): the median colour of the part's pixels in the shop photo. Named an
   ESTIMATE: studio light, unknown white balance, no colour reference in the photo.
4. seller_colour_name: as written (kept beside the estimate).
5. finish: matte | glossy | not known, with its source.
6. roughness: a render setting from the finish (a GUESS value, no source; judged by the owner's eye).
7. opacity: opaque | transparent, with its source.
8. pattern: solid | patterned (wood, multi-colour); a texture for patterned parts is later (pending).
9. lens: clear, no tint (the shop photos show demo lenses; a tint is the buyer's option, not the frame).

## 2. Minimum input

Seller colour name and material (sizes.json), the shop photos (front first, side and three-quarter for the
temples), the front part's frame rule (grey <= 180, largest piece) to find frame pixels, and a dated by-eye record
for what no automatic test decides.

## 3. Data check (done 2026-12-16; scripts/20-look/data_check.py -> results/20-look/data_check.json)

- Seller material on the 29: Acetate 17, Plastic 11, "Acetate, Metal" 1 (Jasmine). Always given.
- Seller colour name: Black 22, Jet Black 1, Matte Black 4, Matte Navy 1, Burgundy 1. Finish stated by the seller
  only through the word "Matte" (5 frames).
- By-eye notes of 2026-12-13 in sizes.json ("seen"; looked at then, NOT at full zoom, so not yet trusted): opaque
  29; glossy 14, matte 10, not noted 5 (Aura, Botanist, Francisco, Mandi, Pacific: from exp_feasibility.json; an earlier
  line here said "Aura, Francisco, Mandi, Pacific + 1 to confirm", corrected 2026-12-16); patterned temples on
  Botanist (multi-colour), Emory and Hubris (wood pattern); gold metal on Jasmine (temple cores / accents) and
  #4444921 (hinges, pad arms); Spencer listed "Black", noted "charcoal / dark grey": a conflict to check.
- Earlier recommendation docs/03 item 9 (never decided by the owner): its colour step needs "the board's white and
  black squares"; shop photos have no board, and assuming one is forbidden (mistake 36d). Not usable as written.
- r21 lessons (docs/00-GOAL.md 4.1): colour from lit photos was wrong for dark gun-metal; clear lenses got a false
  grey tint. So the lens colour is never taken from a photo.

## 4. Two small tests before any "can" (scripts/20-look/exp_feasibility.py -> results/20-look/exp/; rules fixed before the run)

- T1 colour family (photo median CIELAB of the frame pixels vs the seller colour name; thresholds chosen by Claude,
  no source): 29 of 29 agree (black/grey 27, red = Burgundy, blue = Navy). PASS. Limit: coarse; charcoal and black
  are one family (Spencer), and the photo has no white reference, so the value stays an ESTIMATE.
  [CORRECTED 2026-12-16, section 7: this PASS is weak, a constant "black/grey" answer also reaches 27 of 29; on 174
  held-out frames the photo family is right on only 51 % of non-black frames: FAIL. Section 5 "CAN" for colour withdrawn.]
- T2 finish from the highlight share (frame pixels with grey > 150): glossy 14 vs matte 10 by the by-eye notes,
  AUC 0.739; the values overlap in both shops (EyeBuyDirect glossy 0.014-0.058 vs matte 0.012-0.030; Zenni glossy
  0.035-0.074 vs matte 0.029-0.036). FAIL. Seen on exp_feasibility.jpg (not tested further): the bright pixels sit
  mostly on rivets, printed text, gold parts, thin rim edges and, on Zenni, where the frame touches the photo border,
  not on the frame's sheen.

## 5. What this part can and cannot give (honest scope)

- [WITHDRAWN 2026-12-16, section 7: colour failed the held-out counter test; the next words are kept for the record]
  CAN (tested): a photo colour ESTIMATE per part in the right colour family; the material class from the seller
  (acetate / plastic = opaque plastic; metal parts where the seller says metal AND the photo shows them).
- CANNOT automatically (tested, failed): finish. Finish comes from the seller word "Matte" (5) or a by-eye record
  checked at full size; else "not known".
- Not from photos at all: the lens (clear by rule), roughness numbers (GUESS render settings), true colour (no
  colour reference).
- Patterned parts: a solid colour estimate now, a texture later (pending, not dropped).

## 6. Proposed rules (to fix with the owner before the run)

1. Material class from the seller material; a metal part only where the seller says metal and a full-size look
   shows where it is (by-eye data file, dated).
2. photo_colour_estimate per part: median CIELAB of that part's pixels (front photo for the front; side photo for
   the temples), labelled PHOTO COLOUR ESTIMATE (no white reference); seller colour name kept beside it; family
   disagreement written as a conflict, never decided silently.
3. Finish: seller "Matte" first; else the by-eye record after a full-size look (dated data file); else "not known".
   Seller and look disagreeing -> conflict written.
4. Roughness from the finish class only (GUESS values, written once in the data, not per frame by hand).
5. Lens: clear, no tint, by rule; never a photo colour.
6. Tests in tests/test_look.py like the other parts; no names or hand lists in code; every value with its source.

## 7. Review 1 (owner's paste, 2026-12-16) checked point by point, with counter tests (written after the clock read 21:54:14)

Counter tests, rules fixed before the run: scripts/20-look/exp_colour_counter.py -> results/20-look/exp/exp_colour_counter.json.
- CT1 (the 29): a constant "black/grey" answer gets 27 of 29 (0.931), exactly my pass rule; its balanced accuracy is
  0.333 vs the photo method's 1.0. My T1 rule could not fail in a useful way.
- CT2 (held-out: study-200, 174 frames with a front photo; 8 colour families from the seller names; 7 mixed names
  not scored): mask failed on 10 (6 of them light: white / cream frames, 3 black, 1 blue); on the 157 with a mask,
  accuracy 0.752 (majority "black" 0.503), balanced accuracy 0.497 (majority 0.125); on the 78 NON-BLACK frames only
  0.513. PASS RULE (>= 0.80 on non-black) FAILED. Misses: blues read as purple (6), pinks as warm, dark reds, greens,
  greys as black, champagne and teal as grey, white frames as warm / grey or mask failure.
- Looked at two misses (zenni-125118 "Red", zenni-99107624 "Green"): both are TWO-TONE frames, black on the front with
  a red / green inner layer and inner temples. So the seller colour name can describe the inner colour, not the
  visible front: the seller name is not a ground truth for surface colour, and one median colour per part is the
  wrong model for layered frames. Search 2026-12-16 (lens.com "lamination in eyeglass frame design", search
  summary): "a classic color on the front of the frame with a bright, contrasting color on the inside" is common.
  Not tested: whether the blue -> purple misses come from white balance or from my hue boundaries.
- CT3 Spencer (listed "Black", noted charcoal): the lightest of the 27 black-family frames of the 29 (L 27.8; range
  4.7-27.8). Fits "charcoal", but the black range is wide: not proof.

Verdicts:
1. "29/29 is weak; a constant black answer reaches the threshold": CORRECT (CT1). And worse than the review said: on
   held-out frames the colour family FAILS (CT2, 51 % on non-black).
2. "The colour test covers only the front": CORRECT (the script reads front photos only); temples, metal parts, pads
   and lens were never tested.
3. "Finish labels are weak; use seller wording, a verified look, or unknown": CORRECT; my plan already had this, but
   it must also say the word "Matte" in a colour name is the SELLER'S description, not a measured finish.
4. "The frame mask is a heuristic, not a material detector": CORRECT. Seen in exp_feasibility.jpg: rivets, printed
   text and gold parts fall inside it; CT2: it fails on light frames and on 4 Zenni photos where the dark piece is
   over 40 % of the image.
5. "Material, metalness, opacity, colour, finish are independent fields": CORRECT. My output item 1 mixed opacity
   into the class ("opaque plastic | clear lens"; mistake 40 again). "Acetate, Metal" is product composition; a
   visible metal part needs its own photo evidence.
6. "Colour estimate only for a checked segmented part; true colour needs a reference": CORRECT. Search 2026-12-16
   (product-photography colour guides; search summaries): colour targets / white balance references are the
   standard aid when exact colour matters; shop photos have none.
7. "Render parameters (glTF metallicFactor, roughnessFactor) go in a separate render section": CORRECT. Search
   2026-12-16 (secondary docs; the Khronos spec text not opened): metallicFactor 0 = dielectric, values between
   blend; they are inputs of the render model, not measurements.
8. "Lens clear = assumed render configuration": CORRECT in wording. The demo lens appears clear where visible; that
   says nothing about the lenses the shop sells.

Same mistakes repeated in my plan (fixed here first): a test that could not decide (the pass threshold equalled
the constant answer) used to write "CAN" (mistakes 40, 6; NEXA: test on held-out cases, say how cases were chosen);
one field mixing two properties (40); "opaque 29" and finish from by-eye notes not checked at full size (41); the
lens rule not labelled as an assumption (40).

## 8. Corrected output (replaces sections 1, 5 and 6; nothing built)

Per frame, a small evidence-labelled record; every field separate:
- seller_composition: the seller material, verbatim (e.g. "Acetate", "Acetate, Metal"). SELLER.
- seller_colour_name: verbatim. SELLER (may name an inner layer of a two-tone frame).
- seller_finish_word: "Matte" where the colour name has it, else none. SELLER DESCRIPTION, not a measured finish.
- visible_metal_parts: only where a full-size look shows them (Jasmine, #4444921 to be checked), else "not observed".
  BY EYE (dated data file).
- pattern_observed: only where a full-size look confirms it (Botanist, Emory, Hubris to be checked), else
  "not observed"; texture reconstruction pending.
- opacity_observed: from a full-size look, else "unverified".
- finish: seller-stated | photo-observed (full-size look) | unknown | conflict.
- photo_colour_estimate: NOT MEASURED (the automatic colour failed the held-out test; a per-part colour needs a
  checked segmentation, and two-tone frames need more than one colour).
- render (separate section, labelled RENDER CHOICE, not a property): base colour from the seller name family only as
  a render default, metallic 0/1 from visible_metal_parts, roughness from finish (GUESS values), lens "clear, no
  tint" as ASSUMED RENDER CONFIGURATION.
Pending (not dropped): per-part colour from photos (needs a checked segmentation and a colour reference or a
validated correction), textures for patterned and two-tone parts, automatic finish.

## 9. Build v1 (owner's "yes" to section 8; written after the clock read 22:02:16)

Step 1, full-size look: scripts/20-look/zoom_look.py -> results/20-look/evidence/zoom/<product_id>-look.png (front
wearer-right half NOT resized + side view scaled), all 29 looked at one by one. Recorded in
results/20-look/look-observed-29.json (dated data, BY EYE). Found, against the 2026-12-13 notes:
- finish observed (counted from the data): glossy 17, matte 11, unclear 1 (Aura); final finish in look-29.json: glossy
  17, matte 11, unknown 1. (A first draft of this line said "13 glossy, ..." before counting: corrected.) The 5 "not
  noted" are Botanist matte, Francisco / Mandi /
  Pacific glossy, Aura unclear (soft sheen); the 5 seller "Matte" frames all look matte (no finish conflict).
- Spencer: front and temples clearly charcoal / mid grey -> colour CONFLICT with the seller name "Black".
- Surrey: opacity unclear (colour lightens near the endpiece; may be slightly translucent; not decidable).
- patterns: Botanist temples multi-colour; Emory temples two-tone (outer dark brown wood grain, inner black) and
  fine wood-grain lines on the front; Hubris temples brown wood pattern; #125221 inner temples herringbone texture,
  same colour; #4417721 ribbed endpiece texture, same colour.
- visible metal (rivets, screws, decor are part 9): silver hinges on 20 EyeBuyDirect frames (November: none visible);
  Jasmine gold temple front section; #4444921 gold hinges and pad arms with pads; #2010621 and #125221 a small silver
  piece near the hinge; 5 Zenni frames none visible (their side photos show the outer temple only).
Step 2, build: scripts/20-look/build_look.py -> results/20-look/look-29.json (schema look-v1), render choices from
results/20-look/render-presets.json (Claude's values, NO source; the owner's eye decides).
- Amendment written in the build docstring before the run: the render base colour of the front follows the
  OBSERVED front colour (full-size look) instead of the seller name, with its source written, so a recorded
  conflict (Spencer) does not render a colour known to be wrong.
- Read after the first build: #125221's same-colour herringbone temples got the brown "patterned" placeholder:
  WRONG (my data did not say whether a pattern changes the colour). Fixed in the DATA: an explicit field
  temples_colour ("patterned" / "same as front") for the 4 frames with temple patterns; rebuilt. Surrey's unclear
  opacity is written beside its OPAQUE render setting.
Step 3, tests: tests/test_look.py K01-K07 (registered in run_all.py, --look option; cases.json entries). Defect found
on the way: the look tests were first named L01-L07, the SAME ids as the lens tests; in cases.json the duplicate
keys silently replaced the lens records, and M01/M02 did not see it. Renamed to K01-K07; new meta test M03 (unique
test ids, no duplicate keys in cases.json). Test K07 also flagged a frame name in my experiment code (CT3 picked
Spencer by name): changed to a data rule (seller says black, 2026-12-13 note says charcoal); re-run, output
byte-identical. 78 of 78 pass (earlier snapshot tests S01-S07 included: earlier parts unchanged).
Planted errors (scripts/20-look/scenarios_look.py): extra mixed field -> K01; seller colour reworded -> K02; photo
colour given -> K03; observed finish changed -> K04 (+K05); finish against the rule -> K05 (+K06); metal part
without observation -> K06: 6 of 6 caught. M03 was not proven with a planted duplicate (it reads the real
cases.json only).
Repeatability: build_look.py and zoom_look.py run again -> look-29.json and the 29 pictures byte-identical.
Not done (waits for the owner's word): the accepted snapshot for part 8. (Done 2026-12-17 at his word: section 10.)
Pending (not dropped): per-part photo colour (checked segmentation + colour reference), textures for patterned and
two-tone parts, automatic finish, Surrey's opacity.

## 10. Saved, and the evidence register (written after the clock read 2026-12-17 11:23:26)

Owner (2026-12-17): "yes with each point valid reason and evidence, it should not like in future someone can without
reason start proving wrong and make changes, so in future anyone come he need to understand the depth why anyone
written this what they did".

How to use this section: before changing any value of part 8, find its line below (K-F1 to K-F22), read the reason
and the evidence, re-run the named check, and meet the named "Challenge". A change without that is not allowed; a
change with it is written as a dated amendment here and needs the owner's word for a new snapshot. Every number below
was counted by scripts/20-look/register_counts.py -> results/20-look/evidence/register_counts.json (not typed from
memory, mistake 45).

### 10a. Checks before and after saving

- Before the save: tests 78 of 79, the only failure the new S08 ("no accepted look snapshot"), as expected.
- Saved: tests/snapshots/accepted.json, time written by run_all.py --accept: 2026-12-17 11:20:51.
- Section by section against the 2026-12-16 21:33:59 file (kept as results/20-look/evidence/accepted-before-part8.json;
  scripts/20-look/compare_snapshot.py -> results/20-look/evidence/snapshot_compare.json): lens, front, hinge, temple,
  tip, nose, depth EQUAL; look NEW (29). SHA-256 before fded7a0c..., after f5faba1a...
- New test S08 (tests/test_cross.py; cases.json entry S08): seller fields, by-eye fields, finish value and source,
  colour conflict, photo-colour status and the render choices must stay exactly equal (the look has no mm values, so
  no tolerance). The extra-field case is caught by K01, not by S08 (S08 compares named values only).
- Planted errors (scripts/20-look/scenarios_look.py, one case added for S08): 7 of 7 caught. The new case (a
  patterned temple's render silently set to the front's colour) is caught by S08 alone: no K test checks the temple
  render, so before the save this change would have passed.
- Dependency and repeat checks (scripts/20-look/check_deps.py -> results/20-look/evidence/check_deps.json; rules in
  its docstring, fixed before the run): R1 data_check.py, exp_feasibility.py, exp_colour_counter.py, zoom_look.py,
  build_look.py run again in dependency order: all 34 output files (1 + 2 + 1 + 29 + 1) byte-identical. R2 input SHA-256 recorded
  (front-29.json c7e3f057..., look-observed-29.json e7d31689..., render-presets.json ed459bc7...,
  exp_colour_counter.json ab438800...; 29 sizes.json files). R3 the STOP guard: with the colour counter test set to
  "pass" in place, build_look.py refused and look-29.json stayed untouched; the counter file was restored (hash
  equal). R4 normal run 79 of 79.
- Not proven: M03 (duplicate test ids) was never shown failing on a planted duplicate; it reads the real cases.json
  only.
- Slip in this session (recorded in mistake 45): two read-only checks were run as multi-statement `python -c`
  (mistake 43 again; nothing written).

### 10b. Evidence register: every line of the part 8 output with its reason and evidence

K-F1. Output shape: one record per frame (29), schema look-v1, every value with value / unit / source; seller,
observed, finish, colour conflict, photo colour and render kept as SEPARATE fields.
- Reason: one field = one property. My first plan mixed opacity into a material class ("opaque plastic").
- Evidence: review 1 point 5 and its verdict (section 7); mistake 45.
- Check: K01.
- Challenge: a new field only for a new property, with its own source label; never merge two properties.

K-F2. seller.composition = the seller's material word for word: Acetate 17, Plastic 11, "Acetate, Metal" 1 (Jasmine).
Labelled SELLER. It decides nothing in the render.
- Reason: it is the only material source there is. "Acetate, Metal" names the frame's composition but not WHERE the
  metal is, so metal in the render comes only from a full-size look (K-F9), never from this word.
- Evidence: data_check.json seller_material_counts; review 1 point 5.
- Check: K02 (equal to sizes.json word for word).
- Challenge: only if the seller page changes (re-collect, then K02 shows the difference).

K-F3. seller.colour_name = word for word: Black 22, Jet Black 1, Matte Black 4, Matte Navy 1, Burgundy 1. Labelled
SELLER, with the note that it may name the inner layer of a two-tone frame.
- Reason: the seller name is not a ground truth for the visible surface colour.
- Evidence: CT2 misses zenni-125118 "Red" and zenni-99107624 "Green" were looked at: black fronts with a red / green
  inner layer (section 7). Laminated two-colour frames are common (search 2026-12-16, lens.com, search summary only).
- Check: K02.
- Challenge: same as K-F2.

K-F4. seller.finish_word = "Matte" on 5 (Bristol, Firefly, Hubris, November, Suze), "none" on 24. Labelled SELLER
DESCRIPTION, not a measured finish.
- Reason: the seller states the finish only through this word in the colour name; it is a description.
- Evidence: section 3 (data check: finish stated by the seller only through the word "Matte"); register_counts.json
  seller_finish_word; review 1 point 3.
- Check: K02.
- Challenge: a seller finish field, if a shop adds one.

K-F5. observed.front_colour (BY EYE, full size, 2026-12-16): black 26, charcoal grey 1 (Spencer), navy 1, burgundy 1.
- Reason: the automatic colour failed (K-F12), so colour is recorded by eye only, from full-size pictures, in a dated
  data file (look-observed-29.json), never in code.
- Evidence: the 29 pictures results/20-look/evidence/zoom/<product_id>-look.png (zoom_look.py: front, wearer-right half,
  NOT resized; side view scaled), each looked at; mistake 41 (judge at full zoom).
- Check: K04 (equals the data file, labelled BY EYE); S08.
- Challenge: a new full-size look recorded with its date and picture, or a colour method that passes a held-out test
  better than the majority answer (rule of mistake 45).

K-F6. observed.finish: glossy 17, matte 11, unclear 1 (Aura: soft sheen, neither clearly matte nor glossy).
- Reason: finish from highlights failed, and the 2026-12-13 notes were not taken at full zoom, so they are not used.
- Evidence: exp_feasibility.json T2: highlight share, AUC 0.739, glossy and matte overlap (glossy min 0.0143 < matte
  max 0.0364), FAIL; 2026-12-13 notes had glossy 14, matte 10, not noted 5 (section 3).
- Check: K04; S08.
- Challenge: same as K-F5; an automatic finish needs a test on held-out frames with a fixed pass rule.

K-F7. observed.opacity: opaque 28, unclear 1 (Surrey: the colour lightens near the endpiece; may be slightly
translucent; not decidable from the photos).
- Reason: "opaque 29" of 2026-12-13 was not checked at full size; at full size one frame cannot be decided, so it is
  written "unclear", not forced.
- Evidence: Surrey's picture in evidence/zoom/; section 9.
- Check: K04; S08.
- Challenge: a photo against a light background or a seller statement.

K-F8. observed.pattern: Botanist temples multi-colour; Emory temples two-tone (outer dark brown wood grain, inner
black) and fine wood-grain lines on the front (same colour); Hubris temples brown wood pattern; #125221 inner temples
herringbone texture, same colour; #4417721 fine ribbed texture on the endpiece, same colour. Others "none observed".
- Reason: patterns change what a render must show; same-colour textures do not change the colour (see K-F15).
- Evidence: the pictures in evidence/zoom/; look-observed-29.json (pattern and temples_colour fields).
- Check: K04; S08.
- Challenge: a new full-size look.

K-F9. observed.visible_metal: on 23 frames. Silver hinges on 20 EyeBuyDirect frames (one seen "dark silver",
Botanist); Jasmine gold temple front section (about the first third); #4444921 gold hinges and gold pad arms with pads;
#2010621 and #125221 a small silver piece near the hinge. "none observed" on 6: November and 5 Zenni frames.
Rivets, screws and decoration are NOT here (part 9).
- Reason: a metal part in the render needs photo evidence of that part (review 1 point 5).
- Evidence: the pictures in evidence/zoom/. Limit: "none observed" means NOT SEEN, not "no metal": the Zenni side
  photos show the outer temple only, so a hinge on the inside cannot be seen (look-observed-29.json "what").
- Check: K04, K06 (metal render only for observed parts); S08.
- Challenge: a photo that shows the part; for the 5 Zenni frames an inside view.

K-F10. finish (the decided value): glossy 17, matte 11, unknown 1 (Aura). Source: seller word and photo agree 5;
photo only 23; neither clear 1. No seller-photo conflict (the 5 "Matte" frames all look matte).
- Reason: a fixed rule, written in build_look.py before the run: agree -> both; one source -> that one; disagree ->
  "conflict" (written, not decided); neither -> "unknown".
- Evidence: register_counts.json finish, finish_source, matte_word_frames_observed.
- Check: K05 (recomputes the rule); S08.
- Challenge: change only after K-F4 or K-F6 changes; the rule itself only by a dated amendment.

K-F11. colour_conflict = "conflict" on 1 frame: Spencer (seller "Black", seen charcoal grey on front and temples).
Written, not decided.
- Reason: two sources disagree; the record keeps both.
- Evidence: full-size picture of Spencer; CT3: the lightest of the 27 black-family frames (L 27.8, range 4.7 to 27.8):
  it fits "charcoal" but the black range is wide, so it is support, not proof.
- Check: K05; S08.
- Challenge: a calibrated photo or a seller correction.

K-F12. photo_colour_estimate = "not measured" (29 of 29).
- Reason: the automatic colour family failed on held-out frames; shop photos carry no colour reference; two-tone
  frames need more than one colour per part.
- Evidence: CT1: a constant "black/grey" answer gets 27 of 29 (0.931) on the 29, so the first pass rule could not
  decide (balanced accuracy 0.333 vs 1.0). CT2 (held-out, study-200, 174 frames; rule fixed before: balanced accuracy
  above the majority AND >= 80 % on non-black frames whose mask works): non-black 0.513 on 78, FAIL; mask failed on 10
  (6 light frames); with a mask: accuracy 0.752 vs majority 0.503, balanced 0.497 vs 0.125. Colour references are the
  standard aid when exact colour matters (search 2026-12-16, summaries; section 7 point 6).
- Check: K03; build_look.py STOPs if CT2 ever passes (proved by check_deps R3).
- Challenge: a checked per-part segmentation plus a colour reference or a validated correction, passing a held-out
  test better than the majority answer; then section 8 is amended first.

K-F13. render (whole section) is labelled RENDER CHOICE, from render-presets.json (my values, NO source; the owner's
eye decides, D9 target 9). Front base colour follows the OBSERVED front colour on 29 of 29 (black 0.02 on 26, charcoal
0.10, navy, burgundy).
- Reason: glTF metallic / roughness / base colour are render inputs, not measurements (review 1 point 7). The
  observed colour is used instead of the seller name (dated amendment in build_look.py, written before the run) so
  that a recorded conflict (Spencer) does not render a colour known to be wrong.
- Evidence: section 7 verdict 7 (search 2026-12-16, secondary docs); section 9 amendment.
- Check: K06; S08.
- Challenge: the owner's eye on a render (D9), or measured colour (K-F12); preset changes are written in
  render-presets.json with a date.

K-F14. render roughness by finish: matte 0.70, glossy 0.15, unclear / unknown 0.40.
- Reason: a render needs a value; these are guesses for the look, labelled as choices.
- Evidence: none beyond the label (no source); the finish class comes from K-F10.
- Check: K06; S08.
- Challenge: the owner's eye on a render; any change dated in render-presets.json.

K-F15. render temples: "same as the front" on 26; a flat placeholder colour (0.20, 0.10, 0.05) on 3 patterned frames
(Botanist, Emory, Hubris), labelled "texture pending", never presented as the pattern.
- Reason: a flat colour cannot show a pattern; the placeholder marks the gap. #125221's herringbone is the same colour,
  so its temples keep the front's colour: the first build gave it the placeholder (wrong), fixed in the DATA with the
  field temples_colour (section 9).
- Evidence: look-observed-29.json temples_colour (patterned 3, same as front 1).
- Check: S08 (the planted temple change is caught by S08 alone).
- Challenge: a texture made from the photos and checked by the owner's eye.

K-F16. render alpha_mode OPAQUE on 29; Surrey carries the note "observed opacity: unclear; rendered opaque by choice".
- Reason: opaque is the glTF default; the unclear observation (K-F7) is written beside the choice, not hidden.
- Evidence: register_counts.json render_alpha_not_plain.
- Check: S08.
- Challenge: K-F7 decided.

K-F17. render metal_parts: metallic 1 only for the observed metal parts (K-F9): gold 3 parts, silver 22 parts;
roughness 0.30.
- Reason: metal shows only where a full-size look saw it.
- KNOWN FLAW (found 2026-12-17, not fixed, written so it is not mistaken for a decision): Botanist's hinge, seen "dark
  silver", is rendered with the same bright silver (0.90) as all silver parts, because the build tells only gold from
  silver. The observed fact (K-F9) is right; only the render colour loses "dark". Fix waits for the owner's word.
- Evidence: register_counts.json render_metal_words ("silver (seen dark)": 1).
- Check: K06; S08.
- Challenge: the owner's eye; a preset for dark metal.

K-F18. render lens: clear (base 1.0, transmission 1.0, roughness 0.05, ior 1.5), labelled ASSUMED RENDER CONFIGURATION
(a clear demo lens, not the lenses the shop sells); transmission and ior need the glTF extensions
KHR_materials_transmission / KHR_materials_ior.
- Reason: lens colour is never taken from a photo.
- Evidence: r21 lessons (docs/00-GOAL.md 4.1): clear lenses got a false grey tint from photos; review 1 point 8.
- Check: K06; S08.
- Challenge: a lens choice by the customer in try-on (a later product decision), not a photo.

K-F19. NOT used as input: three-quarter photos, EyeBuyDirect inside views, #4444921's photo from behind, the
2026-12-13 by-eye notes, any millimetre value or geometry from parts 1 to 7.
- Reason: the full-size look used the front (half, not resized) and the side photo only; the old notes were not at
  full zoom; the look colours parts and needs no size.
- Evidence: zoom_look.py and build_look.py (their inputs; check_deps R2). An answer of 2026-12-17 in the chat had
  listed the inside / behind views as input from the plan stage: that was wrong for the build.
- Challenge: adding an input is a dated amendment, then rebuild and re-check.

K-F20. Rivets, screws, printed text and decorative inlays are not in part 8.
- Reason: they are part 9 (small details) in the agreed order.
- Evidence: look-observed-29.json "what"; CLAUDE.md part order.

K-F21. The frame-pixel rule (grey <= 180) is used only to cut the zoom picture to the frame box; no value is taken from
those pixels. (The largest-piece version is used only in the two experiments.)
- Evidence: zoom_look.py; exp_feasibility.py; exp_colour_counter.py.

K-F22. Pending (not dropped): per-part photo colour (checked segmentation + colour reference), textures for patterned
and two-tone parts, automatic finish, Surrey's opacity, inside views for the 5 Zenni frames' hinges, the dark-silver
render preset (K-F17).
