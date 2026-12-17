# 23. The 3D model (GLB) drawn from the ledger: plan, data check, small test (before any build)

Written 2026-12-17 after the clock read 14:21:52. Owner's word: "yes make plan" (after: "you are building ... 3D model I
can see in UI"). Order as the playbook: output -> input -> data check -> small test -> fixed rules. Status: PLAN.
Why: docs/00-GOAL.md: the builder's output is a GLB/glTF of the frame at real size, the input of try-on; docs/05 2 point 7:
the 3D is DRAWN FROM the numbers and labels (final-29.json), never a new source of sizes.
Before writing, each planned value was checked against the mistake rules (mistake 44): no new mm from photos; guesses
stay labelled; nothing in a part changed; "can" only after a test.

## 1. Output (per frame)

1. results/23-glb/<product_id>.glb: one 3D model, real size in metres (glTF unit), axes as the try-on app expects:
   origin at the frame's nose-rest point (the ledger's origin), +X = wearer's left, +Y = up, +Z = toward the camera,
   arms toward -Z (3D_Specs_try_on/src/core/procedural/glassesFactory.ts header, read 2026-12-17). Separate named
   parts: front, lens_right, lens_left, hinge_right, hinge_left, temple_right, temple_left (tips are the temple ends).
2. The labels inside the file: each part's glTF "extras" carry the source labels of the sizes used (e.g. front depth
   "GUESS (no top view)"), so the model can never pass for measured.
3. results/23-glb/<product_id>-build.json: every size used, its label and source field, and the render choices.
4. A viewer page (Chrome, local file) to turn the model around: front, side, top views.

## 2. Input

results/22-final-check/final-29.json only (the saved ledger), plus a dated render-choices file for what the ledger
does not have (sizes no data gives: labelled RENDER CHOICE). Tools already on this PC, nothing installed: three.js
0.187 in 3D_Specs_try_on/node_modules (READ ONLY), Node v22.19.0; the viewer's three.js r160 in scripts/frame3d/web/.

## 3. Data check (done 2026-12-17; scripts/23-glb/data_check.py, data_check_fields.py -> results/23-glb/)

- Front outer outline: 29 (77-223 points), PHOTO SHAPE placed by LENS ANCHOR. On all 8 Zenni frames the outline is
  cut by the photo edge ("cut sides ... not measurable (photo cut)": 3 all sides, 4 top, 1 left/right/top); on the 21
  EyeBuyDirect frames it is complete.
- Lens openings: lens outline uv x seller A, B (SELLER), placed at the front's lens centres (LENS ANCHOR); the outline
  is the visible opening edge (lens-contours-29.json definition).
- Front depth 5.0 mm GUESS (29); curve and tilt "flat, no tilt" GUESS (29).
- Hinge pivots x, y, z per side: x SELLER SEPARATION on 8 / GUESS on 21; y and z GUESS (29). Hinge hardware size:
  not measured.
- Temple: centre line in mm (bend at r x L, drop turned by the tip angle: GUESS 22 / PHOTO-DERIVED 7), length L SELLER;
  temple_height 8.8 mm GUESS on 22 (includes the far-temple strip: 16-temple-tip.md 15) vs the tip part's corrected
  single_arm_height 6.24 GUESS on 22 / PHOTO-DERIVED on 7; cross-section width NOT MEASURABLE ("no top view");
  spread 0 deg GUESS, side tilt 0 deg GUESS, pose "open 90 degrees" GUESS.
- Temple side-to-side thickness: 4.0 mm ACETATE SHEET PRIOR on 17; NOT MEASURABLE on 12 (Plastic 11, Acetate+Metal 1).
- Tip: height GUESS (borrowed body height); end shape and inward curve NOT MEASURABLE.
- Nose pads: 28 moulded (part of the front, no separate piece); 1 adjustable (#4444921) with front-view positions only;
  setback and angles NOT MEASURABLE.
- Small details: front marks counted (9 frames) but NO positions; render "NOT BUILT" in part 9.
- Look: render choices per part exist (colour, roughness, metal parts, lens).
- The try-on app (read only): loads a .glb, but RESCALES every model's width to FRAME_WIDTH = 1.5 "eye-span units"
  (eyewearController.ts loadGlb), so the real size is not used inside the app today; its pivot is face landmark 168
  with a per-item yOffset, while the ledger's origin is the frame's lowest bridge point. Both are app-side facts,
  written here, not changed (the app folder is not part of this work).

## 4. Small test before any "can" (scripts/23-glb/t1_export.mjs -> results/23-glb/exp/t1.json; rules in its header)

T1 can Node with the installed three.js write a GLB? A 140 x 45 x 5 mm plate with two 50 x 35 mm holes, built in mm,
scaled to metres. (a) GLTFExporter as is: FAILED ("FileReader is not defined": the exporter is made for browsers).
(b) with a 10-line FileReader stand-in (Blob.arrayBuffer): GLB written (5712 bytes), read back with three's GLTFLoader:
0.140 x 0.045 x 0.005 m exactly, front area = plate minus holes exactly. PASS.

## 5. What this step can and cannot give (honest scope)

- CAN (T1): a GLB at real size with holes, from Node, with the tools on this PC.
- The model will be right in the FRONT VIEW where the ledger is seller-anchored (outline, lens openings, lens sizes)
  and only a drawn GUESS in depth: front thickness, curve, temple thickness / height / spread, tip shape, hinge y z.
- CANNOT now: rivets (no positions), separate nose pads on 28 (moulded, part of the front), tip end shape and arm
  cross-section (not measurable), a complete front for the 8 Zenni frames (photo cut), real size inside the app (it
  rescales).
- No check against the real frame in 3D exists (no true 3D of these frames): the checks are model sizes = ledger sizes,
  file loads, and the owner's eye.

## 6. Proposed rules (to fix with the owner before the build)

1. First ONE frame, end to end; the owner looks at it in the viewer; then the other EyeBuyDirect frames; Zenni only
   after a decision on the cut outlines.
2. Sizes only from final-29.json; anything the ledger lacks is a RENDER CHOICE in a dated file (e.g. plastic temple
   thickness, tip end cap, hinge block size), never presented as a size of the frame.
3. Temple height for drawing: the tip part's corrected single_arm_height (6.24 GUESS / PHOTO-DERIVED), not the temple
   part's 8.8 mm (which includes the far-temple strip), with the reason written in the build file.
4. Every part carries its labels inside the GLB (extras) and in <product_id>-build.json.
5. Checks by script: front width / height, lens openings and temple length of the mesh equal the ledger within 0.1 mm;
   bounding box; triangle count and file size (docs/11 D10: under 3 MB); the file reads back with GLTFLoader.
6. Not drawn in version 1 (pending, not dropped): rivets, separate pads, logos and text, patterns (flat colour).

## 7. Decisions for the owner (recommendation first)

1. First frame: Bristol (EyeBuyDirect, acetate: a thickness prior exists; complete outline; no front marks or patterns
   that cannot be drawn yet; weight residual -6.5 %, not flagged). Alternative: any other EyeBuyDirect acetate frame.
2. Temple height: the corrected single-arm height (rule 3).
3. The app's width rescaling and pivot are app-side; the GLB stays real size; changing the app is a separate decision.

## 8. Code design (owner 2026-12-17: "code should follow wherever possible system design, design pattern, producer
## consumer problem"; written after the clock read 14:23:28; memory/code-design-patterns.md)

Each pattern is used only where it does a real job (no over-engineering); the same code runs for 1 frame and for many.

Layers (system design):
- data: LedgerReader reads final-29.json; RenderChoices reads the dated render-choices file. Nothing else reads files.
- domain (pure functions, no file or network access): the part builders turn numbers into geometry.
- output: GlbWriter (three.js GLTFExporter) and BuildReport (<product_id>-build.json); Validator checks the model.
- presentation: the viewer page (reads the GLB files only).

Patterns, each with its job:
- Adapter (LedgerAdapter): the ONE place that converts ledger space (mm; z backwards) to model space (metres; +Z toward
  the camera; z = -z_ledger). No other code converts units or axes, so a conversion error can live in one place only.
- Builder (FrameModelBuilder): assembles one model step by step: front -> lenses -> hinges -> temples; each step adds a
  named part and its labels. The order follows the physical dependency of the parts (hinge before temple, mistake 39).
- Strategy: how a part's shape is made is a swappable strategy (front: outline extruded with lens holes; temple: a
  cross-section swept along the centre line); thickness by material is a strategy too (acetate: the ledger prior;
  other: the RENDER CHOICE from the file). A better method later replaces one strategy, not the builder.
