# 21. Small details (part 9: logos, screws): output list, minimum input, data check, small tests (plan, before any build)

Written 2026-12-17 after the clock read 11:49:41. Owner's word: "yes go start details". Order as the playbook:
output list -> minimum input -> data check shown to the owner -> fixed rules -> run. Status: PLAN; nothing built.
Before writing, every planned value was checked against the mistake rules (mistake 44): exact name; no mm from photo
pixels (printed numbers are TEXT, read, not measured); "can" only after a small test; nothing derived from another
part's number; no "seen" claim without a full-size look recorded in a dated data file.
Scope: the agreed list says "9. Small details: logos, screws" (docs/06-SCALE-LESSONS.md E). Part 8 sent rivets,
screws, printed text and decoration here (look-observed-29.json "what"). Hinge type (plain / spring) and mounting
style are part 3 (owner's decision 2026-12-15): used here only as a cross-check, never changed here.
Goal text: r21 "no logos, patterns or coatings rebuilt" (docs/00-GOAL.md 4.1); docs/11 puts "logos and patterns" in
"later" for try-on version 1 (postponed, not dropped).

## 1. Output list (per frame)

1. temple_print: the text printed on the temple's inner side, copied as printed (model name, size string, colour
   code), or "not readable". BY EYE READING of the side photo at full size (dated data file).
2. temple_print_vs_seller: match / MISMATCH / no readable print: the printed size numbers against the seller size
   string. A consistency check of the listing against the frame's own marking (same shop, so not independent).
3. logos_seen: shop logo where a full-size look shows it (inner temple; part, words only), else "not seen".
   [CORRECTED 2026-12-17, section 7 point 4-5: "not seen" hid "not inspected", and CE is a compliance marking; see 8.]
4. hinge_hardware_seen: words only (hinge barrel / long metal housing / plate with rivet heads / no metal seen /
   not seen in the photo). BY EYE. Cross-check with part 3, never a new hinge value.
5. rivets_and_decoration: visible rivet heads and decorative metal pieces, per place (front face, temple outer side),
   with a count by eye; a seller statement where one exists (Morla: "three silver rivets for added detail").
   Sizes NOT MEASURABLE (no seller number; photo pixels give no mm).
6. screws: hinge screw size and thread NOT MEASURABLE (no seller data, no photo scale at the screw); "visible / not
   visible" only.
