Status: FINISHED 23:15:12

# 10. Build 3D models from shop photos and measure the error

Item 10 of the eyewear-reconstruction research. Started 2026-12-13 at 22:49:52 (lead's clock read);
agent's first clock read 22:50:39. E: free at the start: 9,421,082,624 bytes (read 22:52:54).
Input: `data/shop-frames/` (19 real frames, real studio photos, listed sizes; INTERNAL R&D ONLY, no
photo or crop of one goes into any document). Code: `scripts/10-shop-build/`. Results:
`results/10-shop-build/`. Log: `logs/10-shop-build.log`.

## S. Summary (simple, short)

**What was done.** 3D models (GLB) were built for the 13 TEST frames from 2 shop photos each (front
and side) and ONE listed number, then measured with r21's measure.py and compared with the shop's
listed sizes. Fully automatic: nothing was set by eye on any frame. Code frozen at 23:09:44 (SHA-256 in
`results/10-shop-build/freeze_sha256.txt`), test run once, 23:09:53 to 23:10:59. MEASURED.

**Main way (F): scale from the shop's total front width.** 10 of 13 built. 3 FAILED (all Zenni): the
front touches the photo's side edge, so its width cannot be measured.
- Lens width A (boxed): median error 3.95 mm, worst 5.67. Within 0.5 mm: 0 of 13. Within 1 mm: 0. Within 2 mm: 0. Always too small.
- Bridge DBL (boxed): median 0.95, worst 1.68. Within 0.5: 2 of 13. Within 1: 6. Within 2: 10.
- Lens height B (boxed): median 2.10, worst 4.55. Within 0.5: 1 of 13. Within 1: 1. Within 2: 5. Always too small.
- Temple (ISO length): measured on 8 of 13 (all EyeBuyDirect). Median 6.01, worst 9.45. Within 0.5 / 1 / 2 mm: 0 of 13.

**Second way (C): scale from the shop's A + DBL.** 13 of 13 built.
- Front width W: measured on 10 (3 Zenni fronts cut by the photo edge). Median 10.11 mm, worst 13.63. Within 0.5 / 1 / 2 mm: 0 of 13. Always too big.
- Lens height B (boxed): median 0.74, worst 2.78. Within 0.5: 5 of 13. Within 1: 10. Within 2: 12.
- Temple: measured on 8 of 13. Median 9.20, worst 17.19. Within 0.5: 0. Within 1: 1. Within 2: 1. Always too long.
- For information only (NOT independent, because A + DBL was the input): A boxed median 0.74, worst 1.76 (5 / 9 / 13 of 13 within 0.5 / 1 / 2 mm); DBL boxed median 0.71, worst 1.72 (5 / 9 / 13).

**The main finding: the shop's front width does not fit its other sizes.** In the photos, the listed
A + DBL and the listed B agree with each other (way C: B within 1 mm on 10 of 13). The listed front
width does not: with it as the scale, every lens comes out 2.6 to 5.7 mm too small (way F). With
A + DBL as the scale, the front comes out 4.7 to 13.6 mm wider than listed. For 4 of the 5 Zenni test frames
the listed width is only -1 to +4 mm more than 2A + DBL. A full-rim front must be wider than that by
both outer rims, so this "frame width" cannot be the full outer width (JUDGEMENT, simple geometry).
Which listed number is wrong, or measured in another way, cannot be told without a caliper.

**Time and files (MEASURED).** Build 0.3 to 6.1 s per frame (median about 2.3 s), against the limit of
10 minutes. GLB 1.69 to 2.51 MB, 69,424 to 103,736 triangles (limits 3 MB and 150,000). All 23 GLBs
(10 F + 13 C) load in three.js r160, each with 11 named, labelled parts, 9 anchors and the asset extras.

**Per shop.** EyeBuyDirect (8 test frames, large 2400 x 1200 photos): every frame built in both
ways; temple measured on all 8. Zenni (5 test frames, small 1200 px photos cropped tight): 3 of 5 fail
way F, and the temple was measured on 0 of 5, because the fronts are cut at the photo edges.

**Item 1 limits: 0 of 13 test frames pass**, in either way. Every frame fails at least one of A, B or
temple. Time, file size and parts pass on all 23 built models.

**What failed and why.**
1. The scale from one listed number is only as good as that number. The shops' front width
   disagrees with their A + DBL and B by about 5 to 10%.
2. The temple uses a scale carried from the front photo to the side photo through the frame
   height. It also assumes a flat (orthographic) side camera. Perspective is SEEN: the far temple
   looks shorter. So the temple comes out 0.6 to 17.2 mm wrong (median 6.0 in way F, 9.2 in way C).
3. Zenni photos are cropped tight: fronts touch the edges, so W and the temple could not be
   measured. The system flagged these itself.
4. The system did NOT flag the large lens errors in way F. It cannot see that the listed width is
   inconsistent, so those are silent failures.

**Limits of this evidence.** These are real studio photos of real frames. But the cameras are
unknown (assumed near-orthographic), the photos are retouched, and the listed sizes are whole mm.
ISO 12870 also allows ±0.5 mm against the marking. So these numbers judge errors down to about 1 mm,
NOT item 1's ±0.5 mm. Each model is scaled from one listed number that may itself be measured
another way. The groove allowance (0.5 mm per side) is a JUDGEMENT value. The 3D shape was never
checked against a 3D truth (none exists). Gate 4 (held-out views) was not run. The three-quarter
view was not used. Depth, wrap and temple spread are INFERRED, not measured. Every part is labelled
INFERRED, because each comes from one photo only (item 4's rule for MEASURED needs 2 views).

## P. Protocol, fixed before any build

Time: written between 22:54:50 (split made, clock read) and 22:59:23 (first build started, clock
read in the log). An earlier draft of this heading said "fixed at 22:58, saved 22:58:30": those two
times were NOT clock reads (my estimate), so they are replaced by the two clock reads around them.

What I looked at before fixing this (honest record): between 22:50:39 and 22:54:50, before the split existed, I
looked at the Bristol front and side photos in full and at contact sheets of all 19 front views and
all 19 side views (scratch files in `work/10-tmp/`, to understand the data: backgrounds, crops,
which side the front is on). Bristol turned out to be a TEST frame. I did not build or measure
anything on any frame before this section was saved. From now on, settings are changed only from
results on TUNING frames.

**P.1 Split (MEASURED, `results/10-shop-build/split.json`, `scripts/10-shop-build/split.py`).** The 19
folder names sorted, `random.Random(20261214).shuffle`, first 6 = TUNING, other 13 = TEST.
- TUNING (6): zenni-4417721, zenni-125221, zenni-2010621, ebd-november-matte-black-19161,
  ebd-romy-black-21070, ebd-spencer-black-21053. (3 Zenni, 3 EyeBuyDirect.)
- TEST (13): ebd-morla-black-21868, zenni-2018921, ebd-jasmine-black-22401,
  ebd-bristol-matte-black-13603, zenni-220421, zenni-2030321, ebd-hubris-matte-black-19037,
  ebd-aura-jet-black-18089, zenni-2025621, zenni-4444921, ebd-tower-black-20717,
  ebd-surrey-burgundy-23893, ebd-effect-black-22005. (8 EyeBuyDirect, 5 Zenni.)
- After tuning, every script is frozen (SHA-256 recorded in T) and run ONCE on the 13 TEST frames.
  A test frame that fails counts as a fail. Nothing is re-tuned after a test result is seen.

**P.2 Scale.** Variant F (main): the build gets ONE listed number, the total front width W. Mm per
pixel in the front photo = W / (front mask's horizontal extent in pixels). Judged: A, DBL, B, temple.
Variant C (second, labelled): mm per pixel = (A + DBL) / (distance between the two opening box
centres in pixels) (the boxed centre distance c is the same for visible and boxed boxes). Judged: W,
B, temple. A, DBL, B and temple are never fed into variant F; W, B and temple never into variant C.
If the front mask touches the photo's left or right edge, W cannot be measured: variant F FAILS for
that frame (counted), variant C still runs.

**P.3 Measuring.** A, B, DBL and front width are measured on every GLB by r21's `measure.py` `dims()`
(imported unchanged from `try-ON/scripts/frame3d/`; only loading). Error = model minus listed, mm.
- The listed sizes are whole millimetres and ISO 12870 allows a real frame ±0.5 mm against its
  marking, so a perfect model can still show up to about 1 mm "error". These numbers judge errors
  down to about 1 mm, NOT item 1's ±0.5 mm.
- measure.py measures the VISIBLE opening (A visible, B visible, DBL visible). Shops list the BOXED
  lens size in the groove. Groove allowance fixed now: 0.5 mm per side, so A boxed = A visible + 1.0,
  B boxed = B visible + 1.0, DBL boxed = DBL visible - 1.0 mm. JUDGEMENT value: no measured source
  exists in this project (`research/04-parts-map.md` says "INFERRED from a standard value until a
  measured source exists"; r21 and r22 give no number). Never fitted to the errors; not changed in
  tuning. The headline error uses the boxed values (the same thing the shop lists); visible values
  are reported beside them.

**P.4 Temple length (ISO overall length of side, from the hinge axis to the end, straightened).**
From the side photo: the near temple is traced from its tip toward the front (at the tip end the
lowest run of frame pixels in the column, then always the run nearest the previous one; stop where
the run merges with the front). The traced centre line plus a straight piece forward to the front's
outer surface column is the "temple from the front surface"; minus h0, the distance from the front
surface to the hinge axis, INFERRED 6.0 mm (JUDGEMENT, no source; may be changed only in tuning, at
most 3 tries). Scale carried from the front photo by the frame's vertical height: H (mm) = vertical
extent of the front mask in the front photo times the front scale; in the side photo, H (px) =
vertical extent of the frame pixels in the band of the first 6% of the mask's width from the front
end (the near rim). Side mm per px = H mm / H px. If the side photo's front is cut by the photo
edge vertically or the trace finds fewer than 30 columns, temple = "not measured" (counted as a
fail for temple). Added at about 22:59, before the first build (first build started 22:59:23 by
the log's clock read; an earlier draft of this line said "23:10", a time NOT read from the clock,
corrected): if the front end of the side photo touches
the photo's side edge (the front surface is cut off, as SEEN in several Zenni side photos on the
contact sheet), temple = "not measured" too (its value is only a lower bound; reported, labelled,
counted as not measured). The model's temple is built along this same line, so the temple number is the
side photo's measurement carried into the model; measure.py's own temple number (r21's L15 rule,
not ISO) is reported beside it for information only.

**P.5 Views and cameras.** Camera model: near-orthographic, one scale per photo (JUDGEMENT: studio
product shots, cameras unknown, no calibration object). This is known to be only approximate: in
EyeBuyDirect side photos the far temple looks shorter than the near one (SEEN), which is perspective.
Used views: front (outline, openings, scale) and side (temple path, temple height). The three-quarter
view is NOT USED for geometry in this version: its camera angle is unknown and no honest way to
estimate it was available in the time (deviation from the brief, stated here before any run). The
EyeBuyDirect inside view and the Zenni extra views: gate 4 (held-out silhouette check) is NOT RUN,
because their cameras cannot be estimated honestly (unknown angle, distance and lens).

**P.6 Automatic.** No input set by eye on any frame. Segmentation: darkness = background level
(median of the photo's border pixels) minus the darkest colour channel; threshold by Otsu on the
darkness, at least 40; small specks and small light holes (highlights) cleaned by fixed rules.
Openings: background regions enclosed by the frame, the largest one each side of the middle,
closed with a disk of 4 mm radius (fills temple pieces seen through the opening). Any of these
may be changed only on TUNING frames, at most 3 tries per idea (rule 25).

**P.7 Model and limits.** Front = outer region minus openings, extruded flat (wrap NOT measured,
INFERRED flat), depth INFERRED 5.0 mm (JUDGEMENT), split into rim_R, bridge, rim_L at the openings'
inner edges; lenses = openings, 2.0 mm thick; temples = tubes along the side-photo line, at
x = ±(half front width - 1.5 mm), width INFERRED 3.0 mm, height from the side photo; hinges and nose
pads = small blocks, INFERRED (D10's rule: placed by rule, labelled). GLB per item 8's contract
where possible: metres; +Y up; front +Z; temples -Z; +X = wearer's left; origin at the bridge's
nose-rest point (bridge centre, lowest frame point of the bridge, middle of the depth); named parts;
labels MEASURED / INFERRED in node extras; anchor nodes. Limits (item 1): A and DBL ±0.5 mm (and the
honest "about 1 mm" reading), B ±0.5 mm, temple ±2 mm, at most 10 min per frame, GLB at most 3 MB
and 150,000 triangles. Every GLB is loaded with three.js r160 (GLTFLoader) in Node.

**P.8 Pictures.** For every test frame: an overlay of the model's front outline (read back from the
GLB) on the front photo, and of the temple line on the side photo, in `results/10-shop-build/`. I
look at each one I report on (label SEEN).

## T. Tuning work (6 TUNING frames only; times from the log's clock reads)

Every try ran both on all 6 tuning frames (tries 1 to 7 and final). Errors and overlays of tuning
frames only were looked at. Folders `results/10-shop-build/tune1` to `tune7` keep the JSON files only
(GLBs and pictures deleted, see C); `tune_final` is complete.

**T1. Try 1 (22:59:23 to 22:59:34), the protocol as written, variant F only.**
- Results: GLB 3.6 to 4.6 MB and 150,756 to 190,732 triangles (over the 3 MB / 150,000 limits).
  zenni-125221 FAILED (front cut by the side edge, the protocol's rule). A boxed -1.2 to -5.9 mm.
  Label: MEASURED (`tune1/set_tuning_F.json`).
- SEEN on the zenni-4417721 overlay: the opening outline had round bulges reaching the photo's top
  edge. Cause (a bug, not a setting): OpenCV's closing treats the outside of the picture as foreground
  when eroding, so a closing near the edge sticks to the edge.

**T2. Try 2 (23:00:27 to 23:01:24), three bug fixes, both variants.**
- Changes:
  - each opening is padded with background before the closing;
  - the mesh grid goes from 0.4 to 0.6 mm, for the file limits;
  - the hinge block was 0.8 mm wider than the temple and stuck out past the front width.
- Results: GLB 1.8 to 2.4 MB, 74,576 to 99,028 triangles.
- Variant C showed the W conflict already on tuning frames: W +6.8 to +14.7 mm, while A and B
  were within about 2 mm. Variant F: A always short (-1.3 to -6.2). MEASURED (`tune2/`).
- SEEN on the Romy overlay: the temple trace followed the FAR temple, because the far temple's
  tip is the extreme column. That gave +13 to +29 mm.

**T3. The temple-start idea, 3 tries (rule 25).**
- Try 3 (23:02:35): start at the lowest frame pixel near the tip end. On Spencer the trace was too
  short.
- Try 4 (23:04:10): the start must lie in the largest connected region. Spencer still failed.
  Looked at: the lowest pixel was a soft shadow touching the tip.
- After 3 tries the idea was dropped and the method changed (T4).

**T4. New idea "dark core", 2 tries.**
- Try 5 (23:06:11): the start pixel must be a core frame pixel (darkness at least 0.7 x the median
  darkness of the mask). Also, the traced line is extended along its own direction to the end of the
  tip (the rounded end is not one column run). SEEN on Spencer: the trace now runs to the tip, but
  the near-rim band height included the shadow under the rim (temple -21.7 mm).
- Try 6 (23:06:54): the band height in the side photo and the frame height in the front photo count
  only core pixels.

**T5. Try 7 (23:07:52), edge rules.**
- Changes:
  - "touches the edge" now means within 3 px (JPEG edges);
  - if the front photo touches the top or bottom edge, the frame height H that carries the scale to
    the side photo is unknown, so temple = "not measured" (SEEN: all 3 Zenni tuning fronts have frame
    pixels on row 0).
- Judge: in variant C, W = "not measured" when the front touches the side edge.

**T6. Final tuning run (23:09:10 to 23:09:33) with the code that was then frozen (23:09:44).**
Variant F (6 frames, 5 built; zenni-125221 FAILED, front cut):
- A boxed: median 4.80, worst 6.19; within 0.5 / 1 / 2 mm: 0 / 0 / 1.
- DBL boxed: median 0.41, worst 1.02; 3 / 4 / 5.
- B boxed: median 2.43, worst 4.11; 1 / 1 / 1.
- Temple: 3 measured, median 7.38, worst 13.04; 0 / 0 / 0.

Variant C (6 built):
- W: 5 measured, median 10.11, worst 12.67; 0 / 0 / 1.
- B boxed: median 0.94, worst 2.04; 1 / 3 / 5.
- Temple: 3 measured, median 6.48, worst 10.34; 0 / 0 / 0.

MEASURED (`tune_final/summary_tuning_*.json`).

**T7. Never tuned.** These kept the protocol's values all through:
- groove allowance 0.5 mm per side;
- H0 6.0 mm (the temple errors had mixed signs, so no single change of H0 could help);
- depth 5 mm, closing radius 4 mm, band 6%, Otsu threshold floor 40.

## R. Results per TEST frame (frozen code, one run, 23:09:53 to 23:10:59)

Source of every number: `results/10-shop-build/test/set_test_F.json`, `set_test_C.json`,
`summary_test_*.json`, `load_check.json`, written out by `blocks.py` to `test/blocks.txt`. Label:
MEASURED (errors are model minus listed, mm; listed sizes are whole mm, SOURCE). "Automatic: yes" for
every frame: no input set by eye anywhere. Parts in every built model: rim_R, bridge, rim_L,
lens_L, lens_R, temple_L, hinge_L, temple_R, hinge_R, pad_L, pad_R. All are INFERRED (single view per part;
hinges and nose pads by rule, D10). The overlays `test/<frame>_C_overlay.png` (and `_F_` where built)
were all looked at (SEEN, 23:11). The model's front outline lies on the frame's outer edge, and the
opening outline on the rim's inner edge, in all 13. Where a temple crosses the inner rim edge near
the hinge, the opening outline bends in around it (SEEN on Morla, Bristol, Tower, Jasmine,
zenni-220421, Surrey), so A visible is a little short there. The side-photo trace follows the near
temple from the tip end to where it meets the front on all 8 EyeBuyDirect frames, and along the
single visible temple on the 5 Zenni frames. On Zenni the front is cut at the photo's right edge.

**R1. ebd-morla-black-21868.** Listed: A 48, DBL 23, B 41, temple 145, W 128 (W - (2A + DBL) = +9).
- F: A boxed 43.60 (error -4.40), A visible 42.60 (-5.40). DBL boxed 22.06 (-0.94). B boxed 38.72 (-2.28). Temple 140.62 (-4.38), measured. W 128.25 (+0.25, the input).
- C: W 138.19 (+10.19). B boxed 41.49 (+0.49). Temple 152.03 (+7.03). (A boxed -1.10, DBL boxed +1.27, not independent.)
- Time 2.3 s (F) / 2.9 s (C). GLB 2,023,768 / 2,252,900 bytes; 83,476 / 93,000 triangles. Loads in three.js: yes / yes.

**R2. zenni-2018921.** Listed: A 54, DBL 17, B 38, temple 146, W 124 (W - (2A + DBL) = -1).
- F: FAIL (front cut by the photo's side edge, W not measurable).
- C: W not measured (front cut). B boxed 35.22 (-2.78). Temple not measured (front photo cut at the top; raw value 145.25, not judged). (A boxed -0.41, DBL +0.28.)
- Time 0.5 s. GLB 1,966,460 bytes, 81,048 triangles. Loads: yes.

**R3. ebd-jasmine-black-22401.** Listed: A 47, DBL 15, B 37, temple 135, W 123 (+14).
- F: A boxed 44.38 (-2.62). DBL boxed 15.20 (+0.20). B boxed 36.65 (-0.35). Temple 143.25 (+8.25).
- C: W 127.84 (+4.84). B boxed 38.17 (+1.17). Temple 149.13 (+14.13). (A -1.18, DBL +1.11.)
- Time 2.4 / 3.0 s. GLB 1,772,548 / 1,865,664 bytes; 73,040 / 76,876 triangles. Loads: yes / yes.

**R4. ebd-bristol-matte-black-13603.** Listed: A 54, DBL 19, B 39, temple 140, W 134 (+7).
- F: A boxed 49.90 (-4.10). DBL boxed 18.03 (-0.97). B boxed 37.27 (-1.73). Temple 130.55 (-9.45).
- C: W 144.30 (+10.30). B boxed 39.95 (+0.95). Temple 140.56 (+0.56), the only temple within 2 mm. (A -0.50, DBL +0.45.)
- Time 2.1 / 2.4 s. GLB 1,926,168 / 2,157,432 bytes; 79,420 / 89,044 triangles. Loads: yes / yes.

**R5. zenni-220421.** Listed: A 52, DBL 17, B 37, temple 146, W 125 (+4).
- F: FAIL (front cut by the side edge).
- C: W not measured. B boxed 36.40 (-0.60). Temple not measured (side photo's front cut at the edge; raw 150.86). (A -1.76, DBL +1.72.)
- Time 0.3 s. GLB 2,051,440 bytes, 84,604 triangles. Loads: yes.

**R6. zenni-2030321.** Listed: A 57, DBL 16, B 49, temple 147, W 130 (+0).
- F: A boxed 51.40 (-5.60). DBL boxed 14.89 (-1.11). B boxed 44.45 (-4.55). Temple not measured (front cut; raw 143.39).
- C: W 143.63 (+13.63). B boxed 48.71 (-0.29). Temple not measured (raw 158.50). (A -0.74, DBL +0.76.)
- Time 0.4 / 0.4 s. GLB 2,172,852 / 2,510,844 bytes; 89,676 / 103,736 triangles. Loads: yes / yes.

**R7. ebd-hubris-matte-black-19037.** Listed: A 48, DBL 21, B 39, temple 137, W 124 (+7).
- F: A boxed 44.25 (-3.75). DBL boxed 19.56 (-1.44). B boxed 37.27 (-1.73). Temple 134.42 (-2.58).
- C: W 134.02 (+10.02). B boxed 39.74 (+0.74). Temple 145.61 (+8.61). (A -0.21, DBL +0.00.)
- Time 3.4 / 2.4 s. GLB 1,686,088 / 1,879,948 bytes; 69,424 / 77,480 triangles. Loads: yes / yes.

**R8. ebd-aura-jet-black-18089.** Listed: A 50, DBL 19, B 41, temple 140, W 128 (+9).
- F: A boxed 47.17 (-2.83). DBL boxed 18.41 (-0.59). B boxed 39.67 (-1.33). Temple 142.70 (+2.70).
- C: W 135.38 (+7.38). B boxed 41.77 (+0.77). Temple 150.63 (+10.63). (A -0.70, DBL +0.71.)
- Time 3.1 / 2.6 s. GLB 1,916,504 / 2,056,820 bytes; 79,020 / 84,844 triangles. Loads: yes / yes.

**R9. zenni-2025621.** Listed: A 52, DBL 19, B 33, temple 143, W 124 (+1).
- F: FAIL (front cut by the side edge).
- C: W not measured. B boxed 32.81 (-0.19). Temple not measured (raw 153.42). (A -0.22, DBL +0.06.)
- Time 0.3 s. GLB 1,893,556 bytes, 78,012 triangles. Loads: yes.

**R10. zenni-4444921.** Listed: A 49, DBL 21, B 45, temple 145, W 132 (+13).
- F: A boxed 46.05 (-2.95). DBL boxed 21.68 (+0.68). B boxed 42.70 (-2.30). Temple not measured (raw 153.93).
- C: W 136.65 (+4.65). B boxed 44.25 (-0.75). Temple not measured (raw 159.24). (A -1.14, DBL +1.14.)
- Time 0.4 / 0.4 s. GLB 2,017,388 / 2,119,120 bytes; 83,220 / 87,436 triangles. Loads: yes / yes.

**R11. ebd-tower-black-20717.** Listed: A 53, DBL 20, B 44, temple 148, W 131 (+5).
- F: A boxed 48.10 (-4.90). DBL boxed 18.32 (-1.68). B boxed 42.07 (-1.93). Temple 139.85 (-8.15).
- C: W 144.01 (+13.01). B boxed 45.97 (+1.97). Temple 153.89 (+5.89). (A -0.13, DBL +0.21.)
- Time 2.3 / 2.2 s. GLB 2,083,008 / 2,395,236 bytes; 85,968 / 98,944 triangles. Loads: yes / yes.

**R12. ebd-surrey-burgundy-23893.** Listed: A 54, DBL 17, B 40, temple 140, W 126 (+1).
- F: A boxed 48.33 (-5.67). DBL boxed 15.85 (-1.15). B boxed 36.53 (-3.47). Temple 135.18 (-4.82).
- C: W 139.21 (+13.21). B boxed 40.00 (-0.00). Temple 149.79 (+9.79). (A -0.80, DBL +0.60.)
- Time 2.8 / 2.9 s. GLB 1,840,388 / 2,122,976 bytes; 75,832 / 87,584 triangles. Loads: yes / yes.

**R13. ebd-effect-black-22005.** Listed: A 54, DBL 17, B 44, temple 145, W 132 (+7).
- F: A boxed 50.20 (-3.80). DBL boxed 16.58 (-0.42). B boxed 41.47 (-2.53). Temple 152.19 (+7.19).
- C: W 140.96 (+8.96). B boxed 43.90 (-0.10). Temple 162.19 (+17.19). (A -0.84, DBL +0.78.)
- Time 2.6 / 6.1 s. GLB 2,111,712 / 2,321,316 bytes; 87,152 / 95,864 triangles. Loads: yes / yes.

**R14. Visible (not boxed) values, as measure.py gives them.**
- F, over the 10 built: A visible median 4.95, worst 6.67 (0 / 0 / 0 of 13 within 0.5 / 1 / 2); DBL visible median 0.43, worst 1.68 (6 / 8 / 10); B visible median 3.10, worst 5.55 (0 / 0 / 1).
- C: B visible median 1.00, worst 3.78 (4 / 6 / 12 of 13).
- JUDGEMENT, not used to change anything: in way C, A visible is short by 1.1 to 2.8 mm on all 13 (median about 1.7). That is more than the fixed 1.0 mm groove allowance, but A is tied to DBL in way C, so it is no measurement of the groove.
- MEASURED (`summary_test_*.json`, `blocks.txt`).

**R15. Per shop (MEASURED, `summary_test_*.json`, "by_shop").**
EyeBuyDirect (8 frames, 2400 x 1200 photos):
- F: A boxed median 3.95, worst 5.67, 0 / 0 / 0 of 8 within 0.5 / 1 / 2 mm; DBL boxed 0.95 / 1.68, 2 / 5 / 8; B boxed 1.83 / 3.47, 1 / 1 / 5; temple (8 measured) 6.01 / 9.45, 0 / 0 / 0.
- C: W 10.11 / 13.21, 0 / 0 / 0; B boxed 0.76 / 1.97, 3 / 6 / 8; temple 9.20 / 17.19, 0 / 1 / 1.

Zenni (5 frames, 1200 px wide, 310 to 520 px high photos):
- F: 3 of 5 FAILED; on the 2 built, A boxed median 4.28, worst 5.60; DBL 0.90 / 1.11; B 3.43 / 4.55; temple measured on 0 of 5.
- C: W measured on 2 of 5 (median 9.14, worst 13.63); B boxed median 0.60, worst 2.78, 2 / 4 / 4 of 5; temple 0 of 5.

The small Zenni photos did NOT give visibly worse B (way C) than the large EyeBuyDirect ones. What
hurt Zenni was the tight crop, not the pixel count (JUDGEMENT from 5 frames).

**R16. Against item 1's limits, test frames (MEASURED).**
- A and DBL within ±0.5 mm: way F, A 0 of 13, DBL 2 of 13.
- B within ±0.5 mm: way F 1 of 13; way C 5 of 13.
- Temple within ±2 mm: way F 0 of 13; way C 1 of 13.
- Time at most 10 min: 23 of 23 models (max 6.1 s build, 6.6 s with judging).
- GLB at most 3 MB and 150,000 triangles: 23 of 23.
- Parts present: 23 of 23 have rims, openings (lenses), bridge, temples, hinges and nose pads. All are INFERRED; pads and hinges by rule.
- Frames passing every limit: 0 of 13 in way F, 0 of 13 in way C.
- Zero silent failures: NOT met in way F. Cut photos were flagged by the system (FAIL or "not measured"), but the 2.6 to 5.7 mm lens errors carry no flag. Every file says "LOW CONFIDENCE" (all parts INFERRED), and that is the only warning.

**R17. GLB contract check (MEASURED, `test/load_check.json`, three.js r160 GLTFLoader in Node).**
- Loading: 23 of 23 GLBs load. Each has 11 meshes, every mesh with a `label` in userData, 9 anchor nodes (hinge L/R, ear L/R, nose L/R, optical centre L/R, front plane) and asset extras (units "metres").
- Bounding sizes: 0.123 to 0.146 m wide, so metres as written.
- Axes as item 8: +Y up, front +Z, temples -Z, +X = wearer's left. Origin at the bridge's lowest frame point at the bridge centre, middle of the depth.
- Not checked: whether the anchors sit where a real frame touches the nose and ears. That needs a real frame or a try-on test.

## N. Not answered

- **±0.5 mm (item 1) is not judged here.** The listed sizes are whole mm and ISO allows ±0.5 mm
  per frame. A caliper is still needed (item 7, tier 2).
- **Which listed number is right**, the front width or A + DBL. Not answered. The photos agree with
  A + DBL and B, but a caliper on even one frame would settle it.
- **The 3D shape** (Chamfer, F-score) was not measured: no 3D truth exists for these frames.
- **Gate 4 (held-out views) was NOT RUN.** The cameras of the inside and three-quarter views are
  unknown. The three-quarter view was not used at all.
- **Depth, wrap, temple opening angle and pantoscopic angle were NOT measured** (INFERRED: 5 mm,
  flat, parallel, from the side line).
- **The side camera's perspective was not modelled.** The temple error (0.6 to 17.2 mm) is probably
  mostly this and the scale carried through the frame height (JUDGEMENT). It was not separated.
- **Zenni temples: 0 of 5 measured** (cropped photos).
- **U95 intervals were not computed**, so item 1's "95% intervals contain the reference" test was
  not run.
- **Appearance (item 9) was not judged.** The colour is the median frame colour, unchecked.
- **Real-camera input:** none. Shop studio photos are not the item 2 capture mode, and not a live
  camera.

## C. Clean-up

- E: free at the start 9,421,082,624 bytes (22:52:54). At the end 9,335,484,416 bytes (23:13:25).
  Used: about 85.6 MB.
- Kept (about 84.2 MB in all): `results/10-shop-build/` (84,206,219 bytes at 23:13:25), of which
  `test/` 56,651,495 bytes (23 GLBs, 23 overlays, JSON) and `tune_final/` 27,116,915 bytes; plus
  `split.json`, `freeze_sha256.txt`, the JSON files of tune1 to tune7, the scripts and the log.
- Deleted (my own files only):
  - GLBs, traces and overlay pictures of tuning tries 1 to 7: 209 files, 184,085,849 bytes (23:12:22);
  - `work/10-tmp/` (three.js copy, contact sheets, overlay sheets): 8 files, 6,217,013 bytes, then
    the empty `work/` folder, which I had made (23:13);
  - `scripts/10-shop-build/__pycache__`: 53,079 bytes.
  - Freed in all: about 190.4 MB.
- Programs: none of mine running. At 23:13:25, no process had "10-shop-build" in its command line.
  Every Python and Node run was a foreground command that ended. No install, no download.
  TEMP and TMP pointed to `work/10-tmp` for every run. Nothing written to C: or D:.
- The shop photos were only read. No photo or crop of one is in this file. The overlays (which
  contain the photos) stay in `results/10-shop-build/`, INTERNAL R&D ONLY.

Status: FINISHED 23:15:12