- Factory (PartFactory): maps a part name to its builder strategy; adding a part (rivets, pads) = one new entry.
- Pipeline: read -> adapt -> build -> validate -> write; a frame that fails validation is written to a fail list with the
  reason, never written as a model.
- Producer-consumer (tested: T2, scripts/23-glb/t2_workers.mjs -> results/23-glb/exp/t2.json): the producer (main
  thread) reads the ledger and puts one job per frame into a BOUNDED queue (back-pressure: the producer waits when the
  queue is full, so memory stays flat at 3M+ frames); N worker threads (Node worker_threads) consume jobs, build and
  validate the model and return the GLB bytes; one writer consumer saves files and the report. T2: 6 jobs, queue cap
  2, 2 workers: 6 of 6 returned, each 5712 bytes (= T1), queue never above 2, 3 jobs per worker: PASS.
- Idempotent jobs: a job's output name and content depend only on its inputs (ledger record + render choices), so a
  re-run gives the same bytes and can skip frames already built (to be tested: byte-identical re-run).
Files (planned): scripts/23-glb/ ledger_adapter.mjs, part_strategies.mjs, frame_builder.mjs, validator.mjs,
glb_writer.mjs, run_build.mjs (producer + queue + workers + writer), worker.mjs; viewer/ index.html (uses the r160
three.js already in scripts/frame3d/web/vendor). Tests in tests/test_glb.py (letter checked free first).

## 9. Build v1, first frame Bristol (owner: "yes start building ... rotate 360 degree"; written after the clock read 14:37:26)

Dependencies checked BEFORE the build (scripts/23-glb/dep_check.py -> results/23-glb/dep_check.json):
- The front's lens HOLE is the visible opening, smaller than the seller lens by the groove inset (build_front.py lines
  41-47; Bristol: 0.72 mm per side across, -0.06 mm up-down, the front's own warning): holes = lens outline uv x
  (A - 2 x inset, B - 2 x inset) = 52.56 x 39.12 mm; the lens glass = uv x (A, B) = 54 x 39 mm (SELLER), in the groove.
- uv convention (lens part note): v downwards, the right lens on the image left: x = cx + (u - 0.5) w, y = cy + (0.5 - v) h.
- Temple centre line: starts at the hinge pivot (z 5 mm = back face), 30 points, length 140.00 mm = seller L.
- App axes (glassesFactory.ts): same origin and x / y; z toward the camera (ledger z backwards): the adapter flips z.
- Viewer: three.js r160 already in scripts/frame3d/web/vendor; port 8796 free.
Render choices (results/23-glb/render-choices.json, dated, no source, labelled in every model): hinge block 3 x 6 x 4 mm,
temple thickness 3.5 mm only where the tip part says NOT MEASURABLE, lens in the middle of the front depth, flat end cap.
(A first version of this file also held the lens-opening rule; moved to the build rules: it is derived from the
ledger, not a render choice.)
Build: node scripts/23-glb/run_build.mjs --frames Bristol -> results/23-glb/models/13603.glb (115,692 bytes, 1,412
triangles) and 13603-build.json.
- First run: NOT written: the validator found both temples' faces pointing inward (signed volume < 0): my sweep's
  triangle order; fixed in the strategy only; second run: all checks pass.