7. render (separate section, RENDER CHOICE): what the 3D model draws of these details. Proposed for a first working
   version: printed text and logos NOT drawn (they sit on the inner temple, mostly hidden on the face; shop logos are
   trademarks; a decal needs a texture: pending); rivet heads on the FRONT FACE drawn as small silver discs, position
   = FRONT-VIEW PROJECTED ESTIMATE (by-eye mark on the full-size front photo, converted with the front part's
   lens-anchor scale, valid in the front's plane), diameter = RENDER CHOICE (no source); temple-side dots and
   decorations listed, drawn later (pending).

## 2. Minimum input

Side photos (both shops), EyeBuyDirect inside views, front photos (front-face rivets), seller page text (spring hinge,
rivet words), part 3 hinge-29.json (mounting_style, hinge_type) and part 8 look-observed-29.json (visible metal) as
cross-checks, and dated by-eye data files for what no automatic test decides.

## 3. Data check (done 2026-12-17)

scripts/21-small-details/data_check.py -> results/21-small-details/data_check.json; page_context.py ->
page_context.json (visible page text, scripts and styles removed).
- Views: EyeBuyDirect 21 of 21 have front, side, three-quarter, inside (2400x1200; Mandi 1200x600). Zenni 8 have
  front, side, three-quarter at 1200 px wide (side photos 312-444 px high), plus try-on cut-outs; #4444921 one
  close-up from behind.
- Seller structured fields (sizes.json): no word for logo, screw, rivet, engraving on any of the 29.
- Visible page text: "spring hinge" on 9 pages, exactly the 9 that part 3 has as spring (9 of 9, 0 extra);
  "rivet" on 1 (Morla: "three silver rivets for added detail"); "Custom engraving" on all 8 Zenni pages = an
  optional service, NOT a property of the frame; "logo", "screw", "stud" were only in scripts / site code (a first
  raw count had them on 29 of 29: site text, not used).
- Earlier notes: part 3 front-face marks by eye on 9 (Aura, Hubris, Morla, Romy, Mandi, Pacific, #125221, #220421,
  #4444921; 14-hinge.md 1); automatic rivet marks FAILED there (shine found as marks; 14-hinge.md 7 item 3), so no
  automatic rivet detector is planned here.
- Full-size side strips (scripts/21-small-details/zoom_side_print.py -> results/21-small-details/evidence/side-print/
  <product_id>.png and sheet-1..8.png, not resized), all 29 looked at; recorded in
  results/21-small-details/temple-print-observed.json (BY EYE, 2026-12-17):
  - EyeBuyDirect 21 of 21: the far temple's inner print is readable at full size, e.g. "BOTANIST 52□18-145 C3",
    "JASMINE S 47□15 135 C1", "SUZE 53□19 145 C1 T" (as printed; formats differ: hyphen or space).
  - compare_print.py -> print_vs_seller.json: printed size = seller size string on 21 of 21 EyeBuyDirect (numbers
    compared by script).
  - Zenni 0 of 8 readable: the strips show only the top of the far temple at low resolution; one readable logo
    ("ZENNI", #125221), logo-like text not legible on 2 (#4444921, #2030321).
  - Hinge metal: long metal housing on 7 (Bristol, Effect, Emory, Finn, Mandi, Morla, Tower): all 7 are seller
    "spring", and no non-spring frame shows one. NOT blind: the seller's spring list was printed (page_context)
    before the strips were looked at. No metal seen at November's hinge (agrees with part 8).
  - Decoration and dots: two silver dots on the near temple near the front on Aura, Pacific, #4444921; a silver
    arrow-shaped piece on #2030321's temple at the hinge (part 8 had "none visible" for this frame's metal: it is
    decoration, which part 8 sent here; not a contradiction, but now recorded).
- One EyeBuyDirect inside view looked at full size (Botanist): model name on the left inner temple (partly hidden),
  "eyebuydirect" logo and a CE mark on the right inner temple. The other 20 inside views NOT yet looked at.

## 4. Small tests before any "can"

T1 automatic reading of the temple print (scripts/21-small-details/exp_print_ocr.py -> exp/exp_print_ocr.json; rules
fixed before the run): Tesseract 5.5.0, already on this PC (memory/already-on-this-pc.md); crop as the strips;
grey, inverted, 2x; --psm 11. PASS rule on HELD-OUT (82 EyeBuyDirect frames of study-200 with a side photo; truth =
seller size string): correct >= 90 % AND wrong <= 5 %.
- Result: DEV (the 21) 0 correct, 15 wrong, 6 none; HELD-OUT 1 correct (1.2 %), 37 wrong (45 %), 44 none. FAIL.
- Cause (looked at the DEV texts): mostly MY parsing rule, not the reader: Tesseract read "BRISTOL 54019 140",
  i.e. the square sign as "0", and the pattern split "54019" wrongly.
T1b = dated amendment (exp_print_ocr_v2.py -> exp/exp_print_ocr_v2.json; designed on the DEV texts only, fixed before
its run; crop and reader unchanged): the square sign may be read as any one character; wide plausibility ranges
(lens 30-70, bridge 10-30, temple 110-160; chosen by Claude, no source).
- Result: DEV 9 correct, 3 wrong, 9 none; HELD-OUT 28 correct (34.1 %), 3 wrong (3.7 %), 51 none. Constant-answer
  baseline 6.1 %. FAIL (correct far under 90 %). When it gives a size it is right 28 of 31, but it reads too few.
- Remaining failures are the reader's (DEV texts): the square read as two characters ("540017", "500117"), digits
  misread ("58o29" for 58□20, "49q 95" for 49□22), no text found on curved or patterned temples (Aura, Jasmine,
  Emory, Finn).
- Two attempts; per rule 25 no third tuning now. Automatic reading = NOT usable now (pending for 3M+: a crop along the
  text line, de-skew, or another reader, with the same held-out rule).

## 5. What this part can and cannot give (honest scope)

- CAN (by eye, recorded): the temple print text on EyeBuyDirect (21 of 21), and its agreement with the seller size
  (21 of 21); hinge metal words; visible rivet heads and decorations with counts.
- CANNOT now: automatic print reading (T1, T1b failed); any detail size in mm (screw, rivet, logo); Zenni prints
  (photos too small); automatic rivet finding (failed in part 3).
- Render: by choice, a minimal set first (front-face rivet discs); text, logos, temple dots, decorations later.

## 6. Proposed rules (to fix with the owner before the build)

1. Every detail value from a dated by-eye data file or the seller text; never from code lists or names.
2. temple_print copied as printed; temple_print_vs_seller computed by script (numbers only); a MISMATCH is written,
   never decided silently.
3. Before the build: look at the 20 remaining EyeBuyDirect inside views and the 29 front photos at full size (front
   endpieces), and record logos, front-face rivets (count per side) and decorations in the dated data file.
4. Part 3 and part 8 values are read as cross-checks only; a disagreement is written (e.g. part 3's 9 front-face
   marks vs the new full-size count), not fixed here without the owner's word.
5. No mm for any detail; render sizes are RENDER CHOICES in a presets file; rivet positions only as FRONT-VIEW
   PROJECTED ESTIMATE in the front's plane.
6. Tests in tests/test_details.py (ids checked unique first: grep the existing ids; M03 checks), like the other parts;
   no names or hand lists in code.

## 7. Review 1 (owner's paste, 2026-12-17) checked point by point (written after the clock read 12:08:25)

Checks by script: scripts/21-small-details/review1_checks.py -> results/21-small-details/review1_checks.json (C1-C6).
Searches 2026-12-17 (search summaries; pages not opened unless said).

1. "21/21 match is a listing-to-marking consistency check, not proof of physical size": CORRECT (section 3 already
   said so). Added: ISO 12870 has a separate "Marking" clause (ISO / ANSI preview contents, search summary), but its
   text could NOT be read (both free sample PDFs came back as undecoded binary), so what ISO requires on the temple
   is NOT claimed here.
2. "OCR v2: 28/82 exact, 3 wrong, 51 none; use only as a human-review aid": CORRECT, numbers re-counted (C2). Wilson
   95 % intervals: exact 0.25-0.45, wrong 0.013-0.10, right-when-given 28/31 = 0.75-0.97, so up to about 1 in 4
   suggestions may be wrong: a person must confirm every value. Added test (C6): the 3 wrong reads (Escape, Shallows,
   Lowen) are all READER errors, not seller errors: OCR text "460116-128" and "570117" contain the right numbers,
   and Escape's side photo, looked at full size, prints "ESCAPE 54□16-135 C2" = seller. Decision: OCR is NOT used in
   the part 9 output now (no over-engineering); a review aid is pending for the 3M+ stage.
3. "Held-out IDs do not overlap the DEV IDs; repeated use of a test set makes it less reliable": CORRECT. C1: 0 IDs,
   0 names shared. Google ML Crash Course (dividing datasets page, search summary): the more a test set is used, the
   more a model fits it; use a validation set for tuning. Here the held-out set was used TWICE (T1, T1b); T1b was
   designed from the DEV texts only, but after T1's held-out totals were printed (C3). So these 82 frames are now
   USED: any later reading method needs fresh held-out frames. Also: they test EyeBuyDirect only (not Zenni, not other
   shops), as the review says.
4. "Only Botanist's inside view inspected; front rivet counts pending; 'not seen' must not mean 'not inspected'":
   CORRECT. C5: my plan item 3 said 'else "not seen"' for frames whose inside view was never inspected: wrong wording.
   The side-strip file's "not seen in this strip" is a scoped, inspected statement and stays.
5. "CE is a compliance marking, not a shop logo": CORRECT. Search: spectacle frames are Class I medical devices under
   the EU MDR, self-certified with an EU declaration of conformity and the CE mark (RAPS on the MDCG position; e.g.
   Masunaga declaration, MDR Article 52(7)). The European Commission describes CE as the manufacturer's conformity
   marking. My chat answer listed "eyebuydirect + CE" as one logo: wrong. Stored separately now.
6. "Rivets: count marks first, then compare with part 3; record disagreements": CORRECT. Physics: a hinge rivet and a
   decorative stud look the same from the front (a round metal head); only the back (the hinge plate behind the same
   place, seen in the EyeBuyDirect inside view) can show what it holds. So the record says "front-face metal mark",
   and "holds the hinge plate" only where the inside view shows the plate behind it; else "function not known".
7. "Render front discs only after counts and positions are recorded; diameter = render choice": CORRECT, and the
   whole render waits (owner's paste: "don't build the render yet").
8. "Encoding": CHECKED (C4): the square is stored as U+25A1 in both files (21 times in the JSON, 5 in the .md), valid
   UTF-8, no garbled sequence; a garbled display is the viewer's encoding.

Same mistakes repeated (fixed here first): a value word that hides "not inspected" (mistake 40: a label must say exactly
what it is); CE put with branding (one field = one property, mistake 45); the held-out set reused without saying so.

## 8. Corrected output (replaces section 1 items 3, 5, 7 and adds the inspection state; nothing built)

Per frame, every field separate, each with value / source / photo reference:
- inspection: per view (side strip, inside view, front photo): "inspected" with the date, or "not inspected".
- temple_print: text as printed | readability: readable / partly readable / unreadable | photo reference.
  BY EYE READING. OCR is not used.
- temple_print_vs_seller: match / MISMATCH / no readable print (separate check, by script).
- markings, three separate fields: shop_or_brand_logo (words, place) | model_and_size_text (= temple_print place) |
  compliance_marking (e.g. "CE", place). Each: seen / inspected, none seen / not inspected.
- hinge_hardware_seen: words only, per inspected view; part 3 values unchanged; a disagreement written as a discrepancy.
- front_face_marks: count per side from the full-size front photo; function: "holds the hinge plate" only if the
  inside view shows the plate behind the same place, else "function not known"; compared with part 3's 9
  "rivet-like marks" (disagreements written, neither overwritten).
- temple_side_dots and decoration: words, place, count, per inspected view.
- seller_statement: verbatim where one exists (Morla: "three silver rivets for added detail").
- screws: visible / not visible per inspected view; size NOT MEASURABLE.
- render: NOT built now. Later: front discs only after counts and positions exist; position = FRONT-VIEW PROJECTED
  ESTIMATE; diameter = RENDER CHOICE.
Next step (on the owner's word): inspect the 20 remaining EyeBuyDirect inside views and the 29 front photos at full
size, record them in a dated data file, then build the observation record and its tests.
Pending (not dropped): automatic print reading as a review aid (needs fresh held-out frames), Zenni prints, detail
sizes, decals, render of dots and decoration.

## 9. Build v1 (owner's "yes continue" to section 8; written after the clock read 12:19:46)

Every number below is counted by scripts/21-small-details/details_counts.py -> results/21-small-details/details_counts.json.

Step 1, inspection at full size (scripts/21-small-details/zoom_inside_front.py, not resized):
- EyeBuyDirect inside views, 21 of 21 (evidence/inside/<product_id>.png, inside-sheet-1..7).
- Front photos, both ends, 29 of 29 (evidence/front-ends/<product_id>.png). A first set with 4 per sheet was SHOWN
  SHRUNK by the viewer (1.13-1.19x); no verdict was taken from it; remade with 2 per sheet (front-sheet-1..15) and
  all looked at again unshrunk (mistake 41).
- Recorded in results/21-small-details/details-observed.json (BY EYE, 2026-12-17), with the inspection state per view.
Findings:
- Brand logo (inside view; Zenni: side strip): logo seen 18 (eyebuydirect icon + word 15, word only 2, ZENNI 1);
  partly 3 (Firefly hidden behind the crossing temple; Pacific '...t.com'; Tower '...ebuydirect'); inspected, none
  seen 1 (Aura); Zenni side strips none legible 7.
- Compliance marking: CE 16, CE + UKCA 3 (Effect, November, Spencer), CE partly visible 1 (Firefly), inspected none
  seen 1 (Aura); no such view 8 (Zenni). UKCA is the UK's conformity marking (kept beside CE in the same field).
- Origin marking ("Made in China", whole or partly): seen 4, partly 7, inspected none seen 18.
- Zenni temple tips (front photo): product-number print readable on 1 ("2030321"), partly on 3, none legible on 4. It
  is a product number, not a size.
- Front-face marks on 9 frames: Aura 2+2, Pacific 2+2, Romy 2+2 (round silver); Morla 3+3 (round silver, in a
  triangle); Mandi 1+1, #125221 1+1 (round silver); Hubris 1+1 (oval with pointed ends, silver); #220421 1+1 (five-
  point star, silver); #4444921 2+2 (round gold). Unclear 2 (Tower, #2010621: faint specks, not decidable). None 18.
- Seen from behind (inside view) on all 6 EyeBuyDirect frames with marks: they pass through the front. What they
  hold is not decided (no plate visible behind them); Zenni 3: no view from behind.
- Against part 3 (mounting_style "rivet-like marks visible" on 9): agree 27, not decidable 2 (the 2 unclear). The same
  9 frames. Part 3 unchanged.
- Morla: seller "three silver rivets for added detail"; seen 3 per side.
- Edge pieces: Jasmine a gold round piece at each outer end of the front (edge, not face; also seen from behind);
  #4444921 gold hinges (parts 3 / 8).
- Side-strip dots on Aura, Pacific, #4444921: written "may be the front-face marks seen at an angle", not counted
  twice; #2030321 silver arrow-shaped piece at the hinge (decoration).
- Hinge words vs part 3 hinge type: agree 27 (long housing + spring 7; neither 20); note 2 (Jasmine, #2010621: part 3
  spring, no long housing seen in the side strip). Not blind (section 3).
- Screws: hinge barrels seen, a screw head NOT identified on any frame; size NOT MEASURABLE.
Step 2, build: scripts/21-small-details/build_details.py -> results/21-small-details/details-29.json (schema details-v1).
Defects found while building and fixed before the tests were final:
- #125221's ZENNI logo (side strip) was lost because the brand field read only the inside view: rule added (no inside
  view -> the side strip is the inspected view for a logo).
- The hinge cross-check found 0 long housings: MY keyword ("long metal housing") did not match the data's words
  ("long metal hinge housing"); fixed to accept both; result 7 / 20 / 2 as above.
- Four Zenni temple_tip_print values were null (ambiguous): now "inspected, none legible"; test G03 now fails on null
  (cases.json G03 history).
Step 3, tests: tests/test_details.py G01-G07 (letter G checked unused first), registered in run_all.py (--details),
cases.json entries. 86 of 86 pass (S01-S08 included: earlier parts unchanged).
Planted errors (scripts/21-small-details/scenarios_details.py): extra mixed field -> G01; temple print retyped -> G02;
value from a missing view -> G03 (+G04); CE in the brand field -> G04; rivet function claimed -> G05; mm unit -> G06:
6 of 6 caught. G07 scans the code files and cannot be planted through a data copy (not tested by a plant).
Repeatability: zoom_side_print.py, zoom_inside_front.py, compare_print.py, build_details.py run again: 111 files
byte-identical; after the null fix, build_details.py again byte-identical (details-29.json aebe8237...).
Not done (waits for the owner's word): the accepted snapshot for part 9; the render.
Pending (not dropped): automatic print reading (review aid; the 82 held-out frames are spent), Zenni size prints, detail
sizes, screw identification, decals, render of marks / dots / decoration, function of the front marks (needs a view of
the plate behind them).

## 10. Evidence register and save (register written BEFORE the save, after the clock read 12:28:27)

Owner (2026-12-17): "before save again you need to write each point with why reason with evidence in future 3M+ data
come thing it did understand why it is written and don't blindly make changes make it wrong".

How to use this section: before changing any value of part 9, find its line (SD-F1 to SD-F24), read the reason and
evidence, re-run the named check, and meet the "Challenge". A change without that is not allowed; a change with it is
a dated amendment here, and a new snapshot needs the owner's word. "3M+" says what holds when the catalogue grows and
what does not. Every number is from results/21-small-details/details_counts.json (details_counts.py).

### 10a. Dependency and test checks before saving (scripts/21-small-details/check_deps.py -> results/21-small-details/evidence/check_deps.json; rules fixed before the run)

- Before the checks, one gap closed: test G05 read the hinge file from a fixed path, so a changed hinge copy could not
  reach it (the part 7 lesson, test D03). G05 now follows run_all.py --hinge (test_hinge.HINGE["path"]).
- R1 repeatable: data_check, page_context, zoom_side_print, compare_print, zoom_inside_front, build_details,
  details_counts run again in dependency order: all 116 output files byte-identical.
- R2 inputs, SHA-256: front-29.json c7e3f057..., hinge-29.json 5e4001fc..., page_context.json 65812e92...,
  temple-print-observed.json ddd748b3..., details-observed.json c3031c42...; 29 sizes.json files; output
  details-29.json aebe8237... (full values in check_deps.json). A first version of this list wrongly named the look
  part's file, which the build does not read: corrected and re-run before writing this line.
- R3 dependency on part 3: a hinge copy with Aura's mounting_style flipped, run through run_all.py --hinge, fails G05
  (and the hinge's own H06 and S03): a change in part 3 cannot pass part 9 silently.
- R4: 86 of 86 tests pass (S01-S08: earlier parts unchanged).
- Planted errors (section 9): 6 of 6 caught; G07 not plantable through a data copy (it scans code).

### 10b. Evidence register: every line of the part 9 output with its reason and evidence

SD-F1. Output shape: 29 records, schema details-v1, every observed field with value / unit / source, markings in
separate fields, an inspection state per view (side strip, inside view, front photo).
- Reason: one field = one property; a value must say where it was seen, so an empty field can be told apart from an
  unlooked view.
- Evidence: owner's review 1 points 4-5 (section 7); mistake 45 (j, k).
- Check: G01.
- Challenge: a new field only for a new property, with its source and inspection state.
- 3M+: the shape is general (no shop-specific field); views a shop lacks are "no such view".

SD-F2. inspection: side strip 29 inspected; inside view 21 inspected (EyeBuyDirect), 8 "no such view" (Zenni); front
photo 29 inspected; all dated 2026-12-17.
- Reason: "not seen" must never hide "not looked at".
- Evidence: inspection_index.json (rows cut per photo); the 29 + 21 + 29 pictures under evidence/; details-observed.json.
- Check: G01, G03.
- Challenge: a new view (e.g. a Zenni inside photo) is added with its date; values from it follow.

SD-F3. temple_print = text as printed on the far temple's inner side: EyeBuyDirect readable 21 of 21 (e.g. "BOTANIST
52□18-145 C3"); Zenni "not readable" 8 of 8.
- Reason: the frame's own marking; read by eye because automatic reading failed (SD-F18).
- Evidence: evidence/side-print/<product_id>.png and sheet-1..8 (full size, not resized); temple-print-observed.json.
  Zenni side photos are 1200 px wide and show only the top of the far temple (index.json pixel sizes).
- Check: G02.
- Challenge: a new full-size look recorded with its date; for Zenni, a larger photo of the inner temple.
- 3M+: by-eye reading does not scale: it is the working solution for 29; automation is pending (SD-F18).

SD-F4. temple_print_vs_seller: match 21 (EyeBuyDirect), no readable print 8 (Zenni), MISMATCH 0.
- Reason: catches listing errors at scale (a wrong seller size would show as MISMATCH).
- Evidence: print_vs_seller.json (compare_print.py, numbers only). Same shop, so a consistency check, NOT an
  independent measurement (review 1 point 1). The ISO 12870 marking clause text could not be read (section 7 point 1):
  what ISO requires on the temple is NOT claimed.
- Check: G02 (recomputes it).
- Challenge: none needed to keep it; a MISMATCH found later is written, never "fixed" by editing either side.

SD-F5. brand_logo: logo seen 18 (eyebuydirect icon + word 15, word only 2, ZENNI 1); partly 3 (Firefly hidden behind
the crossing temple; Pacific '...t.com'; Tower '...ebuydirect'); inspected, none seen 1 (Aura); Zenni side strip only,
none legible 7.
- Reason: the brand mark is a visible detail of the frame; it is a TRADEMARK, recorded as data, never drawn (SD-F17).
- Evidence: evidence/inside/<id>.png, inside-sheet-1..7 (EyeBuyDirect); side strips (Zenni: no inside view, so the side
  strip is the inspected view, rule in build_details.py, added after #125221's logo was first lost: section 9).
- Check: G04.
- Challenge: a new full-size look; "partly" may become a full value only from a photo where it is not hidden.

SD-F6. compliance_marking: CE 16; CE + UKCA 3 (Effect, November, Spencer); CE partly visible 1 (Firefly); inspected,
none seen 1 (Aura); no such view 8 (Zenni).
- Reason: CE is a conformity marking, not branding (kept in its own field).
- Evidence: owner's review 1 point 5; European Commission CE page; spectacle frames are Class I medical devices under
  the EU MDR, self-certified with the CE mark (search 2026-12-17: RAPS on the MDCG position; Masunaga declaration);
  UK: UKCA or CE (gov.uk, search summary). The inside-view pictures.
- Check: G04 (no CE in the brand field, no shop name in this field).
- Challenge: a new marking kind gets its own value in this list; never moved into brand.

SD-F7. origin_marking ("Made in China", whole or partly): seen 4, partly 7, inspected none seen 18.
- Reason: printed text on the frame of a different kind (origin), kept apart from brand and compliance.
- Evidence: inside views (Emory, Jasmine, Spencer) and front photos (temple tips) in details-observed.json.
- Check: G03 (no null), G01.
- Challenge: a new full-size look. Not used by any other part.

SD-F8. temple_tip_print (Zenni, front photo): "2030321" readable 1; partly 3; inspected, none legible 4.
EyeBuyDirect: "not inspected for this field" (not looked for separately).
- Reason: Zenni prints its product number on the temple tips (a model text, not a size); recorded where seen.
- Evidence: front-sheet-11..15 pictures (Zenni frames); details-observed.json. Four values were null in the first build and are now
  "inspected, none legible" (section 9; G03 history).
- Check: G03.
- Challenge: EyeBuyDirect tips may be looked at later (dated), then filled.

SD-F9. hinge_hardware_seen: words only (long metal hinge housing 7, hinge barrel, plate with two rivet heads, gold
section, no metal seen at November, not seen in the strip). Cross-check with part 3 hinge_type: agree 27 (long housing
+ spring 7; neither 20); note 2 (Jasmine, #2010621: part 3 spring, no long housing seen).
- Reason: a by-eye check of part 3, never a new hinge value (hinge type is part 3, owner's decision 2026-12-15).
- Evidence: side strips; hinge-29.json. NOT BLIND: the seller's spring list was printed before the strips were looked
  at (section 3). The first build matched 0 because MY keyword missed the data's words (section 9; mistake 45 n).
- Check: none recomputes this note (a written cross-check); R3 proves part 3 changes reach G05 only for the marks.
- Challenge: the 2 notes are kept as notes; part 3 changes only with its own evidence and the owner's word.

SD-F10. front_face_marks: on 9 frames: Aura, Pacific, Romy 2+2 round silver; Morla 3+3 round silver in a triangle;
Mandi, #125221 1+1 round silver; Hubris 1+1 oval silver; #220421 1+1 five-point star silver; #4444921 2+2 round gold.
None seen 18; unclear 2 (Tower, #2010621: faint specks, not decidable).
- Reason: visible metal on the front changes the look on the face; counted before any classification (review 1 point 6).
- Evidence: evidence/front-ends/<id>.png, front-sheet-1..15 (2 per sheet, shown unshrunk; a shrunk first set was not
  used: section 9); details-observed.json.
- Check: G05.
- Challenge: a new full-size look; "unclear" changes only with a sharper photo.

SD-F11. front marks function: 6 "passes through the front (same marks seen from behind); what it holds: not known"
(the 6 EyeBuyDirect frames with marks); 3 "not known (no view from behind)" (Zenni).
- Reason: physics: from the front a hinge rivet and a decorative stud look the same (a round metal head); seen on both
  faces means it goes through; what it holds needs the hinge plate behind the same place, which no photo shows.
- Evidence: inside views show the same marks on the back (Aura, Hubris, Mandi, Morla, Pacific, Romy); review 1 point
  6; part 3: "a mark is not proof of a rivet" (14-hinge.md 6).
- Check: G05 (fails on any "holds the hinge" claim).
- Challenge: a photo or seller statement showing what the mark holds.

SD-F12. front_marks_vs_part3: agree 27, not decidable 2 (the 2 unclear); the 9 frames with marks are exactly part 3's
9 "rivet-like marks visible". Part 3 unchanged.
- Reason: two looks at the same thing must agree, or the disagreement must be written.
- Evidence: hinge-29.json mounting_style; details-observed.json.
- Check: G05 (recomputed; follows --hinge: R3).
- Challenge: if either side changes, G05 fails; the disagreement is written, neither value overwritten.

SD-F13. edge_pieces: Jasmine a gold round piece at each outer end of the front (edge, not face; also seen from behind);
#4444921 gold hinges (parts 3 / 8). Others: inspected, none seen.
- Reason: metal at the ends that is not on the front face; kept apart from front-face marks.
- Evidence: front-sheet-6 (Jasmine), inside-sheet-4; front-sheet-13 (#4444921).
- Check: G03 (no null).
- Challenge: a new full-size look.

[CORRECTED 2026-12-17, section 11: this field is replaced by arm_outer_decoration (whole-frame re-inspection); the note
below is WITHDRAWN; the next lines are kept for the record]
SD-F14. side_strip_decoration: dots on Aura, Pacific, #4444921 with the note "may be the front-face marks seen at an
angle: not counted twice"; #2030321 a silver arrow-shaped piece on the temple at the hinge.
- Reason: avoid double counting the same metal from two views; the arrow piece is decoration part 8 sent here.
- Evidence: side strips sheet-1, 4, 7; part 8 look-observed-29.json "what" (decoration -> part 9).
- Check: none recomputes the note (written); G03.
- Challenge: a view that shows the dots and the front marks together decides whether they are the same.

SD-F15. seller_statement: Morla only, verbatim "three silver rivets for added detail"; seen 3 per side (SD-F10).
- Reason: seller text is data; it agrees with the full-size count.
- Evidence: page_context.json (visible page text, scripts removed); data_check.json (no seller field names logos,
  screws or rivets on any of the 29).
- Check: G01 (field present).
- Challenge: re-collected page text only.

SD-F16. screws: "not identified" on 29; size NOT MEASURABLE.
- Reason: hinge barrels are visible, but no screw head could be told apart; no seller data and no photo scale at the
  screw give any size (no mm from photo pixels: mistakes 36, 37).
- Evidence: side strips, inside views (looked at, section 9).
- Check: G06.
- Challenge: a seller statement of screw size, or a photo where the screw head is identified (then "visible"; size
  stays NOT MEASURABLE without data).

SD-F17. render: "NOT BUILT" on 29.
- Reason: owner's review 1: "don't build the render yet"; front discs only after counts and positions exist; shop logos
  are trademarks and are not drawn.
- Evidence: section 7 point 7; section 8.
- Check: G06.
- Challenge: the owner's word; then positions as FRONT-VIEW PROJECTED ESTIMATE and diameters as RENDER CHOICE.

SD-F18. OCR is NOT used for any value.
- Reason: T1 failed (my parser bug), T1b failed on held-out: 28 of 82 correct (34.1 %), 3 wrong, 51 none; Wilson 95 %:
  exact 0.25-0.45, right-when-given 0.75-0.97, so up to 1 in 4 suggestions may be wrong. The 3 wrong reads were the
  reader's errors (Escape's photo prints the seller's 54□16-135).
- Evidence: exp_print_ocr.json, exp_print_ocr_v2.json, review1_checks.json (C2, C6).
- Check: G06 (no OCR source).
- Challenge: a new reading method that passes the same rule (>= 90 % correct, <= 5 % wrong) on FRESH held-out frames.
- 3M+: this is the step that must be automated for scale; it stays pending, not dropped.

SD-F19. The 82 held-out EyeBuyDirect frames of study-200 are SPENT for print reading.
- Reason: they were used twice (T1, T1b); a set used for decisions stops being an unseen test.
- Evidence: review1_checks.json C1 (0 overlap with the 21), C3; Google ML Crash Course (dividing datasets).
- Challenge: none; a new method needs new frames.

SD-F20. Zenni limits: no inside view, side photos 1200 px wide: size print not readable, small marks may be missed
(2 unclear).
- Reason: written so a later reader does not take "none legible" on Zenni as "nothing there".
- Evidence: data_check.json views and pixel sizes; index.json.
- Challenge: larger photos from the shop.

SD-F21. No millimetre value for any detail (screw, rivet, logo); no unit on any field.
- Reason: sizes come from seller data only; a photo gives shape, never mm (root cause, docs/05; mistakes 36-38).
- Check: G06.
- Challenge: seller data with a detail size.

SD-F22. No product names or ids in the code; all observations in the two dated data files.
- Reason: the rule of every part (mistake 41); data files can be re-looked and dated, code lists cannot.
- Check: G07 (scans the 4 details scripts for any product name or id literal).

SD-F23. What the 3M+ stage must replace (pending, not dropped): the by-eye files (temple-print-observed.json,
details-observed.json) with checked automatic steps: print reading (SD-F18), mark finding (part 3's detector failed
on shine), logo / compliance reading. Each needs a fixed rule, a constant-answer baseline and fresh held-out frames
(mistake 45) before it may fill a field.

SD-F24. Pending list (not dropped): automatic print reading; Zenni size prints; detail sizes; screw identification;
decals; render of marks, dots, decoration; function of the front marks; EyeBuyDirect temple-tip text.

### 10c. Saved (written after the clock read 12:30:57)

- Saved: tests/snapshots/accepted.json, time written by run_all.py --accept: 2026-12-17 12:29:56.
- Before the save: 86 of 87, the only failure the new S09 ("no accepted details snapshot"), as expected.
- Section by section against the 2026-12-17 11:20:51 file (kept as results/21-small-details/evidence/
  accepted-before-part9.json; scripts/20-look/compare_snapshot.py -> results/21-small-details/evidence/
  snapshot_compare.json): lens, front, hinge, temple, tip, nose, depth, look EQUAL; details NEW (29). SHA-256 before
  f5faba1a..., after 5e9e1b11...
- SLIP and repair: the first comparison run wrote into PART 8's evidence file (results/20-look/evidence/
  snapshot_compare.json; the script had a fixed output path). Restored at once by re-running part 8's comparison on
  the same bytes (part 8's "after" file = today's "before" copy, both f5faba1a...): content as 20-look.md 10a (look NEW,
  others EQUAL); its SHA-256 9cd2028f... is unchanged by the later runs. The script now takes an optional output path
  and label (dated amendment in its docstring; the default reproduces part 8's file byte for byte, checked).
- New test S09 (tests/test_cross.py; cases.json S09): inspection states, every observed value, mark function, hinge
  cross-check, screw size label and render label must stay exactly equal.
- Planted errors (scenarios_details.py, one case added): 7 of 7 caught. The new case (the hinge words changed) is
  caught by S09 alone: no G test compares those words with the observation file, so before the save it would have
  passed. 87 of 87 pass after the save.

## 11. Correction after the owner's 3D comparison (written after the clock read 15:11:18)

What happened: the owner put the Bristol 3D model (research/23-glb.md) next to Bristol's shop photos and circled two
silver dots on the arm that neither the model nor part 9 had. Checked: part 9's side strips (zoom_side_print.py) cut
only the top 22 % of each side photo (Bristol rows 142-446) to read the far arm's print; the dots sit on the NEAR arm's
outer side at about row 470. Part 9 then recorded "decoration: none" for Bristol: a claim about the whole side view
from a crop that did not contain it. Recorded: mistake 45 (memory), docs/06-SCALE-LESSONS.md B 12 (the lesson for 3M+).
Re-inspection (owner's "yes fix"): scripts/21-small-details/zoom_side_full.py -> evidence/side-full/ (the WHOLE frame
in every side photo, rows written in index.json; the half with the front and the arm start looked at full size, 29 of
29). Recorded in results/21-small-details/side-full-observed.json (BY EYE, 2026-12-17). Changes against the strip:
- Bristol: 2 round silver dots near the front (strip: none).
- #220421: 2 five-point silver stars near the front (strip: none; part 9 had only the front-face stars).
- Surrey: 1 small silver pin head at the arm's front end (strip: none).
- #4444921: the 2 dots are GOLD (strip: silver).
- Unchanged: Aura, Pacific (2 silver dots), #2030321 (silver arrow piece), #2010621 (silver band at the hinge); none
  seen on the other 21.
- The old note "may be the front-face marks seen at an angle: not counted twice" is WITHDRAWN: the whole view shows
  the dots on the arm, behind the joint line (Bristol has arm dots and no front marks at all).
Build: build_details.py dated amendment: the field side_strip_decoration is replaced by arm_outer_decoration (value,
source, inspected_rows, correction); temple-print-observed.json is unchanged as history. New test G08: the inspected
rows must cover the frame's rows in the side photo (the lesson made a check). cases.json: G01 and S09 history, G08
entry. part 10 (final-29.json) rebuilt: Q02 passes again; S10 unchanged (the ledger's own fields are equal).
Saved: tests/snapshots/accepted.json at 2026-12-17 15:11:14 (owner's "yes fix the save"); against the 12:29 / 14:00
file (kept as evidence/accepted-before-correction.json): details CHANGED, the other 9 sections EQUAL
(evidence/snapshot_compare-correction.json). 104 of 104 pass.
Other "none seen" claims of part 9 and their inspected areas (so the same mistake is not hidden elsewhere): front-face
marks = the outer 22 % of the front box on each side, full height (the middle of the front was NOT inspected for marks:
no claim is made about it; pending); inside-view logos = the upper 30 % band (the inner
temples are inside it on all 21, checked on the pictures); arm print = the strip (it shows the far arm's print on 21
of 21).

## 12. Correction: the "inside" photo is a front-top view with the arms folded (written after the clock read 15:27:26)

Found 2026-12-17 while drawing the Bristol print (research/23-glb.md 10); evidence in results/view-label-corrections.json
(on all 21 the arm print is cut by the front's rim or the other folded arm; only this reading agrees with the
non-mirrored side photo). Owner: "yes fix the issue". What was wrong in this part, and the fix:
- SD-F11 "passes through the front (same marks seen from behind)" on 6 frames: UNSUPPORTED: the marks seen in this
  view are the FRONT face seen again from above. Now: seen_from_behind "no such view", function "not known (no view
  from behind)" (front marks themselves, counts, shapes, colours: unchanged).
- brand / compliance / origin places "right / left inner temple" were IMAGE sides: now the wearer's sides (logo on the
  wearer's LEFT inner arm, model text on the wearer's RIGHT inner arm). The per-frame key inside_view is renamed
  folded_top_view (the view's exact name).
- Done by scripts/21-small-details/apply_view_correction.py (every old value kept in "amendments"). Its first version
  was NOT idempotent (a second run swapped the sides back: "wearer's left inner temple" contains "left inner temple");
  caught by running it twice on a backup, the file restored, the script fixed (look-behind; refuses a second run).
- build_details.py and tests G01 / G03 / G04 follow the new key and words; details_counts.py, scenarios_details.py
  too. Rebuilt; part 10 rebuilt (Q02 passes; S10 equal). S09 changed (inspection key, function, side words); cases.json
  S09 history. Re-saved 15:27:21 with part 6 (nose, details CHANGED; 8 sections EQUAL). 105 of 105.
- The collection scripts (06b, 11, 17-study) still write the old label into new sizes.json files: raw data stays as
  collected; parts read results/view-label-corrections.json (study-200's EyeBuyDirect photos carry the same label).