- Validation (13603-build.json): front 143.82 x 44.31 x 5.00 mm = the outline spans (ledger front_width 143.89 includes
  the front part's +1 pixel count); lenses 54 x 39 mm = A x B; both temples 140.00 mm = seller L and start at the hinge
  pivots; both openings inside the outer outline and apart; every lens point inside the outer outline (0 of 252 / 264
  outside; check added after dark ledges were seen under the lenses: they are the far temple ends seen in perspective);
  all 7 parts' faces outward. Volumes agree by hand: temple 3.49 cm3 = 140 x 6.24 x 4 mm; front 6.05 cm3 (the weight
  test's 5.64 used the larger A x B holes).
- Read back from the GLB with GLTFLoader: 143.82 x 44.31 x 140.085 mm, 7 named parts, all 7 with labels.
- Repeatable: two runs (2 and 1 workers) give byte-identical GLB and report (ab2a10c3..., 16c9684f...).
Viewer (scripts/23-glb/viewer/index.html, start-viewer.ps1, serve.py): free trackball rotation about ANY axis (full
360 degrees in every direction), wheel zoom, front / back / left / right / top / bottom / 3/4 buttons, auto-spin, a
panel with every part's sizes and labels (green = seller or seller-anchored; orange = guess / render choice).
- Python's built-in server sent .js as text/plain on this PC (headless Chrome console: "Failed to load module
  script"); serve.py sets the types (127.0.0.1 only). Headless screenshots of every view looked at
  (results/23-glb/evidence/viewer-13603-*.png); the first camera distance cut the side and top views: now the camera
  fits the bounding sphere, so the frame stays in view from any angle.
What the model shows honestly: right in the FRONT view (outline, openings, lens size); depth is drawn guesses (5 mm flat
front, 6.24 x 4 mm arms straight back, flat ends). The hinge blocks are hidden inside the arm and front (render choice
3 x 6 x 4 mm inside a 4 x 6.24 mm arm); the real Bristol shows its hinge on the inner side: to decide with the owner.
Not done at first: tests (owner, after the build: "you are waiting for my response, if yes then why?": the tests are part of
building and were done next, without waiting).
Tests (added the same day): the viewer and start-viewer.ps1 first had Bristol's id as their default (a product id in
code, mistake 41): the build now writes results/23-glb/models/index.json (every model whose validation passed) and the
viewer lists it; model unchanged (same hash). tests/test_glb.py B01-B06 (letter B checked unused first; the GLB is read
in Python from its glTF JSON, independently of the JavaScript): B01 valid glTF 2.0 under 3 MB + passed report + index;
B02 7 named parts with labels, no node transform, size = read-back; B03 sizes = ledger (front spans and depth, lenses A x
B, z 0 front face, arms behind the pivot, right lens on -x); B04 every required validation check present and passed; B05
render choices exist with notes and appear as labels; B06 no product name / id in the code or viewer. run_all.py --glb
DIR; cases.json entries. 103 of 103 pass. Planted errors (scripts/23-glb/scenarios_glb.py): report missing -> B01;
labels removed -> B02; lens widened 2 mm -> B03; outward checks dropped -> B04; unknown render choice -> B05: 5 of 5
caught (B06 scans code: not plantable through a data copy).
Still open (owner's decisions): the look of Bristol; hinge visible on the inner side or not; the other 20 EyeBuyDirect
frames; the 8 Zenni frames with photo-cut outlines. The try-on app is not touched (its folder read only).

## 10. Build v2 after the owner's comparison with the shop photos (written after the clock read 15:19:26)

Owner (2026-12-17, screenshots side by side with pl5143_1 / pl5143_2): front matches; missing: nose pads (red), the
two dots on the arm (green), the hinge (purple), the arm print (yellow). His word: "yes fix ... save this mistake and
learning".
- Arm dots: part 9 had MISSED them (its side strip covered only the top 22 %): part 9 re-inspected on the whole frame,
  corrected and re-saved (21-small-details.md 11; G08; mistake 45; docs/06 B 12).
- New pipeline (same layers and patterns): stage 1 scripts/23-glb/make_prints.py (print images from part 9's text with
  Pillow's own bundled font; its font has no square sign, so the square is drawn as an outline) -> results/23-glb/
  prints/; stage 2 the Node build (new strategies in part_strategies.mjs: arm box, dot, star, ellipsoid pad, print
  panel; builder steps addHingeHousings, addArmMarks, addNosePads, addPrint in physical order after the temples);
  stage 3 scripts/23-glb/embed_prints.py (adds the PNG to the GLB: bufferView, image, sampler, texture; idempotent;
  reads back byte-equal).
- Word rules on the ledger's own words (show_fields.py counted them first): hinge housing long / short / none from part
  9's hinge words; arm marks from "N ... dots / stars" (gold or silver); pads only for part 6's "integrated (moulded)";
  the pin head, band and arrow are NOT drawn (pending).
- Render choices added (render-choices.json, no source, labelled in the model): housing 1.2 x 3.0 x 13 (long) / 5 mm
  (short); marks 6 mm behind the arm start, 2.6 mm apart, 1.4 mm dots, 1.8 mm stars, mirrored to the other arm
  (ASSUMED symmetric); pads 4.4 x 10 x 2.4 mm at 35 % of the opening height, see-through grey; print cap height 1.9 mm,
  22 mm behind the arm start.
- Print side: the first panel was on the left arm and rendered MIRRORED. Found by the screenshot, then by the photos:
  the side photo is not mirrored (letters read normally) and shows the print on the far arm with the camera on the
  wearer's left: the RIGHT arm; the "inside" photo is a front-top view with folded arms (text cut by the front's rim),
  where the print is on the image-left = wearer's right arm. The print is now on the right arm; glTF's v = 0 at the
  top was also missed on paper (fixed). Seen in the left-side view: "BRISTOL 54[]19 140 C1" reads correctly on the far
  arm with the front on the left, as in the shop photo (results/23-glb/evidence/viewer3-13603-left.png).
- FOUND, NOT YET CORRECTED (waits for the owner's word): the view label "inside (from behind, slightly above)" (data
  collection, item 6b) is wrong for the EyeBuyDirect photos; part 6 (rear_of_bridge_seen true on 21 EyeBuyDirect
  frames) and part 9 ("seen from behind" on 6 frames; "left / right inner temple" are image sides) rest on it
  (mistake 45; docs/06 B 13).
- Tests: B02 amended (the 7 base parts + named extra parts), B07 new (each extra part only when the data says so;
  print image embedded and equal to the PNG), B06 scans the two new Python stages. 105 of 105 pass.
- Bristol model: 175,676 bytes, 16 parts, all validation checks pass; build + embed repeated: byte-identical.

## 11. Colour check of the circled parts (2026-12-17, written 15:33:53 by the clock)

Owner: "hindge, screw cololur check onces again , means what i have circle check all the colour". Method: median sRGB
(0-255) of small boxes on Bristol's shop photos pl5143_1 / pl5143_2 and on headless viewer screenshots, by
scripts/23-glb/colour_check.py (bright 5 % "p95" for the thin print letters). Each box is saved as a crop and was looked
at to confirm it sits on the part. The shop photos are uncalibrated studio photos: this is a comparison, not a measured
colour. Evidence: results/23-glb/evidence/colour/ (boxes-*.json, colour_check_*.json, crops).

Update (since 10): the view-label correction listed above as "FOUND, NOT YET CORRECTED" was made at the owner's word
and saved at 15:27:21 (21-small-details.md 12, 18-nose-pads.md 11, results/view-label-corrections.json).

Final values (viewer6 screenshots, same camera as viewer4):
- Hinge housing: photo (202,195,188), render (189,189,189). Close; the photo is slightly warm (red minus blue 14),
  the render neutral, because part 8's silver preset is neutral (0.90,0.90,0.90). Not changed (part 8 is saved).
- Arm dots ("screws"): photo (200,198,196) / (200,199,197), render (190,190,190). Close.
- Nose pads: photo (191,190,202) and (203,202,215), see-through blue-grey; render first (226,226,231) / (224,224,229),
  too light. Render choice nose_pads_mm.colour changed [0.78,0.78,0.82] -> [0.56,0.56,0.63] (dated note
  "colour_amended" in render-choices.json); now (196,196,206) / (194,194,204): inside the photo range.
- Arm body (matte black): photo (48,48,57), render (70,70,70). OPEN. Hypothesis "the hemisphere light (2.2), set before
  the studio environment existed, makes the black too light" was TESTED: at 1.0 the arm gave 67, metal unchanged
  (colour_check_render_5.json): the light is not the main cause; change undone. Remaining cause (likely the grey
  studio room's diffuse light on roughness 0.70) is a hypothesis, not tested. Fixing it means changing either the
  viewer environment (also changes the metal) or part 8's black preset (saved part): waits for the owner's word.
- Print letters: photo p95 (190,197,212), render p95 (161,161,161). NOT a fair comparison: in the screenshot the
  letters are about 8 px tall and blur into the black arm; the print texture itself is (235,235,235).

Box mistakes found by looking at the crops (both fixed, dated "amended" notes in the boxes files): the first photo
pad_1 box sat on the white gap beside the pad (all 245); the first render print box took in the background (242).

Without the studio environment (viewer before 2026-12-17's change) the hinge rendered (58,58,58): metal shows only
what it reflects. The try-on app (3D_Specs_try_on) sets no environment map either (grep): app-side, the app folder is
not changed by this project.

Model after the pad colour change: 13603.glb 175,676 bytes, sha256 210b26e3...; build + embed repeated: identical.
Tests 105 of 105 pass.

CORRECTION to section 11 (2026-12-17, 15:55 by the clock, owner's second review): the "nose pads" rows above are WRONG.
The photo boxes sampled the clear demo LENS seen edge-on behind the rim, not the pads; the pads are black ridges of the
front's plastic (moulded). The pad colour change of section 11 is withdrawn (section 12). The other rows stand.

## 12. Second review: moulded pads, curved arm, automatic look check (2026-12-17, written 15:55:27 by the clock)

Owner (about 15:39, screenshots of the model next to pl5143_1 / pl5143_2): "good colour got fixed save your mistake why
you first time did not fix ... and also we had autmation script add this all test case should be pass next time before
buidling any frame . second the shape of the temple arm is not correct , in orignal it is curve but in the 3d it is
stright ... the nose pad is also incorrect it is not other seprate part of nose pad it is attached in that plastic i
think so".

Checked before acting (full-size zoomed crops, work/tmp, deleted after):
- Pads: pl5143_2 x 420-520, y 420-680 and pl5143_1 x 650-720, y 540-840 show a black ridge of the front's plastic running
  down from below the bridge, joined to the rim. The light see-through pieces beside it are the clear demo lenses seen
  edge-on. He is right; part 6's own record already said "integrated (moulded into the front)".
- Arm: in the side photo the lower edge of the near arm dips (x about 950 to 1400, arm about 1.5 times its height near
  the hinge), then the arm bends down to a rounded tip. The model arm was a constant 6.24 mm box. He is right.

Why the colours were wrong the first time (mistakes file, (af) to (ah)): the build was checked only for geometry; no
render was compared with the photos before showing it.

Changes:
1. Pads (render-choices.json nose_pads_mm, dated "amended"): the front's own material; a ridge 3.2 x 18 x 3.6 mm (half
   axes 1.6, 9.0, 1.8) at the nose edge of each opening, centre at 60 % of the opening height from its bottom, set 0.9 mm
   into the front's back face. Size, angle, setback stay NOT MEASURABLE (part 6): RENDER CHOICE, labelled.
2. Arm shape: scripts/23-glb/arm_profile.py traces the near arm in the side photo (dark mask; lowest run at 80 % of the
   object; edges kept only near their straight forecast, so rim / pads / far arm touching the arm are dropped and the
   gaps filled by straight lines; bend = best two-segment fit; edges measured ACROSS the arm). Output = RATIOS only
   (results/23-glb/arm-profiles.json): positions as fractions of front face -> bend and bend -> tip, edge distances as
   fractions of the arm height near the hinge. The build places them on part 4's own arm line (front face -> bend at
   93.76 mm -> tip end) and scales by part 5's arm height (6.24 mm GUESS): no millimetre from pixels. Far arm = mirror
   (ASSUMED). Angled side view: foreshortening not corrected (in the label). Bristol: wave up to 1.50 x the hinge-end
   height; bend at 0.71 of the photo path vs part 4's 0.634 GUESS (part 4 not changed; the profile is mapped per segment).
   Overlay checked by eye (results/23-glb/arm-profile-eye-checks.json, tied to the overlay's sha256). Rejected on the way:
   reference window 10-30 % (fell where the rim covers the arm), a stray far-rim value (GAP rule), and up/down measured
   along pixel columns (negative bottom at the slanted tip: now across the arm).
3. Viewer test options: ?zoom=, ?solo=<part prefix>, ?bare=1, ?bg=<hex> (no effect on normal use).
4. Automatic look check scripts/23-glb/look_check.py: renders the model whole and each part alone with the same camera
   (own local server, headless Chrome, both stopped after); the part's own visible pixels give its render colour;
   the photo colour comes from a box placed by eye in results/23-glb/look-check/<id>-photo-boxes.json (crop saved every
   run). Tolerance 25 per channel (choice, reason in the file: the owner's two errors were off by 144 and about 166).
   Bristol, all PASS: hinge housing 191 vs (202,195,188); dot 192 vs (200,198,196); arm 62 vs (48,48,57); pad 59 vs
   (61,60,65); front 56 vs (47,47,55); print letters 218 vs (206,214,229). Box mistakes caught by looking at crops: the
   front box was first one third white background (moved).
5. One build command, scripts/23-glb/build_frames.py <names>: arm profile -> build -> embed print -> look check -> ALL
   tests; it stops at the first failing step; a frame counts as built only when it ends "ACCEPTED".
6. Tests B08 (moulded pads = front material, set into the front), B09 (arm = its profile at every station, overlay
   checked by eye, wave where the photo has one), B10 (look check ran on THIS GLB and viewer and passed; environment
   present; tolerance fails the two known errors). Planted errors (scenarios_glb.py, now 9 cases incl. B07): 9 of 9
   caught. 108 of 108 tests pass. Build repeated: identical (13603.glb 190,232 bytes, sha256 59a0c7b8...).

Still open: a small nub at the arm tip's end (last station); the arm's top view (no top photo); the other EyeBuyDirect
frames and Zenni need their own photo boxes before the look check can pass for them (said, not done).

## 13. Third review: closed arms; pad top; how the arm check runs every time (2026-12-17, written 16:12:40 by the clock)

Owner (about 16:02, screenshot of the curved arm and shop photos pl5143_2, pl5143_3): "yes now arm shape got corrected how
you did save this the test and checking and this step in the auto test script so everytime it will check before making
any thing / nose pad colour from down attached to specs other part is the black but upper part is white only ... we have
limitation ... if we have one photo of nose pad separate zoom photo then definitely we are able to make as it is / rest
everything is correct and look exact matching ... you need to add one more thing to close the specs".

1. How the arm check runs every time: build_frames.py step 1 = arm_profile.py; test B09 (run by every build and every
   test run) fails a frame whose overlay was not looked at (sha256 in arm-profile-eye-checks.json), whose GLB arm differs
   from the report at any station by more than 0.01 mm, or whose wave disagrees with the photo; planted case "arm height
   off its profile" is caught.
2. Pad top: his observation (upper part white / clear) is not visible in the shop photos (no close pad view): recorded as
   PENDING in render-choices.json nose_pads_mm; drawn all black until a close photo exists. Not changed.
3. Closed arms (scripts/23-glb/fold_planner.mjs; builder step addFold; render-choices.json "fold"):
   - axis: vertical, at the arm's INNER face at the front's back face. Worked out first: with an axis on the outer face
     the arm's thickness swings INTO the front when closed; with the inner face it lands behind the front. The inner side
     is where the hinge housings are seen (part 9).
   - angle: from 90 degrees down in 0.5 steps, the first angle at which no sampled arm point (corners, face centres, edge
     points of every cell; marks, print; housings except for the front) is inside the front slab, a nose pad, the other
     hinge block, or the arm already closed (both directions). Bristol: right arm 87.5 (blocked above by the nose pad),
     left arm 75 (blocked above by the right arm). Order right-then-left is a CHOICE: the photos do not show which arm
     lies nearer the front.
   - the GLB stays open; the plan (axis point, signed angle, part list) is in the frame's extras; the viewer has a
     "Close arms" / "Open arms" button (smooth turn) and ?fold=1.
   - looked at (evidence/viewer9-13603-fold-*.png): front view like pl5143_3: arms cross behind the lenses, tips low, the
     print reads through the image-left lens as in the photo; the EYEBUYDIRECT / CE logo of the other arm is not drawn
     (trademark, as before). From the top the left arm stands out at 75 degrees (needed to clear the right arm).
   - test B11 checks the stored plan independently in Python (no clash at the planned angles; all arm parts listed;
     45-90 degrees) and that the same check finds the clash with both arms forced to 90 degrees. Planted "both arms
     closed flat" caught. 10 of 10 planted cases caught; 109 of 109 tests; build repeatable (13603.glb sha256 2fc27630...
     before the viewer label fix; the GLB is not changed by it).

## 14. Closed-arm text did not match the folded photo: root cause and fix (2026-12-17, written 16:23:17 by the clock)

Owner (about 16:17, screenshot of the closed model next to pl5143_3 with a pink circle on "BRISTO" and a green circle on
"EYEBUYDIRECT CE"): "after close the specs the text is not matching ... find the root cause fix the issue".

Looked at first (pl5143_3 at full size, x 150-1250 and 1150-2250, y 300-800): image-left lens: the wearer's right arm
lies across the top with "BRIST..." and the DROP part of the wearer's LEFT arm crosses IN FRONT of it, cutting the word
after "BRISTO"; image-right lens: the wearer's left arm shows "EYEBUYDIRECT  CE" in full, and the right arm's drop part
passes BEHIND it.

Root causes (two):
1. Fold order: section 13 chose "right arm first" with the note "NOT seen in the photos". Wrong: it IS seen (the
   crossing above). The note was written without zooming the folded photo: the same mistake as the pads (identify on
   the full-size photo before deciding; a "not seen" claim needs the look that would see it). Now left first
   (render-choices.json fold "order_amended"). Plan: left 87.5 degrees (blocked above by the nose pad), right 75.5
   (blocked above by the left arm).
2. The brand words were never drawn: the GLB step had decided "shop logos are NOT drawn (trademarks)", although part 9
   recorded "EYEBUYDIRECT (word only), wearer's left inner temple" + CE. Now drawn where part 9 recorded plain words
   (show_fields.py count: 2 of 29 frames; 15 record "icon + word": NOT drawn, the icon's shape is not recorded; partly
   hidden ones not drawn). make_prints.py writes prints/<id>-logo.png + logos.json; builder step addLogo (same cap
   height and same start behind the arm start as the model print: in pl5143_3 both prints start about 20 mm from their
   hinge, letters the same height, about 27 px); embed_prints.py embeds both panels; the panel turns with its arm.
   Render-choices note on logos amended (dated).

Found on the way: B07 compared the LAST embedded image with the print PNG; with a second panel the last image is the
logo, so B07 failed: images are now found by name (dated in the test).

Checks: look check gained a "fold" option and a "logo" part compared with pl5143_3 with the arms CLOSED: photo
(233,239,245) vs render (245,245,245), diff 12, PASS (7 of 7 parts pass). Looked at (evidence/viewer10-13603-fold-*.png):
"EYEBUYDIRECT  CE" reads normally on the image-right lens at 64-79 % of the frame width (photo 62-75 %); "BRISTOL 54" then
the crossing left arm (photo: cut after "BRISTO", about 2-3 mm earlier along the arm; depends on the hinge GUESS values:
said, not tuned). Tests 109 of 109; planted cases 11 of 11 (new: "brand words panel missing" -> B07); build repeatable
(13603.glb sha256 7e551859...).

## 15. Why the crossing arm still covers the print in the wrong place: root cause, tested (2026-12-17, written 16:32:17)

Owner (about 16:25, closed model vs pl5143_3): the photo shows "BRI" and half of "S, T"; the model shows "BRISTOL 5". "find
the root cause first, don't jump directly to make changes in the code, understand why we keep missing". No model change
was made for this section.

Measured (scratch scripts in work/tmp, deleted after; comparison scale = seller front width 143.82 mm on both pictures:
photo 14.671 px/mm, render viewer10 front 7.697 px/mm), positions in mm from the frame's left outer edge:
- letter columns: photo 'B' 31.9, letter pitch about 1.45 mm, last visible letter part ends 39.5; render 'B' 30.9, the
  SAME pitch (about 1.45), letters visible to 44.3 ("...54"). EYEBUYDIRECT: photo 91.2-106.9, render 91.5-107.4 (same
  pitch); the gap before CE is 1.8 mm in the photo and 3.2 mm in the model (two spaces), CE 2.2 vs 3.0 mm wide (minor).
  So the letters are right; the covering arm is about 5 mm off. Section 14's "2-3 mm, depends on the hinge GUESS" was
  an eye estimate and an untested cause: WRONG.
- top edge of the crossing (drop) arm below the text line: photo slope about 32.4 deg, render 28.3 deg; at 30 mm the edge
  is 4.5 mm below the text line in the photo, 8.1 in the render; its corner with the straight part (= the bend) at about
  42 mm in the photo, 50.7 mm in the render (= part 4's bend: hinge at 139.3 minus l1 88.76).
Hypothesis: the bend position l1 and drop angle are part 4 POPULATION GUESSES (r 0.634 = median of 7 other frames,
tip angle 29 deg), because part 4 classified Bristol's side photo as "angled" and did not measure it.
Test (scripts/23-glb/exp_bend_cut.mjs -> results/23-glb/exp/bend-cut-13603.json; model built in memory, saved model
unchanged, sha256 7e551859 before and after): values taken ONLY from the side photo trace (bend at 0.7101 of the path ->
l1 97.97 mm; drop 32.77 deg); the folded photo pl5143_3 is the hold-out. Text visible before the covering arm (exact
triangle cut of the closed first arm on the text line, orthographic):
  a) part 4 guesses (88.76, 29.0): 15.9 mm (cover at 43.93 = the render's 44.3: the calculation reproduces the render)
  b) side-photo angle only (88.76, 32.77): 16.5 mm
  c) side-photo bend + angle (97.97, 32.77): 7.8 mm
  hold-out photo: 7.6 mm
Result: hypothesis supported; the BEND POSITION is the main cause (the angle alone does not fix it). The drop angle
from the side photo (32.8) also agrees with the folded photo (32.4), measured independently.

Why we keep missing (process, not one value):
1. The model joins the frame's OWN photo shape (arm wave) to an arm skeleton made of POPULATION GUESSES (bend, drop,
   height). Section 12 even wrote "bend at 0.71 of the photo path vs part 4's 0.634 GUESS (part 4 not changed; the profile
   is mapped per segment)": the disagreement was recorded but hidden by mapping, not told plainly to the owner.
2. The automatic look check compares COLOURS only. No check compares positions or shape with the photos in mm, so
   every geometric miss passes all tests and is found only by the owner's eye, one view at a time.
3. Causes were given from eye estimates without a test (section 14).

## 16. Review of section 15 checked by test (2026-12-17, written 17:22:13 by the clock)

The owner pasted a review of section 15 ("the bend explanation is plausible but the report overstates what the test
proves") and said "don't blindly accept, test by yourself". Each point, checked:

1. "The hold-out photo was already used": CORRECT in part. pl5143_3 set the fold order (section 14), which decides
   which arm crosses; it was not used to fit the bend. It is a CHECK photo, not a clean hold-out.
2. "The views don't match; the source is an inside view from behind": the view description is WRONG (that is the old
   label, corrected today: results/view-label-corrections.json, front-top view with folded arms). The projection concern
   is RIGHT and mattered: with the guessed bend, tilting the camera 0 -> 20 degrees alone changed the letters mostly
   visible from 9 to 3. Photo elevation measured independently of the arms: front height / width 0.3085 in pl5143_3 vs
   0.3058 in the straight front photo pl5143_0, same width (2110 vs 2109 px): elevation about 0 (within about 8 degrees).
3. "Text start 31.9 vs 27.4 vs 30.9 conflict": CORRECT. 30.9 came from a close perspective camera (fov 35, about 23 cm);
   with a near-flat lens (fov 8) the model's 'B' starts at 28.2-28.9 mm vs the photo's 31.9: a real offset of about
   3 mm. Not the hinge: the hinge housing STARTS at 12.1-12.3 mm in the render and 12.7 mm in the photo. So the print
   start render choice (22 mm behind the arm start) is about 2.7 mm short. (Also seen: the housing shows about 8 mm long
   vs about 4.4 mm in the photo: the 13 mm "long" housing choice is too long; not part of the cut.)
4. "The bend case also changed the fold pose (75.5 -> 70)": CORRECT. Now varied separately, and found: with the photo
   bend, 75.5 degrees is physically impossible (the arms pass through each other; planner limit 69-70).
5. "One text line is only a proxy": CORRECT. Replaced by per-letter pixel measurement.

Test v2 (model NOT changed; real 13603.glb sha256 7e551859 throughout): scripts/23-glb/exp_bend_variants.mjs builds 8
variants in results/23-glb/exp/variants/ (bend 88.76 / 97.97 x drop 29.0 / 32.77 x second-arm angle 75.5 / 70, first arm
fixed at 87.5; clash-free flag per pose); scripts/23-glb/exp_text_cut.py renders each in the viewer (test options
?models, ?fov=8, ?tilt) at -5, 0, +5 degrees, prints alone on black for letter masks, and measures every letter's
visible share; the photo with the same definitions (letter height share). Results (results/23-glb/exp/text-cut-13603.json,
shots in exp/text-cut-shots/):
- photo: B 0.92, R 0.96, I 0.92, S 0.92, T 0.50, next letter 0.17 visible; last visible part ends 39.5 mm.
- guessed bend, all 12 renders (both drops, both poses, three tilts): 7-12 letters mostly visible, last 43.6-47.0 mm.
- photo bend, all 12 renders: 5-6 letters mostly visible, last 34.3-37.7 mm.
Conclusion: the bend position is the DOMINANT cause, robust to drop angle, fold pose and camera tilt (each moves the
cut about 1.5 mm at most); a SECOND, smaller cause is the print start (about 2.7 mm early), which explains why the
photo-bend renders cut about 3 mm before the photo. 97.97 mm stays a PHOTO-DERIVED ESTIMATE (angled side view,
foreshortening not corrected), not a measured distance. Still pending the owner's word: applying the bend / drop from
the side photo (labelled), the print start, the housing length, and a shape check in the look check.

## 17. Fix applied: arm skeleton, print start, housing, brand word, shape check (2026-12-17, written 17:58:50)

Owner: "yes do it check all the dependency before making changes anything, don't blindly make changes in the code".

Dependencies found first (grep of every reader): the arm skeleton was read by (1) the straight and the profiled arm,
(2) #arm(s).line -> hinge housing, arm marks, print, logo, (3) the fold axis (inner face x only), (4) validator.mjs
(length = seller L, read from part 4's record), (5) exp_bend_cut.mjs / exp_bend_variants.mjs (set the bend on the
record). Also found: make_prints.py was NOT in build_frames.py (a print/logo change reached a build only by hand).

Changes:
1. ONE skeleton source, FrameModelBuilder #skeleton(s), read by every arm reader: part 4's record by default; with an
   accepted side trace the drop angle from the photo (arm_profile.py "skeleton": bend fraction 0.7101, drop 32.77) and the
   length to bend FITTED on the folded photo when results/23-glb/fold-photo-fit.json has it, else the side-photo estimate.
   Report "arm_skeleton" per arm; validator checks the BUILT line's length (= seller L, passes). The experiments remove
   the skeleton from their inputs (exp_bend_cut reproduces its recorded result byte for byte).
2. Measured with the matched camera BEFORE fitting (geo probe): the hinges agree within 0.7 mm; the crossing arm's top
   edge has the photo's slope but sits about 1.9 mm too far, so the side-photo l1 (97.97, angled view) is about 2 mm long;
   both prints start about 3.85 mm too close to their hinges (print 3.86, brand word 3.83 along the arm); the housings
   show about 3 mm too long on both arms.
3. Render choices (dated amendments): print start 22.0 -> 25.85 mm (both prints); "long" hinge housing 13.0 -> 10.0 mm;
   text colour [235,235,235] (no evidence) -> [233,239,245] (folded-photo letters; the side photo's letters are bluish-white
   too); brand word drawn with ONE gap and at the frame's lengths.
4. l1 FIT (exp_l1_fit.mjs / .py, variants 88.76 to 97.97, results/23-glb/exp/l1-fit/fit.json): 95.0 mm gives first letter
   +0.41 and cut +0.32 mm. Recorded in fold-photo-fit.json with its method. 3.0 mm (3 %) shorter than the side-photo
   estimate, 6.2 mm longer than part 4's population guess.
5. Measurement definition fixed on the way (text_measure.py): the render first used whole-letter ends for "last visible"
   (jumps by letters) while the photo used the visible part; both now use visible pixels.
6. Brand word: with a fair camera the font drew "EYEBUYDIRECT" 13.6 % wider than the frame's narrow logotype (17.88 vs
   15.74 mm; the earlier "same pitch" came from the close perspective camera: WRONG); word / gap / CE lengths (15.74 /
   1.78 / 2.18 mm) are fitted values in fold-photo-fit.json ("brand_word_layout_mm"), drawn by make_prints.py (a hand list
   of CE proportions first put in the code was moved to that data file).
7. Look check SHAPE step (look_check.py "geometry", text_measure.py): print and brand word with the arms closed, near-flat
   camera (fov 8, tilt 0), first letter and last visible pixel vs the folded photo, 1 mm. Test B10 requires every listed
   shape check to run and pass; B09 checks the skeleton (photo drop, fitted l1); planted "arm skeleton back to the
   guess" caught. build_frames.py now starts with make_prints.py.

Results: print first 32.31 vs 31.90 (+0.41), cut 39.85 vs 39.53 (+0.32); brand word first 91.51 vs 91.20 (+0.31), end
110.86 vs 110.90 (-0.04); all 7 colour parts pass (print 22, logo 8). 109 of 109 tests; planted 12 of 12; build repeatable
(13603.glb sha256 05088aa3...). With part 4's guessed bend the same shape check gives cut +5.96 mm: it fails, as it must.

Honest limits: l1, print start, housing length and brand word lengths are FITTED on the folded photo pl5143_3 (the only
flat view): that photo now guards them (regression), it does not validate them; the side photo supports the drop angle
(32.8 vs 32.4 deg on the folded photo). The fitted values are Bristol's; other frames use the side-photo estimate (l1)
and the shared render choices unchecked.

## 18. Owner's confirmation and the new-frame rule (2026-12-17, written 22:10:50 by the clock)

Owner (about 22:08, screenshots open and closed): "yes buddy it is now working fine as it, save this finding and mistake
and also add the automation test script so that whenever new spec build this test case should pass".

- Findings and mistakes: sections 15-17 here; mistakes file (al)-(an); memory/build-only-through-pipeline.md updated.
- Gap found before adding anything: B10 checks only the shape checks LISTED in a frame's box file, so a new frame with
  none would pass silently. New test B12: a frame with a folded-arm photo (results/view-label-corrections.json:
  EyeBuyDirect "inside" label = folded front-top view, 21 frames) and a drawn print / brand-word panel must list a
  closed-arm shape check for each panel, or a written reason (geometry_not_checkable); the rule's own planted case
  (no entries) is found. Frames without a folded photo (the 8 Zenni) are not covered by it (said).
- Every new frame therefore stops in build_frames.py until: photo boxes placed by eye, arm-profile overlay checked by
  eye (B09), shape checks listed and passing within 1 mm (B10, B12). 110 of 110 tests; Bristol ACCEPTED.

## 19. Evidence register GLB-F1 to GLB-F14 (2026-12-17, written 22:12:33 by the clock)

Owner (22:12): "make sure save with evidence with reason of why, so that in future new data set we know why this test
case we have written". One block per rule. Read it BEFORE changing any of these rules or their tests: each block says
what went wrong without it, the evidence, the test that guards it, and what new evidence may change it.
Picture evidence: results/23-glb/evidence/register/ (made by scripts/23-glb/evidence_crops.py; index.json says what each
crop shows). Shop photos are INTERNAL R&D ONLY.

GLB-F1. The viewer lights metal with a reflection environment (studio room, PMREM).
Why: without one, metal reflects nothing and renders dark grey: silver hinge 58,58,58 against the photo's 202,195,188.
Evidence: evidence/colour/colour_check_render.json (58) vs colour_check_render_env.json (189); crop register/hinge-colour-side.png.
Guarded by: B10 (fails if the viewer has no "scene.environment"; the 58 vs 202 case is a planted failure in B10).
Change only if: a measured lighting setup replaces the studio room; the try-on app needs the same (app-side, not done).

GLB-F2. Every visible part's colour is compared with the shop photo before a model counts as built (look check).
Why: the first models were shown after geometry checks only; dark metal and wrong pads were found by the owner's eye.
How: part rendered alone with the same camera -> its own visible pixels; photo box placed by eye on a zoomed crop (crop
re-saved every run); pass if every channel is within 25. Tolerance reason: the owner's two errors were off by 144 and
about 166; 25 is a choice that separates them from a right material, not a measured limit.
Evidence: look-check/13603.json (7 parts pass), look-check/13603-photo-boxes.json; section 11-12.
Guarded by: B10 (look check ran on THIS GLB and viewer by sha256 and passed). Change only if: calibrated photos exist.

GLB-F3. Moulded nose pads are part of the front: front material, set into the front's back face.
Why: they were drawn as separate see-through grey blobs, and a colour "fix" sampled the clear LENS edge believing a note.
Part 6's own record already said "integrated (moulded into the front)".
Evidence: register/pad-side.png, register/pad-threequarter.png; render-choices.json nose_pads_mm "amended".
Guarded by: B08 (pad material = front material, not see-through, reaching into the front); planted case caught.
Open: owner says the pad's UPPER part looks white / clear; not visible in the shop photos; needs a close pad photo (pending).

GLB-F4. The arm's side shape comes from the side photo (arm_profile.py), as ratios only, used only after its overlay
was looked at.
Why: the model arm was a straight box; the real arm's lower edge dips and the arm bends down to a rounded tip.
How: near arm traced (lowest dark run, edges kept near their straight forecast, gaps filled, measured across the arm);
heights as ratios of the hinge-end height, scaled onto the model's own arm; no millimetre from pixels.
Evidence: register/arm-wave-side.png; evidence/arm-profile-13603.png (overlay); arm-profile-eye-checks.json (sha256).
Guarded by: B09 (GLB heights = report at every station, wave where the photo has one, overlay eye-checked by sha256);
planted "arm height off its profile" caught. Change only if: a true side view or a measured arm exists.

GLB-F5. Closed arms turn about a vertical axis at the arm's INNER face at the front's back face; each angle is the
largest from 90 degrees down at which nothing passes through anything.
Why: worked out before coding: an axis on the outer face swings the arm's thickness INTO the front; the inner side is
where the real hinge housings are. Arms must not pass through the front, the pads, the other hinge or each other.
Evidence: fold_planner.mjs; build report "fold" (left 87.5 blocked by the nose pad, right 72.5 blocked by the left arm).
Guarded by: B11 (independent Python re-check of the stored plan; forcing both arms to 90 finds the clash); planted case.
Change only if: hinge geometry is measured (the pivot is a part 3 GUESS).

GLB-F6. The wearer's LEFT arm folds first (nearest the lenses).
Why: first set "right first, not seen in the photos" without zooming: WRONG. The folded photo shows the left arm's drop
crossing IN FRONT of the right arm's print and the right arm's drop passing BEHIND the brand word.
Evidence: register/folded-crossing.png, register/folded-brandword.png; render-choices.json fold "order_amended".
Guarded by: the shape check (GLB-F11): with the wrong order the print would not be cut. Change only per frame, with
its own folded photo.

GLB-F7. A brand recorded by part 9 as plain words is drawn as text on the named inner arm, with its plain compliance
marks; icons are not drawn.
Why: "EYEBUYDIRECT CE" was missing although part 9 recorded it; a blanket "no logos" choice had dropped recorded data.
Count first (show_fields.py): "(word only)" on 2 of 29 frames; "icon + word" on 15 (icon shape not recorded: not drawn).
Evidence: register/folded-brandword.png; prints/logos.json; make_prints.py.
Guarded by: B07 (logo panel only for plain words, on the named side, image embedded and equal to its PNG; images found
by NAME); planted "brand words panel missing" caught.

GLB-F8. The arm skeleton (where it bends, how far the drop turns down) has ONE source read by every arm reader.
Why: the bend came from part 4's population GUESS (l1 88.76 mm, median of 7 other frames), so the closed arm covered
the print 5 mm off. Bristol's own side photo gives bend at 0.7101 of the path (l1 97.97, angled view) and drop 32.77 deg;
the folded photo's flat view fits l1 = 95.0 mm (98 was 3 % long). The drop is supported twice (side 32.8, folded 32.4).
Readers that must agree: the arm itself, hinge housing, marks, print, logo, validator (length = seller L).
Evidence: exp/bend-cut-13603.json, exp/variants.json + exp/text-cut-13603.json (24 renders: guessed bend 7-12 letters
visible, photo bend 5-6, photo 5), exp/l1-fit/fit.json; fold-photo-fit.json; sections 15-17.
Guarded by: B09 (skeleton from the photo when the trace is accepted; l1 = the fit; drop = the side photo); planted
"arm skeleton back to the guess" caught; the shape check fails by 5.96 mm with the guess.
Change only if: a measured bend, or a better flat view, exists. The fitted l1 is Bristol's; other frames use the
side-photo estimate.

GLB-F9. Print start 25.85 mm behind the arm start; "long" hinge housing 10 mm; text colour 233,239,245.
Why: on the folded photo (arms flat to the camera) BOTH prints started about 3.85 mm further from their hinge than the
model (3.86 and 3.83 mm along the arm); the housings showed about 3 mm too long on BOTH arms (5.5 / 4.8 vs 7.6 / 8.2 mm
visible); the neutral text colour had no evidence and the photo letters are bluish-white on both photos.
The side photo cannot give the print start in mm: its camera stands in front, so the far arm shrinks toward the back
(by its proportions the start would be about 38 mm, the folded photo shows about 28).
Evidence: register/folded-hinge.png, register/side-far-hinge-print.png; render-choices.json "start_amended",
"long_amended", "text_colour_amended".
Guarded by: the shape check (print first letter within 1 mm) and B10 colour. These are FITTED on Bristol; other frames
use them unchecked.

GLB-F10. The brand word, gap and CE mark are drawn at the lengths seen on the frame (15.74 / 1.78 / 2.18 mm).
Why: with a fair camera the default font drew the narrow logotype 13.6 % wider (17.88 mm) and the CE 3.0 mm wide; the
word's first letter was 2.3 mm off. (The earlier "letter pitch matches" came from the close perspective camera: WRONG.)
Measured values are DATA (fold-photo-fit.json "brand_word_layout_mm"), never constants in code.
Evidence: register/folded-brandword.png; look-check/13603.json logo_closed letters.
Guarded by: the shape check (brand word first and last within 1 mm).

GLB-F11. SHAPE check: with the arms closed, where each text starts and where it is cut, against the folded photo,
within 1 mm.
Why: every colour check passed while the print was cut 5 mm off; only the owner's eye found it.
How (each part of this was a mistake once): near-flat camera (fov 8) because the close camera's perspective moved
positions by about 3 mm; level camera because the folded photo is level (front height / width 0.3085 vs 0.3058 on the
straight front photo); camera tilt alone changed the visible letters from 9 to 3, so it must match; the SAME definition on
both pictures (visible pixels; the render first used whole-letter ends); positions on the comparison mm scale (frame
width = seller 143.82 mm). Tolerance 1 mm: the error it must catch was 5 mm; letter pitch is about 1.45 mm.
Evidence: text_measure.py, look_check.py "geometry", look-check/13603.json (print +0.41 / +0.32, brand word +0.31 /
-0.04 mm); evidence/viewer11-13603-fold-front-flat.png; sections 16-17.
Guarded by: B10 (every listed shape check ran and passed). Values fitted on this photo are only GUARDED by it, not validated.

GLB-F12. Every new frame must list the shape checks it can have.
Why: B10 checks only the shape checks LISTED in a frame's box file; a new frame with none would pass silently.
Rule: a frame with a folded-arm photo (view-label-corrections.json: EyeBuyDirect "inside" = folded front-top view, 21
frames) and a drawn print / brand word lists a closed-arm shape check per panel, or a written reason in
geometry_not_checkable. Frames without a folded photo (8 Zenni) are not covered: said.
Guarded by: B12 (with its own planted case: no entries -> found).

GLB-F13. Models are built only with build_frames.py: print images -> arm profile -> build -> embed -> look check ->
all tests; it stops at the first failing step.
Why: owner, twice: "all test case should be pass ... before building any frame"; make_prints.py was first outside the
command, so a print / logo change reached a build only by hand.
Evidence: build_frames.py; memory/build-only-through-pipeline.md. Guarded by: B10 (look check on this exact GLB).

GLB-F14. Embedded images are found by NAME (print_<id>, logo_<id>), never by position.
Why: B07 compared the LAST image with the print PNG; with a second panel the last image became the logo and B07 failed.
Guarded by: B07 (both images equal their PNGs).

Process lessons behind these rules (mistakes file (af)-(an)): identify a part on the full-size photo before sampling it;
a "not seen" note needs the look that would have seen it; measure in mm on both pictures before naming a cause; match
camera and definition before comparing; vary one factor at a time; put fitted values in data files, labelled FITTED.
