# r21: Turning a real eyeglass frame into an accurate, realistic 3D model

Agent r21. Started 2026-12-12 16:26 (clock read 16:26:40).

Status: FINISHED 21:24 (clock read 21:24:02). Every planned experiment ran or is recorded as not run with the
reason; every result was measured with the fixed measuring code (v2); clean-up done (section C). Read S first,
then W and N; the numbers are in R.

Checked by checker v9 (docs/09 round 6: 101 claims, 78 CONFIRMED, 20 PARTLY RIGHT, 2 WRONG,
1 UNSUPPORTED). Its 24 corrections were applied by the lead at 21:56 with
`scripts/report/apply_checker_v9.py`; P.6 and P.8 keep their old text with dated additions.

The owner's question (2026-12-12, about 16:20): "geometrically useful converting a real eyeglass
frame into an accurate, realistic 3D model". Six subtopics: 1 input acquisition, 2 shape
reconstruction, 3 physical dimensions, 4 material reconstruction, 5 3D model generation, 6 accuracy
validation. For every experiment: geometry accuracy, dimensional accuracy in mm, missing or
distorted components, reconstruction time, visual similarity.

Labels used in this file:
- MEASURED: our own run; the result file is named.
- SEEN: a picture I opened and looked at.
- SOURCE: a page I (or a helper) opened; URL, date and the exact words are given.
- SEARCH RESULT ONLY: seen in a search result, page not opened.
- COMPANY CLAIM: a vendor's own claim, not verified.
- JUDGEMENT: my own reading.
- NOT TRIED: with the reason, and nothing about what it would do.

Every result says whether it is on synthetic renders or on real photos.

## S. Summary for the owner, per subtopic (draft at 19:44; completed 21:24 with all v2 numbers)

Everything measured below is on SYNTHETIC renders of 7 known 3D frames, not on real photos of real
frames (P.1). "Pass" means every limit of P.7 (ISO 12870: lens width and bridge ±0.5 mm, temple ±2 mm;
my own limits for the rest).

**S.1 Input acquisition.** JUDGEMENT from D.1: the market uses three inputs: 2 product photos
(Fittingbox Basic, COMPANY CLAIM: "about 30 seconds", "cannot ensure quality rendering for
thin-framed or rimless glasses"), a studio turntable with a backlit background and a calibration
target (SOURCE: Fittingbox's patent US9357204B2; Fittingbox's studio service "usually requires 3
weeks after reception of the frames", COMPANY CLAIM), or the maker's CAD drawings (Fittingbox
Premium from CAD, COMPANY CLAIM). Real size: one caliper width
measurement "to two decimal places" (Fittingbox), or the calibration target. MEASURED here: 3 product
photos + the printed size were enough for M1 to get lens width and bridge within ±0.5 mm on some
frames (R.1); a lit turntable (49 photos) lost thin silver rims and all clear lenses (R.2); a BACKLIT
turntable kept the thin rims (E.3, R.3); feature matching found surface points on only 3 to 10% of a
frame (E.4).

**S.2 Shape reconstruction.** MEASURED (R): no method met every limit on any judging frame. Closest:
M1 (front outline extruded and bent, arms as tubes from the top and side photos) on the frames made by
me: Chamfer 0.20 to 0.34 mm, F@1 0.96 to 0.97 (v2, R.1b); but nose pads never right, arms
too long by up to 6 mm, and it failed on the thin silver frame with noisy photos and was poor on the
Khronos aviator (F@1 0.63). Visual hulls get the outline almost exactly (silhouette IoU 0.95 to 0.98 with
the backlit capture) but not the depth of the front (+2.4 to +2.6 mm on J1) and give lumpy surfaces; the
lit capture loses clear lenses and thin silver rims. Adding lenses into the hull's openings (M5) put the missing
clear lenses back on J1 (F@1 0.735 -> 0.956, Chamfer 1.824 -> 0.389 mm, both v2), still above the
0.25 mm Chamfer limit. Single-photo AI (M4, TripoSR): far off on every judging run (Chamfer 3.3 to 23.9 mm, F@1 at most 0.25; R.5). Feature matching (M3) covers
3 to 10% of the surface. SOURCE: research agrees that thin, texture-less, shiny or transparent parts are
the hard part (desk-b C4, D1 to D5).

**S.3 Physical dimensions.** SOURCE: ISO 12870:2016 allows a real frame ±0.5 mm on lens width and bridge
and ±2 mm on temple length against its own marking, so a printed size cannot give better than that.
MEASURED: with the printed A + DBL as the scale (M1), lens width was within ±0.5 mm on 4 of 7 measured
runs and the bridge on 5 of 7; with calibrated cameras, the lit hull (M2) had lens width and bridge within ±0.5 mm on 1 of 8 runs (J1 clean:
-0.40, +0.45; not measurable on 6 of 8 because no lens opening or lens part was found), and the backlit hull (M2b) had lens width within ±0.5 mm on 2 of 8 runs
and the bridge on 2 of 8 (both J1: -0.30 and +0.40 mm); the lens parts were 0.9 to 3.2 mm too wide on J2
and J3, and on J4 the lens split failed (A -39 mm); with
TripoSR's own camera assumption the frame came out 10 to 13% too
small overall and 22% too small in lens width on the one tuning frame measured (T1). COMPANY CLAIM (not tested by us):
Fittingbox scales
its photo-made models from one caliper width "to two decimal places" (desk-a 1.11), and its patent gets
real size from calibration spheres of known diameter (desk-a 1.6). JUDGEMENT: measuring size in the
capture and then checking the model against the printed
size automatically (P.6's script measures A, DBL and temple of any model, so such a check could be
built on it)
looks like the right order; neither a caliper nor a calibration target was tried here.

**S.4 Materials.** SOURCE: glTF 2.0 has what frames need (transmission + volume + ior for lenses and clear
plastic, clearcoat for lacquered acetate, iridescence for coated lenses, metallic for metal), and three.js
r160 renders all of them (desk-a 3.2 to 3.13); every file made here loaded and rendered. MEASURED: frame
colour from the photos was close for black acetate and silver metal (M1), wrong for dark gun-metal (0.85
against 0.42); lens tint from lit photos was too light (M1, J3), from backlit photos closer (M2b, J3:
(0.70, 0.59, 0.44) against (0.68, 0.50, 0.32)); clear lenses got a false grey tint (M2b) and the dark
aviator lenses came out clear (M2b) or flat grey without their coating colours (M1). No method rebuilt
logos, patterns or iridescence; held-out SSIM stayed 0.71 to 0.98. JUDGEMENT: "realistic" materials were
not reached; the format is not the limit, estimating the parameters is.

**S.5 3D model generation.** MEASURED: every method except M3 wrote a GLB in metres that loads and
renders in three.js r160; M1's parts are all watertight and separate (frame, lenses, arms, hinges);
hull files have one watertight hull part (M2: 3 to 16
separate pieces; M2b: 1 to 12; M5: 3 to 16); M2b and M5 add separate lens parts where lenses were
found (not M5 on J2). None met the Khronos mobile
web budget of 3 MB and 150,000 triangles: M1 5.9 to 13.6 MB, M2 0.9 to 14.4 MB, M2b 7.1 to 16.1 MB, M5 up
to 47.5 MB (1.98 million triangles). Reducing triangles was NOT TRIED.
- CORRECTED by the lead at about 21:25 to 21:26 (between clock reads 21:24:46 and 21:27:31) after Monitor A's final round (the sentence above is kept as it was
  written; "None met" is WRONG): 12 of the 35 judging files met the 3 MB / 150,000-triangle budget: all 8
  of M4 (0.13 to 1.06 MB, 5,322 to 44,308 triangles; R.5 says they are inside the budget; its
  ranges were written before the degraded runs), and the J2 runs of M2 (clean
  1.43 MB / 59,732 triangles; degraded 0.92 MB / 38,120) and of M5 (the same two J2 runs). These are the
  files whose shape failed. None of the usable shapes (M1, M2b, M5 on J1) met the budget. Source: the
  judging summary_v2 files (`results/frame3d/m*_judging_summary_v2.csv` and the summary_v2.json files);
  the 35 per-run summary_v2.json files are complete; the _v2.csv files of m2, m2b, m4 and
  m5 hold only the last condition summarised (checker v9).

**S.6 Accuracy validation.** Built and used here (P.6): the same script measures the true and the made
model: Chamfer, 95th-percentile and maximum distance, F-score at 0.5 and 1 mm after a rigid fit without
scaling; 8 dimensions in mm; a component checklist by surface coverage; silhouette IoU and SSIM on 4
views no method saw. Lessons MEASURED here: (1) the measure itself needs a floor test (true model against
itself) and that test showed a bug in
my own code, which the lead's checker noticed (P.8 change 3); (2) SSIM was high (0.955) on a model
whose rims were missing (M2 J2) while silhouette IoU was 0.108, so SSIM alone is not a valid check for
thin frames; (3) dimension rules must be written before the runs (temple, rim) and some fail on odd
geometry: the gap between an aviator's two bridge bars was read as a lens opening (MEASURED: a box
x -18.3 to +18.3 mm, y 40.3 to 55.5 mm in `eval/m2_judging_clean_J4/geometry_dims_components_v2.json`). For REAL frames the same measures need a
reference shape (a scan with matte spray, or the maker's CAD, or caliper measurements): none was
available here (desk-b E2, desk-a 1.11).

Sections: S summary for the owner (at the end of the run) · D desk research · P test protocol (fixed
17:30) and its changes · R judging results (all five measures per experiment) · E how each method
works and its tuning · W the most promising ways (JUDGEMENT) · N what was not answered · C disk clean-up.

## D. Desk research (two helpers, 16:30 to 17:12; full blocks with quotes in `r21-parts/desk-a.md`
## and `r21-parts/desk-b.md`; saved page copies in `work/pages/`)

Below, "desk-a 1.3" means block 1.3 of `docs/research/r21-parts/desk-a.md`. I re-read three of the
quotes in the saved copies myself (marked "re-read by r21").

**D.1 How the market makes 3D frames (subtopics 1 and 5).**
- Fittingbox (eyewear specialist) sells three levels: Basic "2 pictures ... powered by Artificial
  Intelligence", Standard (frame shipped to its "patented StudioBox"), Premium (studio plus "bespoke
  adjustments"). Basic: "less 1 minute"; Standard/Premium: "usually requires 3 weeks after reception
  of the frames"; "€9 to €250 per frame". Source: fittingbox.com/en/digital-frames/3d-digitization,
  opened 16:30 (desk-a 1.1, 1.2). Label: COMPANY CLAIM. Its pages disagree with each other (4,000 or
  5,000 frames a month; €9 or €22 lowest price).
- Fittingbox's 2-photo route (front + 90° side, temples open, plain background): "We cannot ensure
  quality rendering for thin-framed or rimless glasses, sports-style frames, or images with strong
  reflections or shadows"; "Each pair takes about 30 seconds"; export only "upon request with
  additional fees" (desk-a 1.3). Its Shopify page calls the results "VTO Frames with basic renderings"
  and says "Some type of frames are not suitable to be digitized from photos" (desk-b E3b). COMPANY
  CLAIM.
- How Fittingbox sets real size in its "Standard from Photo" route: "A caliper measurement of the frame
  width is required in order to scale the 3D model to real-life dimensions", "Measured in millimeters
  to two decimal places", "perform the measurement three times and average"; photos with a lens of "at
  least 200mm" to cut distortion; top-down photo "Required for Wraparounds" (desk-a 1.10, 1.11).
  COMPANY CLAIM (their own requirements).
- Fittingbox patent US9357204B2 (priority 2012): turntable, cameras at different heights, "backlit
  neutral background" for silhouettes, reconstruction "by 2D silhouettes" plus separate handling of
  "transparent/reflective parts (for example: lenses and nose pads)", "independent parametric
  modeling of the lenses", real size from "a calibration target composed of colored metallic spheres
  with a precisely known diameter". No accuracy in mm in the patent (desk-a 1.6). SOURCE (patent
  text). A second patent (US9569890B2) fits a model of about twenty surfaces to many silhouettes
  (desk-a 1.7).
- Fittingbox's only accuracy statement found: "Sub-millimeter modeling preserves accurate dimensions"
  (desk-a 1.5). COMPANY CLAIM, no test shown.
- Jeeliz (specialist): "generative artificial intelligence ... from your product page pictures"; no
  statement on how real size is set was found (desk-a 1.12). Zakeke (general platform): the shop's
  own model must have "real dimensions", with a reference model and "+ and -" size buttons (desk-a
  1.13). Auglio's two-photo "Semi 3D" is, in its own words, "a 2D model positioned in space" (desk-a
  1.16). Camweara asks for a front and a 90° side image (desk-a 1.17). GlamAR's in-house team builds
  from "images or CAD files" (desk-a 1.18). Warby Parker (2019) used "3D artists" (desk-a 1.20). ZEISS
  built its own frame scanner; frames are hard because "partially transparent or highly reflective",
  and designers retouch every model (desk-a 1.19, desk-b E7). All COMPANY CLAIMS.
- The only mm accuracy targets for a scanned frame found: a Bespoke Inc patent (US11366343B2): about
  ±0.5 mm for fitting, ±0.25 mm on nose-pad surfaces, rendering alone "as poor as +/−1 mm or more"
  (desk-a 1.21). SOURCE (patent; the writer's estimate, not a test).
- JUDGEMENT: the market has three ways: photos only (fast, "basic", size unclear), studio scan
  (weeks, best), and the maker's CAD files. No independent test of any vendor's accuracy was found.

**D.2 Research on frames and hard objects (subtopics 1, 2 and 4).**
- Zhang et al. 2024 (Graphical Models 135): "the width of the thickest part of the frame is usually
  less than 5 mm"; a frame template deformed to ONE front photo, 4 min + 7 min on an RTX 2070;
  measured on synthetic frames only (normalised error 0.1016, silhouette IoU 0.9275), real frames
  judged by eye "due to the difficulty of obtaining accurate measurements of real eyeglass frames";
  COLMAP and PMVS on 68 photos gave "significant noise and missing parts" (desk-b C1 to C4; the last
  quote re-read by r21 in the saved copy, line 484). SOURCE.
- MEGANE (2023): 43 real frames, lenses removed, about 70 DSLR photos each on a marker board, cameras by
  COLMAP, surface by NeuS: "around 8 hours" per frame on a V100 GPU; no mm accuracy given (desk-b C5).
  SOURCE.
- Guzman and Agudo (2026): the lens-opening CONTOUR (not a 3D model) from 4 calibrated cameras: best
  error 0.4238 mm, worst 1.8466 mm, "88% of measures under 1 mm" (desk-b C6; the numbers re-read by
  r21 in the saved copy). SOURCE. The paper's text says "mean" and its tables say "median".
- Wire objects (Liu et al. 2017): curves from 3 photos, because depth and image methods fail on "lack
  of features, thin elements, and severe self-occlusions" (desk-b D1). Transparent objects need special
  rigs (NeTO: a screen with stripe patterns behind the object) (desk-b D3). Shiny objects break photo
  matching; NeRO took about 25 GPU hours per object (desk-b D5). Optical scanners need a matte spray
  for "transparent or reflective objects" (desk-b E2, COMPANY CLAIM of a spray maker).
- Visual hull: "the largest object that produces the same silhouettes" (desk-b E6). SOURCE. So hollows
  that no silhouette shows (the inside of a rim, a lens groove) cannot be recovered by silhouettes.

**D.3 Free tools and models: licence and CPU (subtopics 2 and 5).** (desk-b part A and B)
- TripoSR: MIT (code and weights), company use allowed; one file model.ckpt of 1,677,246,742 bytes;
  falls back to CPU; needs the compiled torchmcubes (MPL-2.0) for its own mesh step; triplane 64 x 64
  per plane (the SF3D paper says this low resolution causes artifacts and that TripoSR "cannot model
  reflective objects"). SOURCE (desk-b A1 to A11b).
- Stable Fast 3D and SPAR3D: Stability AI Community License: free only under US $1M revenue and after
  registering; gated download (needs a login, which this work may not use). TRELLIS / TRELLIS.2: MIT
  but need a 16 to 24 GB NVIDIA GPU. Hunyuan3D-2: Tencent licence excludes the EU, UK and South Korea.
  Zero123++: weights CC-BY-NC (research only). InstantMesh: needs CUDA. Wonder3D: licence tags conflict
  (AGPL-3.0 vs MIT). Original 3D Gaussian Splatting and 2DGS code: research and evaluation only.
  COLMAP: BSD (dense step needs CUDA); Meshroom/AliceVision: MPL-2.0 (depth maps need CUDA); OpenMVS:
  AGPL-3.0; RealityScan: free under US $1M revenue. SOURCE (desk-b B1 to B16).
- JUDGEMENT: of the AI image-to-3D models, only TripoSR is both company-usable without conditions and
  runnable on this CPU-only laptop; it is the one tried here (M4).

**D.4 Standards and file format (subtopics 3 and 5).**
- ISO 8624 defines the boxed lens size (a), its height (b), the distance between lenses (d) and the
  overall length of side (l, from the hinge screw axis to the end, drop straightened) (desk-a 2.1 to
  2.3). ISO 12870:2016 clause 4.4 tolerances: "a) horizontal boxed lens size: ±0,5 mm; b) distance
  between lenses: ±0,5 mm; c) overall length of side: ±2,0 mm" (re-read by r21, see P.7). The 2024
  edition's numbers could not be read (desk-a 2.5). The marking "52□18-140" = A, DBL, temple in mm
  (optician teaching pages, desk-a 2.6).
- glTF: "The units for all linear distances are meters" (desk-a 3.1). Lenses and clear plastic:
  KHR_materials_transmission (+ volume for thickness and tint colour, + ior); lacquered acetate:
  KHR_materials_clearcoat; coated lenses: KHR_materials_iridescence; three.js r160 reads all of these
  but not KHR_materials_dispersion (desk-a 3.2 to 3.13, checked in the loader code by helper A).
- Khronos 3D Commerce guidelines: build at real-world scale; keep opaque and transparent parts as
  separate meshes and materials; single-item mobile web budget 3 MB, 150,000 triangles, 2K textures
  (desk-a 3.11). SOURCE. These budgets are used below to judge file size.

## P. Test protocol, fixed at 17:30 (clock read 17:29:45), before any method run

Nothing in this section is changed after a result is seen. If something must change, the old text
stays, the new text is added below it with the time and the reason, and every result judged under
the new text is marked.

**P.1 Why a synthetic test.** No real eyeglass frame can be photographed by me, and no real frame
with a known 3D shape is available. So the test uses 3D frames whose true shape is known, renders
them to pictures ("photos"), gives the pictures to each method, and compares each method's 3D file
with the true shape. Results on these renders do NOT prove anything for real photos of real frames
(real light, glare on lenses, camera lens distortion, real backgrounds, dust, a frame that has to
stand on something). This limit applies to every number below.

**P.2 The frames (ground truth).** Seven frames. All sizes in mm; files in metres.
- T1 (tuning): full-rim plastic (acetate), rectangular, printed 50-20-140, brown.
- T2 (tuning): thin metal, oval, printed 51-19-140, gold, nose pads on pad arms.
- T3 (tuning): rimless (lenses held by bridge and end pieces), printed 53-18-145, grey tinted lenses.
- J1 (judging): full-rim acetate, rounded rectangle with a lifted upper outer corner, printed
  52-18-140, black glossy, clear lenses.
- J2 (judging): thin metal, round, printed 49-21-145, silver, nose pads on pad arms, clear lenses.
- J3 (judging): rimless, rectangular, printed 55-17-145, brown tinted lenses.
- J4 (judging): Khronos "SunglassesKhronos" (CC BY 4.0, © 2024 Darmstadt Graphics Group GmbH,
  made by Eric Chadwick; downloaded 17:14 from the Khronos glTF-Sample-Assets repository): metal
  aviator front, plastic arms, dark iridescent lenses. Its "printed size" is taken as the size my
  measuring script gives on the true model, rounded to whole mm (written down before any method run,
  in `results/frame3d/gt/J4/printed.json`).
- T1 to J3 are made in code by `scripts/frame3d/gt_frames.py`. Their TRUE sizes differ from the
  printed ones by small fixed amounts within the ISO tolerance (for example J1: lens width +0.3,
  bridge -0.2, temple +0.8), as real frames may (P.6). Every frame is bent around a vertical axis
  (face-form wrap), and the arms splay outward and bend down behind the ear.
- Shared assumptions (disclosed): I wrote both the generator of T1 to J3 and the methods. The methods
  never read the generator, its output folder or its parameters, but my knowledge of how the
  frames were built may bias how I write a method (for example "a front is an outline with
  thickness; an arm is a bar that bends down"). J4 was made by someone else from real sunglasses, so
  it is the judging frame free of this bias. Lenses of the acetate frames sit flush in the rim
  opening (no hidden groove), a simplification against real frames.

**P.3 The capture (what a method may see).** A turntable studio: plain light-grey background,
soft studio light from an environment map plus one key light (three.js r160, ACES tone mapping),
camera 1.25 m from the turntable centre, 1280 x 960 pixels, vertical view 8.2 degrees (focal length
6,696 pixels, about a 180 mm lens on a full-frame camera; Fittingbox asks for at least a 200 mm lens
for its photo method, desk-a). Camera data for every view is in `results/frame3d/cameras.json`.
- product set: front, left side, top (3 photos).
- ring set: 24 views around at 10 degrees up, 24 at 40 degrees up, plus one from above (49 photos).
- held-out set: V1 (30 around, 25 up), V2 (-120, 20), V3 (160, 55), V4 (60, -20 = from below). NEVER
  given to any method; used only to judge visual similarity.
- For each photo the method may also use the "clean plate" (the same view with no frame), as a
  real studio can shoot one.
- Product-page facts a method may use: the printed size (A-DBL-temple), the frame type (acetate /
  metal / rimless) and the lens type (clear / tinted). Nothing else.
- Conditions: "clean" (the renders as made) and "degraded" (fixed seed: noise of 3 grey levels,
  blur 0.7 pixel, exposure x0.85, colour cast red x1.04 blue x0.94, JPEG quality 80; plates degraded
  the same way with another noise seed). Made by `scripts/frame3d/degrade.py`.

**P.4 Tuning and judging.** Methods are tuned (thresholds, resolutions) only on T1, T2, T3 (clean
and degraded). J1 to J4 are run once per method and condition, after the method is frozen; their
results are reported as they come, failed runs included. No hand fixing of any output.

**P.5 Methods planned (cheapest first).** M1 parametric builder from the product photos and the
printed size; M2 visual hull (silhouette carving) from the ring photos; M3 classic photogrammetry
(only what runs on this CPU with free tools; may be NOT TRIED with the reason); M4 single-image AI
model (TripoSR, MIT licence, desk-b) from one ring photo (r10_030) with the printed size for scale;
M5 anything better found on the way. Inputs per method:
- M1: product photos (front, side_L, top) + their plates + camera data + printed size + frame and
  lens type.
- M2: ring photos + plates + camera data. (Printed size not used for scale; the turntable
  calibration gives real size, as in Fittingbox's patent US9357204B2, desk-a.)
- M4: ring photo r10_030 + its plate + camera data + printed size.

**P.6 The measures, defined before the runs.** Axes of every model: +Y up, the front faces +Z,
arms toward -Z, +X = the wearer's left. Every method must deliver its model in these axes and in
metres. The SAME script (`scripts/frame3d/measure.py`) measures the true model and the
reconstruction; "error" = reconstruction minus true model (both measured by the script).

1. Geometry accuracy. Both surfaces are sampled (200,000 points each, by area). The reconstruction
   is first moved by a rigid fit (rotation and shift only, NEVER scaling; trimmed ICP, pairs over 5
   mm ignored, 30 rounds) because where the file places the frame does not matter for try-on, but
   its size does. Reported: Chamfer distance (the mean of the two average nearest-point distances,
   in mm), the 95th percentile of all nearest-point distances in both directions ("H95", in mm), the
   largest distance (Hausdorff, in mm), and F-score at 0.5 mm and 1.0 mm (precision = share of
   reconstructed points within the distance of the true surface; recall = the same the other way;
   F = 2PR/(P+R)), following Knapitsch et al. (Tanks and Temples; definition quoted in desk-b).
   The whole model counts: frame, lenses, pads, arms.
2. Dimensions (mm), with the model as delivered (no fit):
   - front region = everything with z at least (largest z minus 15 mm).
   - A (lens width), B (lens height): the front region is projected from the front onto a 0.05 mm
     grid, frame parts only (parts the file marks as lens are left out; a file with no marks counts
     everything as frame). A lens opening = an enclosed empty region of at least 200 mm² (largest one
     on each side of x = 0). A = width of its box, B = height. If a side has no opening but the file
     has a part marked lens there (rimless), the lens part's box is used. Otherwise "not measurable"
     (counts as a fail).
   - DBL (bridge, distance between lenses): the gap between the two boxes' inner edges.
   - total front width: the x extent of the front region.
   - temple length: per arm, the side view (y-z plane, 0.1 mm grid) of everything on that side
     beyond half of the half-width and behind the front region; the skeleton line of that shape is
     measured from the arm's back end to the cut plane. Mean of left and right. (ISO measures the
     side from the hinge screw axis, drop straightened; this script measures from 15 mm behind the
     front, so the true model's number is smaller than its printed temple length; the error is
     reconstruction minus true model under the same rule.)
   - CORRECTED (21:56, found by checker v9; the sentence above is kept as written): the true
     model's number is not always smaller than its printed temple length: larger for J1 (142.65 vs
     140), J3 (146.12 vs 145), T1 (141.03 vs 140), smaller for J2, T2, T3
     (floor/<ID>_vs_itself_v2.json, dims_true.temple_L15). Errors stay reconstruction minus true model
     under the same rule.
   - rim thickness: on the row through each opening's box centre, the width of frame material from
     the opening's outer (temporal) edge outward. Mean of L and R. Rimless: not applicable.
   - front depth: the z extent of the front region in a 2 mm wide column through each opening's box
     centre, above the opening. Mean of L and R. Rimless: not applicable.
   - overall depth: largest z minus smallest z.
3. Missing or distorted components. Checklist per frame: left rim, right rim, left lens opening,
   right lens opening, bridge, nose pads, left hinge, right hinge, left arm, right arm (rims: not
   applicable for rimless). For each true part, sample its surface; coverage = share of its points
   within 1.0 mm of the reconstructed surface (after the rigid fit). Present: coverage at least 0.90.
   Distorted: 0.50 to 0.90. Missing: below 0.50. Lens openings: the opening (or rimless lens box) in
   the front projection, compared with the true one by overlap (IoU): present at least 0.90,
   distorted 0.50 to 0.90, missing below 0.50 or not found. Extra material is not judged here (it
   shows in precision and F-score). Mesh faults: holes (boundary edges), non-manifold edges and
   separate pieces, per part. J4's parts are mapped as: "Frames" split at |x| = 10 mm into rim_R,
   bridge, rim_L; "Nosepads" split by the sign of x; hinges = "TempleLeft/Right"; arms =
   "EarhookLeft/Right"; lenses = "LensesExterior/Interior".
4. Reconstruction time: wall clock on this laptop (CPU only), from reading the input pictures to the
   written GLB, per frame. Model download and one-time install are reported apart.
5. Visual similarity: the reconstruction is rendered from the 4 held-out views with the same camera,
   light and background as the true model (as delivered, no fit). Silhouette IoU (masks) and SSIM
   (grey levels, on the box around both masks plus 10 pixels). LPIPS: only if it installs and runs on
   CPU (it needs network weights; tried later or NOT TRIED).

- ADDED 19:19 (not a change of rule; a consequence stated plainly, at the lead's request): under the A /
  B / DBL rule above, a model whose lenses are NOT marked as lens parts and fill the openings (a solid
  tinted lens in a visual hull, or any lens in TripoSR's single mesh) has no enclosed opening and no lens
  part, so its A, B and DBL are "not measurable" and count as a fail. This hits M2 and M5 on tinted-lens
  frames (J3, J4), M2b where its lens split fails, and M4 whenever its mesh closes the rims. It is a
  property of those methods' output (no separate lens), reported as such in R, not hidden.

**P.7 Pass limits, fixed before the runs.**
- A, DBL: within ±0.5 mm. Source: ISO 12870:2016 clause 4.4, "a) horizontal boxed lens size:
  ±0,5 mm; b) distance between lenses: ±0,5 mm; c) overall length of side: ±2,0 mm" (free preview,
  https://cdn.standards.iteh.ai/samples/68526/05c23f79848e40bbb18b716fd2e38367/ISO-12870-2016.pdf,
  read by helper r21-A at 16:38; I re-read lines 327 to 332 in the saved copy
  `work/pages/cdn.standards.iteh.ai/iteh-ISO-12870-2016-sample.txt` at 17:28). That is how far a
  factory-made frame may differ from its own marking; a digital copy within it is as close as two
  real frames of the same model may be.
- Temple length: within ±2.0 mm (same clause, c).
- B, total front width, rim thickness, front depth: within ±0.5 mm. MY OWN CHOICE (no standard
  number found for them; same as A).
- Overall depth: within ±2.0 mm. MY OWN CHOICE (as the temple).
- Geometry: Chamfer at most 0.25 mm, H95 at most 1.0 mm, F-score at 0.5 mm at least 0.80, F-score at
  1.0 mm at least 0.95. MY OWN CHOICE: half the ISO lens-size tolerance for the mean, and 1 mm for
  the bad tail; for context only, a Bespoke patent (US11366343B2, desk-a) writes that fitting needs
  about ±0.5 mm and that rendering alone can be "as poor as +/−1 mm or more".
- Components: all applicable checklist items "present".
- File: loads and renders in three.js r160 without error. Watertight or not is reported, not judged.
- Time: at most 10 minutes per frame. MY OWN CHOICE. (For comparison only: Fittingbox says its
  2-photo method takes about 30 s per frame: COMPANY CLAIM, desk-a.)
- Visual: silhouette IoU at least 0.90 and SSIM at least 0.90 on every held-out view. MY OWN CHOICE
  (no standard found; desk-b's Zhang et al. 2024 report a silhouette IoU of 0.9275 on synthetic
  frames).
- A method "passes" a frame only if every limit above holds. Each number is also reported alone.

**P.8 Changes to the protocol after it was fixed (old text above kept as it was).**
- Change 1, 17:33 (before any method run): measure.py's dense surface sample raised from 500,000 to
  1,500,000 points, because the true model measured against itself gave a Chamfer of 0.098 mm (a
  floor made by the sampling alone); after the change the floor is 0.057 mm, H95 0.112 mm
  (`results/frame3d/floor/J1_vs_itself.json`). No method result existed yet.
- Change 2, 17:44 (clock read 17:44:44), after the FIRST TUNING run of M1 (tuning frames only; no
  judging frame had been run by any method): true-model surface points that lie inside another
  closed part of the same true model (for example the ends of the acetate bridge block inside the
  rims, pads pushed into a rim) are now left out of the true samples, for geometry recall and for
  component coverage. Why: these surfaces cannot be seen in any photo, so no method can rebuild
  them, and they made T1's bridge "missing" while the bridge was visibly there (T1: 9.8% of the true
  surface was hidden this way; `true_hidden_share` in every result file). Test used: a ray-parity
  inside test toward +z against each other part that is closed (watertight); parts that are not
  closed are not used as hiders. Every result in this file is judged with change 2.
- CORRECTION to change 1 (written 19:19, after the lead's check): the file
  `results/frame3d/floor/J1_vs_itself.json` that change 1 cites was OVERWRITTEN at 18:23:02 by my
  floor run (`run_floors.ps1`); the 0.057 mm / 0.112 mm version of 17:33 was not kept. The 18:23
  version says Chamfer 0.079 mm, H95 0.139 mm, Hausdorff 2.49 mm, F@0.5 0.978, F@1 0.997. That
  version is itself wrong because of the bug in change 3 below; the corrected floors are in E.0.
- Change 3, BUG FIX at 19:17 (clock read 19:17:18; found by the lead's checker): measure.py did not do
  what change 2 says. Change 2 removes hidden true points "for geometry recall and for component
  coverage"; the code ALSO removed them from the dense true surface used for PRECISION and as the
  target of the rigid fit. So a reconstruction that had surfaces where the true model's hidden
  surfaces are was counted as wrong there; the true model measured against itself lost precision
  (F@0.5 0.978) and got a 2.49 mm maximum. Fixed: hidden points are now removed only from the recall
  and coverage side (`measure.py` v2; the old file kept as `results/frame3d/measure_v1_until_1917.py`).
  The limits do not change. Every 3D file measured with v1 is measured again with v2 (no method is
  run again); old result files are kept, new ones end in `_v2` (`scripts/frame3d/remeasure_all.ps1`,
  log `logs/r21-remeasure-all-v2.log`). Results in R that come from v1 are marked "v1, superseded"
  and their v2 numbers are added. M1's TUNING 3D files were deleted at 19:12 (disk clean-up order)
  before this bug was found, so M1's tuning numbers stay v1 only.
- Change 4 (19:19): the floor run measured J4 against itself with J4's part names read as frame on the
  "reconstruction" side, so its lens openings came out "missing" and its rim thickness +49.4 mm.
  measure.py v2 can read the reconstruction with the true labels; the floors are measured that way.
- Change 5 (listed 19:19 at monitor A's request; made at 18:33): measure.py's nearest-point search
  for points farther than 5 mm now uses a 1-in-20 subsample (speed; E.2's measuring note). It came
  AFTER the M1 judging (18:00 to 18:15) and the M3 judging (18:30 to 18:32). It touched: M1's judging
  results (measured again 18:53 to 18:56, R.1 shows those), M2's tuning measurements after 18:33, and
  every later measurement. M3's evaluation does not use it (`m3_eval.py` has its own exact search).
- Extra run (listed 19:19): after M1's J2-degraded judging run FAILED (18:10), I ran M1 once more on J2
  degraded at about 18:12 only to read the error message, into `work/frame3d-tmp/m1_j2deg_diag` (it
  failed the same way and made no file). It is not counted as a judging result; the judged result is
  the first run, FAILED.
- Speed-only change 19:27 (clock read 19:27:57): the rigid fit's nearest-point search in measure.py now
  stops at 5 mm (its pairs at 5 mm or more were already thrown away), so its results are the same by
  construction; evaluations after 19:28 use it.
- Change 6, 20:03 (clock read 20:03:36), made AFTER M2's judging results were seen: P.4 said every method
  runs once on J1 to J4 in each condition. For M5 this was cut to J1 and J2 (clean, and at 20:06 at the lead's
  word also degraded): 4 of its 8 planned runs. Reason: time (each run with its measurement takes 3 to 5
  min). The reason that covers J3 and J4: M5 adds lenses only for clear lenses, so on the tinted-lens frames
  its output would be M2's output (by design; not run to show it). Every comparison of methods in this file
  says that M5 was judged on 4 of 8 planned runs.
- Lost log: the log of the M4 tuning run started at 18:58 (`logs/r21-tune-m4-printed.log`) was
  overwritten by the next run of the same label at 19:02 (run_tune.ps1 reused the name); its CSV rows
  are kept in `results/frame3d/m4/tuning/tuning_log.csv`. Since 19:18 every run gets a new log name,
  and windows are started without -NoExit (they close when their run ends; the log is the record).
  (run_tune.ps1 was changed at 19:18 to name each log with its start time; the stale line "Nothing has
  been installed for this project" in `memory/already-on-this-pc.md` (line 193, another writer's section)
  is corrected by a dated line at the end of r21's own section there, written 19:18.)
- Fetch log: pages and listings I fetched with curl.exe instead of `scripts/fetch_page.py` (three GitHub
  API listings and the Hugging Face API page for facebook/dino-vitb16) got rows added by hand to
  `logs/fetch-log.csv` at 19:53, marked as such.
- Not listed before (added 21:56 after checker v9): about 18:39, after M2's tuning lost T2's rims
  and after M1's and M3's judging, a second capture was added (backlit turntable; P.3 had only the
  lit one) for M2b and M5; capture_io.py and degrade.py gained the backlit set at 18:40:32. No
  earlier result used it.
- Failed install (added 21:56 after checker v9): the first pip install of TripoSR's helpers failed
  on the network (logs/r21-pip-install.log line 28, "getaddrinfo failed"); a retry succeeded.

## R. Judging results, all five measures, one block per experiment (synthetic renders only)

How to read a block: "time" = wall clock of the method's own process on this laptop (CPU), from
reading the pictures to the written GLB. Geometry after the rigid fit (no scaling). Dimension errors
= reconstruction minus true model, in mm, measured by the same script on both (P.6). Components: only
those not "present" are listed. Visual: held-out views V1 to V4. "Limits failed" = the P.7 limits
missed. Numbers come from `results/frame3d/eval/<method>_judging_<condition>_<ID>/summary_v2.json` (v1
numbers, where marked, from summary.json) and `results/frame3d/methods_overview_v2.json`; the _v2.csv
files of m2, m2b, m4 and m5 hold only the last condition summarised (`scripts/frame3d/results_blocks.py`
rewrites them per call).
The usable-file check (subtopic 5) compares each GLB with the Khronos 3D Commerce single-item mobile
web budget (3 MB, 150,000 triangles; desk-a 3.11).

**R.1 M1 (3 product photos + printed size), judged 18:00 to 18:15, measured again 18:53 to 18:56.**
[19:19: the numbers in this R.1 block are from measure.py v1 and are SUPERSEDED by the v2 numbers
(P.8 change 3) given in R.1b when the re-measure has run. Under v1 the true model measured against
itself showed a 2.49 mm maximum, so M1 J1's "max 2.5 mm" below is no larger than that v1 floor.]
- M1 J1 clean: time 1.6 s; geometry Chamfer 0.219 mm, H95 0.85 mm, max 2.5 mm, F@0.5 0.877, F@1
  0.970; dimension errors A -0.08, B +0.60, DBL +0.10, front width +0.81, temple +4.20, rim -0.68,
  front depth +0.12, overall depth -0.11; components: nose pads distorted, all others present;
  visual IoU min 0.941 (mean 0.951), SSIM min 0.890 (mean 0.906); file 13,480,196 bytes, 561,440
  triangles, every part watertight, front in 3 pieces; limits failed: temple, B, front width, rim
  thickness, components, SSIM. PASSED ALL: no.
- M1 J2 clean: time 1.4 s; Chamfer 0.240 mm, H95 0.52 mm, max 9.0 mm, F@0.5 0.948, F@1 0.974; A
  +0.68, B +0.20, DBL -0.70, front width -0.09, temple +1.43, rim -1.07, front depth +0.03, overall
  depth +0.07; nose pads missing; IoU min 0.904 (0.921), SSIM min 0.954 (0.964); 7,476,380 bytes,
  311,272 triangles; failed: A, DBL, rim thickness, components. PASSED ALL: no.
- M1 J3 clean (rimless): time 1.1 s; Chamfer 0.333 mm, H95 0.79 mm, max 8.5 mm, F@0.5 0.925, F@1
  0.958; A -0.33, B -0.50, DBL -0.19, front width +0.44, temple +0.59, rim and front depth not
  applicable, overall depth +0.07; right lens opening distorted, nose pads missing; IoU min 0.867
  (0.885), SSIM min 0.939 (0.954); 5,852,836 bytes, 243,616 triangles; failed: Chamfer, components,
  IoU. PASSED ALL: no.
- M1 J4 clean (Khronos aviator sunglasses, the frame not made by me): time 1.4 s; Chamfer 1.085 mm,
  H95 3.26 mm, max 6.2 mm, F@0.5 0.362, F@1 0.625; A -0.85, B -0.75, DBL +0.10, front width +0.37,
  temple -0.32, rim +0.28, front depth +1.83, overall depth -1.88; rims, bridge, hinges and arms
  distorted, nose pads missing; IoU min 0.790 (0.834), SSIM min 0.821 (0.855); 13,462,144 bytes,
  560,684 triangles; failed: A, B, front depth, Chamfer, H95, both F-scores, components, IoU, SSIM.
  PASSED ALL: no. SEEN (`results/frame3d/sheets/visual_m1_judging_clean_J4.png`): the aviator shape
  is right; the arms are too thick and silver (the true arms are black plastic with logos: M1 gives
  the whole frame one material); the lenses are flat dark grey without the true blue-purple
  iridescence.
- M1 J1 degraded: time 1.5 s; Chamfer 0.246, H95 0.87, max 3.0, F@0.5 0.872, F@1 0.965; A -0.08, B
  +0.73, DBL +0.10, front width +1.36, temple +6.14, rim -0.65, front depth +0.32, overall depth
  +0.21; nose pads distorted; IoU min 0.937 (0.946), SSIM min 0.880 (0.895); 13,496,324 bytes,
  562,128 triangles; failed: temple, B, front width, rim, components, SSIM. PASSED ALL: no.
- M1 J2 degraded: FAILED. Error: "lens openings not found in the front photo (found [])"; no 3D file
  (`logs/r21-judging-m1.log`; error re-read by a diagnostic re-run into `work/frame3d-tmp/`, not
  counted). Cause (JUDGEMENT from the error and the T2 tuning runs): with noise and blur the 1.2 mm
  silver rim breaks into gaps against the grey background, so the openings are no longer closed.
- M1 J3 degraded: time 1.0 s; Chamfer 0.340, H95 0.82, max 8.5, F@0.5 0.923, F@1 0.957; A +0.05, B
  -0.25, DBL -0.52, front width +0.67, temple -0.09, overall depth -0.70; nose pads missing; IoU min
  0.853 (0.875), SSIM min 0.932 (0.946); 5,964,956 bytes, 248,288 triangles; failed: DBL, front
  width, Chamfer, components, IoU. PASSED ALL: no.
- M1 J4 degraded: time 1.6 s; Chamfer 1.089, H95 3.25, max 6.2, F@0.5 0.358, F@1 0.623; A -0.58, B
  -0.50, DBL -0.45, front width +0.39, temple -0.83, rim +0.30, front depth +1.79, overall depth
  -1.84; rims, bridge, hinges, arms distorted, nose pads missing; IoU min 0.787 (0.830), SSIM min
  0.820 (0.853); 13,602,208 bytes, 566,540 triangles; failed: A, front depth, Chamfer, H95,
  F-scores, components, IoU, SSIM. PASSED ALL: no.
- Usable file (subtopic 5): every M1 file loads and renders in three.js r160 (all 7 runs rendered the
  4 held-out views without error; `render.log` files); every part is watertight; but 5.9 to 13.6 MB
  and 243,616 to 566,540 triangles: 2 to 4.5 times the 3 MB budget and 1.6 to 3.8 times the 150,000
  triangle budget (cause: the 0.25 mm marching-cubes grid; reducing the triangles was NOT TRIED).
- Materials (subtopic 4; MEASURED, `results/frame3d/materials_m1.json`): frame colour J1 estimated
  (0.020, 0.017, 0.017) against true (0.030, 0.025, 0.025) linear; J2 metal (0.89, 0.89, 0.90) against
  (0.88, 0.88, 0.90); J3 gun-metal estimated 0.85 against true 0.42 (M1's "brighten metal" rule is wrong
  for dark metal); J3 lens transmission estimated (1.00, 0.82, 0.58) against (0.68, 0.50, 0.32) from
  the true material's numbers (too light: the photo's tone mapping and the lens's own rendering do not
  follow the simple ratio M1 assumes); J4's lenses get their darkness from a dark base colour and
  iridescence, not from volume attenuation, so a parameter comparison does not apply there (the SSIM
  above judges their look).

**R.1b M1 measured again with measure.py v2 (21:09 to 21:12; `logs/r21-remeasure-all-v2.log`; files`eval/m1_judging_<cond>_<ID>/summary_v2.json`). These SUPERSEDE R.1's geometry numbers;
dimensions, components, visual and file numbers did not change (they do not use the fixed code).**
- J1 clean: Chamfer 0.204 mm (v1 0.219), H95 0.77 (0.85), max 2.4 (2.5), F@0.5 0.896 (0.877), F@1 0.974 (0.970).
- J2 clean: Chamfer 0.233 (0.240), H95 0.47 (0.52), max 9.0, F@0.5 0.953 (0.948), F@1 0.974.
- J3 clean: Chamfer 0.333, H95 0.78 (0.79), max 8.5, F@0.5 0.926 (0.925), F@1 0.959 (0.958).
- J4 clean: Chamfer 1.085, H95 3.26, max 6.2, F@0.5 0.363 (0.362), F@1 0.625.
- J1 degraded: Chamfer 0.231 (0.246), H95 0.80 (0.87), max 3.0, F@0.5 0.889 (0.872), F@1 0.970 (0.965).
- J2 degraded: FAILED (no file), as before.
- J3 degraded: Chamfer 0.339 (0.340), H95 0.81 (0.82), F@0.5 0.924 (0.923), F@1 0.958 (0.957).
- J4 degraded: Chamfer 1.089, H95 3.25, max 6.1 (6.2), F@0.5 0.358, F@1 0.622 (0.623).
- Pass or fail of every limit is the same as in R.1; PASSED ALL: no on every run.

**R.2 M2 (visual hull, 49 lit turntable photos), judged 19:10 to 19:38 (written 19:38).** Measured
with v2 unless marked v1. Times are the method's own process.
- M2 J1 clean: time 36.3 s; v1: Chamfer 1.83 mm, H95 10.98 mm, F@1 0.734, IoU min 0.509, SSIM min 0.885.
  v2 (21:12, supersedes): Chamfer 1.824 mm, H95 10.98, max 19.5, F@0.5 0.566, F@1 0.735; A -0.40, B -0.98, DBL
  +0.45, front width +0.85, temple +4.88, rim +0.77, front depth +2.41, overall depth +1.00; bridge and nose pads
  distorted; IoU min 0.509 (0.614), SSIM min 0.885 (0.900); 8,967,620 bytes, 373,610 triangles. The clear
  lenses are missing (as in tuning). PASSED ALL: no.
- M2 J2 clean (thin silver round): time 24.8 s; v1: Chamfer 7.38 mm, H95 31.4 mm, F@1 0.335, IoU min 0.108,
  SSIM min 0.955. v2 (21:13, supersedes): Chamfer 7.362, H95 31.42, max 42.9, F@1 0.336; rims, lens openings,
  nose pads missing; front width +0.70, temple +0.94; 1,434,872 bytes, 59,732 triangles. PASSED ALL: no. SEEN (`results/frame3d/sheets/visual_m2_judging_clean_J2.png`):
  the rims are gone except short pieces of their tops, no lenses, the arms are there. The SSIM stays
  high (0.955) while most of the frame is missing: on a thin object most of the compared box is plain
  background, so SSIM says little here; the silhouette IoU (0.108) shows the failure.
- M2 J3 clean (rimless, brown tinted lenses): time 35.5 s; Chamfer 0.758 mm, H95 1.71 mm, max 9.4 mm,
  F@0.5 0.426, F@1 0.700; A, B, DBL not measurable (the tinted lenses are inside the hull, not a
  separate part: P.7 note); front width +0.63, temple +1.66, overall depth +0.79; lens openings and
  nose pads missing; IoU min 0.918 (mean 0.929), SSIM min 0.910 (0.920); 6,981,228 bytes, 290,850
  triangles. PASSED ALL: no.
- M2 J4 clean (aviator, dark lenses): time 43.2 s; Chamfer 1.571 mm, H95 4.96 mm, max 7.6 mm, F@0.5
  0.303, F@1 0.409; A, B, DBL not measurable (same reason); front width +1.04, temple +0.13, front
  depth +0.88, overall depth +0.90; rim thickness +50.63 mm is a measuring artifact: the closed gap between
  the aviator's two bridge bars was read as a lens "opening" (MEASURED: `results/frame3d/eval/
  m2_judging_clean_J4/geometry_dims_components_v2.json`, dims_recon.lens_boxes: one box only, x -18.3 to
  +18.3 mm, y 40.3 to 55.5 mm, centred at x = 0; found by monitor A, re-read by me at 20:27); rims, bridge, hinges distorted, nose pads missing, lens
  openings missing; IoU min 0.936 (0.958), SSIM min 0.797 (0.863); 14,252,856 bytes, 593,814
  triangles. SEEN (`results/frame3d/sheets/visual_m2_judging_clean_J4.png`): the outline is very close
  (IoU up to 0.974) but the surface is lumpy (voxel steps visible on the lenses) and everything is one
  dark colour. PASSED ALL: no.
- M2 J1 degraded: time 30.2 s; Chamfer 1.867, H95 10.90, F@0.5 0.523, F@1 0.731; A -0.85, B -1.00,
  DBL +0.95, front width +1.37, temple +4.73, rim +1.12, front depth +2.56, overall depth +1.14; bridge
  and nose pads distorted; IoU min 0.507 (0.609), SSIM min 0.870 (0.886); 9,232,768 bytes, 384,682
  triangles. PASSED ALL: no.
- M2 J2 degraded: time 24.1 s; Chamfer 7.80, H95 31.5, F@1 0.300; rims and lens openings missing,
  temple -34.5 mm (an arm partly lost); IoU min 0.067; 916,712 bytes, 38,120 triangles. PASSED ALL: no.
- M2 J3 degraded: time 28.7 s; Chamfer 0.808, H95 1.76, F@0.5 0.388, F@1 0.672; A, B, DBL not
  measurable; front width +0.89, temple +1.94, overall depth +0.90; lens openings and nose pads
  missing; IoU min 0.864, SSIM min 0.892; 6,919,504 bytes, 288,268 triangles. PASSED ALL: no.
- M2 J4 degraded: time 40.8 s; Chamfer 1.588, H95 5.09, max 7.5, F@0.5 0.265, F@1 0.407; A, B, DBL not
  measurable; front width +1.15, temple +2.22, front depth +0.98, overall depth +1.05, rim thickness +49.98
  (same artifact as clean); rims, bridge, hinges distorted, lens openings and nose pads missing; IoU min 0.916
  (0.940), SSIM min 0.786 (0.852); 14,406,644 bytes, 600,220 triangles. PASSED ALL: no.
- Usable file: every M2 file is one watertight part (marching cubes) that rendered in three.js, but in 3 to
  16 separate pieces (J1 clean 16, J2 8, J3 4, J4 15; degraded 3, 16, 4, 16: loose bits of the carving);
  0.9 to 14.4 MB and 38,120 to 600,220 triangles (up to 4.8 times the 3 MB budget). No separate lens part,
  one colour. [Corrected 20:27: first written as "one closed surface" with ranges up to 14.3 MB / 593,814.]

**R.3 M2b (visual hull from the BACKLIT turntable), judged 19:37 to 20:12:19 (written 20:10, completed 20:12). All v2.**
- M2b J1 backlit: time 86.3 s; Chamfer 1.180 mm, H95 3.29 mm, max 4.7 mm, F@0.5 0.473, F@1 0.615;
  A -0.30, B -0.82, DBL +0.40, front width +0.78, temple +3.72, rim +0.55, front depth +2.37, overall
  depth +0.72; bridge and nose pads distorted; IoU min 0.974 (mean 0.981), SSIM min 0.863 (0.899);
  15,798,236 bytes, 658,128 triangles. PASSED ALL: no (A and DBL within ±0.5 mm).
- M2b J2 backlit (thin silver round): time 63.4 s; Chamfer 0.601, H95 1.36, max 3.9, F@0.5 0.403, F@1
  0.849; A +2.86, B +1.36, DBL -2.92 (the lens parts are wider than the true openings: they take in part
  of the rim), front width +0.70, temple +2.12, overall depth +0.61; lens openings and nose pads
  distorted; IoU min 0.953 (0.970), SSIM min 0.931 (0.961); 7,092,180 bytes, 295,372 triangles. SEEN
  (`results/frame3d/sheets/visual_m2b_judging_backlit_J2.png`): the whole thin frame is there (rims,
  bridge, arms) and the lenses show as faint rippled discs. Compare M2 lit on J2: rims lost, IoU 0.108.
  PASSED ALL: no.
- M2b J3 backlit (rimless, brown tint): time 64.0 s; Chamfer 0.610, H95 1.37, max 4.4, F@0.5 0.418, F@1
  0.850; A +0.89, B +0.89, DBL -0.61, front width +0.60, temple +1.14, overall depth +0.41; nose pads
  distorted; IoU min 0.960 (0.975), SSIM min 0.919 (0.958); 7,092,464 bytes, 295,388 triangles. PASSED
  ALL: no.
- M2b J4 backlit (aviator, dark lenses): time 98.9 s; Chamfer 1.398, H95 3.53, max 5.8, F@0.5 0.335,
  F@1 0.451; A -38.96, B -38.56, DBL -24.36: the dark lenses are as dark as the frame in the backlit
  photos, so they went into the "frame" carving and only small fragments became "lens" parts, which the
  measure then boxed (a failure of the brightness split, not of the size); its lens material came out fully
  clear, transmission (1, 1, 1), for these dark lenses: a material miss; front width +0.99, temple
  +1.62, front depth +0.89, overall depth +0.79; rim thickness +51.18 (artifact as in R.2); rims and
  bridge and nose
pads distorted, lens openings missing; IoU min 0.957 (0.975), SSIM min 0.714 (0.824); 15,212,000
  bytes, 633,718 triangles. PASSED ALL: no.
- M2b J1 backlit_degraded: time 99.4 s; Chamfer 1.230, H95 3.43, F@0.5 0.469, F@1 0.607; A -0.30, B
  -0.67, DBL +0.40, front width +0.76, temple +5.18, rim +0.55, front depth +2.58, overall depth +0.59;
  bridge, nose pads distorted; IoU min 0.979, SSIM min 0.864; 16,089,408 bytes, 670,260 triangles.
  PASSED ALL: no.
- M2b J2 backlit_degraded: time 73.0 s; Chamfer 0.707, H95 1.49, F@0.5 0.333, F@1 0.763; A +3.22, B
  +1.64, DBL -3.32, front width +0.70, temple +1.82, overall depth +0.69; lens openings, nose pads
  distorted; IoU min 0.954, SSIM min 0.933; 7,168,976 bytes, 298,572 triangles. PASSED ALL: no.
- M2b J3 backlit_degraded: time 70.7 s; Chamfer 0.720, H95 1.51, max 4.9, F@0.5 0.368, F@1 0.736; A +2.78,
  B +1.11, DBL -2.60 (lens parts wider than the true lenses; the clean run had A +0.89), front width +0.60,
  temple +2.14, overall depth +0.60; nose pads distorted; IoU min 0.956, SSIM min 0.917; 7,177,136 bytes,
  298,924 triangles. PASSED ALL: no.
- M2b J4 backlit_degraded: time 107.8 s; Chamfer 1.414, H95 3.54, max 5.8, F@0.5 0.327, F@1 0.449; A
  -33.10, B -36.68, DBL -25.24 (same lens-split failure as clean), front width +0.87, temple +0.95, front
  depth +0.79, overall depth +1.00; rims and bridge distorted, lens openings missing; IoU min 0.965, SSIM
  min 0.711; 15,406,540 bytes, 641,818 triangles. PASSED ALL: no.
- Lens tint from the backlit photos (MEASURED, `results/frame3d/m2b/judging/<cond>/<ID>_m2b.json`):
  J3 (0.701, 0.593, 0.443) against the true (0.682, 0.500, 0.319) from the true material's numbers:
  closer than M1's estimate from lit photos (1.00, 0.82, 0.58), still too light in blue. Clear lenses
  (J1, J2) were given a grey transmission of 0.818 though they are clear (true 1.0): the assumed 0.92
  reflection loss is not enough to explain the photo ratio; a false grey tint.
- Usable file: 7.1 to 16.1 MB and 295,372 to 670,260 triangles (up to 5.4 times the 3 MB budget);
  frame and lenses are separate parts (lens_L, lens_R) where the split worked.

**R.4 M5 (M2's lit hull + lenses fitted into the hull's openings), judged 20:12 to about 20:25 on 4 of 8
planned runs (P.8 change 6). All v2. (written 20:23)**
- M5 J1 clean: time 47.3 s; Chamfer 0.389 mm, H95 0.97 mm, max 2.6 mm, F@0.5 0.759, F@1 0.956; A -0.40,
  B -0.98, DBL +0.45, front width +0.85, temple +4.88, rim +0.77, front depth +2.41, overall depth +1.00;
  left rim, bridge, nose pads distorted; IoU min 0.965 (mean 0.975), SSIM min 0.891 (0.902); 47,530,292
  bytes, 1,980,310 triangles (the lenses were extruded on a 0.1 mm grid: 16 times the 3 MB budget).
  Against M2 alone on the same 3D hull (R.2, J1 clean, both v2): Chamfer 1.824 -> 0.389 mm, F@1 0.735 -> 0.956,
  IoU min 0.509 -> 0.965. SEEN (`results/frame3d/sheets/visual_m5_judging_clean_J1.png`): outline and lenses very
  close to the true frame; the rims' surface is bumpy and the arms look thicker. PASSED ALL: no.
- M5 J2 clean: time 25.5 s; Chamfer 7.362, H95 31.4, F@1 0.336; rims and lens openings missing (M2's hull
  had lost the rims, so there were no openings to put lenses in); IoU min 0.108; 1,435,252 bytes. PASSED
  ALL: no.
- M5 J1 degraded: time 43.7 s; Chamfer 0.432, H95 1.03, F@0.5 0.718, F@1 0.944; A -0.85, B -1.00, DBL
  +0.95, front width +1.37, temple +4.73, rim +1.12, front depth +2.58, overall depth +1.14; both rims,
  bridge, nose pads distorted; IoU min 0.949, SSIM min 0.878; 47,490,644 bytes, 1,978,682 triangles.
  PASSED ALL: no.
- M5 J2 degraded: time 24.8 s; Chamfer 7.801, H95 31.5, F@1 0.300; rims and lens openings missing (same as M2,
  no openings to fill), temple -34.5; IoU min 0.067; 917,092 bytes, 38,120 triangles. PASSED ALL: no.
- M5 J3, J4 (both conditions): NOT RUN (P.8 change 6).

**R.5 M4 (TripoSR, one photo, CPU), judged 20:23 to 21:06, all 8 runs (written 20:52, completed 21:08). All v2.**
- M4 J1 clean: time 153.8 s; Chamfer 4.626 mm, H95 15.4 mm, max 35.7 mm, F@0.5 0.121, F@1 0.222; A +0.52, B
  -4.02, DBL +1.25, front width +8.36, temple -21.2, front depth +1.39, overall depth -28.6; rims, bridge,
  nose pads, left hinge, both arms missing, lens openings and right hinge distorted; IoU min 0.252 (0.294),
  SSIM min 0.750 (0.785); 593,292 bytes, 24,676 triangles. PASSED ALL: no.
- M4 J2 clean (thin silver round): time 138.3 s; Chamfer 23.9 mm, H95 95.8 mm, F@1 0.046; every component
  missing; front width -33.5, temple -80.4; IoU min 0.048 (0.069), SSIM min 0.907; 176,784 bytes, 7,292
  triangles. PASSED ALL: no.
- M4 J3 clean (rimless, tinted): time 151.0 s; Chamfer 3.970, H95 17.1, F@1 0.152; A, B, DBL not
  measurable (no lens part, no opening); front width -15.7, temple -109.7 (arms mostly lost), overall depth
  -14.7; lens openings, nose pads, a hinge, both arms missing; IoU min 0.352 (0.446), SSIM min 0.872;
  578,412 bytes, 24,006 triangles. PASSED ALL: no.
- M4 J4 clean (aviator): time 150.2 s; Chamfer 8.592, H95 18.2, max 31.8, F@0.5 0.032, F@1 0.064; A, B, DBL not
  measurable; front width +12.7, temple -13.3, overall depth -22.5; rims, bridge, nose pads, a hinge, both
  arms missing; IoU min 0.248 (0.432), SSIM min 0.744 (0.775); 1,026,308 bytes, 42,716 triangles. PASSED ALL: no.
- M4 J1 degraded: time 135.4 s; Chamfer 5.140, H95 16.3, max 43.6, F@0.5 0.111, F@1 0.213; A, B, DBL not
  measurable (only one opening found); front width +9.59, temple -8.75, front depth +2.08, overall depth -23.5;
  rims, bridge, pads, hinges, arms missing; IoU min 0.282, SSIM min 0.731; 627,132 bytes, 26,088 triangles.
  PASSED ALL: no.
- M4 J2 degraded: time 130.7 s (evaluated in chain 3); Chamfer 20.47, H95 38.3, F@1 0.023; every component
  missing; front width -38.6, temple -109.0, overall depth -50.4; IoU min 0.005 (0.038), SSIM min 0.893; 130,036
  bytes, 5,322 triangles. PASSED ALL: no.
- M4 J3 degraded: time 67.0 s; Chamfer 3.260, H95 14.0, F@0.5 0.122, F@1 0.246; A, B, DBL not measurable; front
  width +6.37, temple -75.5, overall depth -16.6; lens openings, bridge, pads, a hinge, both arms missing; IoU
  min 0.439 (0.510), SSIM min 0.868; 528,252 bytes, 21,932 triangles. PASSED ALL: no.
- M4 J4 degraded: time 66.8 s; Chamfer 4.351, H95 14.8, F@0.5 0.124, F@1 0.234; every component missing or not
  measurable; front width +15.6, temple -22.8, overall depth -18.7; IoU min 0.347 (0.499), SSIM min 0.752;
  1,064,512 bytes, 44,308 triangles. PASSED ALL: no.
- Time note: the clean runs took 138 to 154 s, J1 and J2 degraded 135
and 131 s, and the last two 67 s: the speed of the same run on this laptop
  changes by about 2 times with the other load at that moment (E.5).
- Usable file: small (0.13 to 1.06 MB, 5,322 to 44,308 triangles: inside the web budget), one
watertight part (in 1 to 26 pieces: J1 2, J2 17, J3 25, J4 1; degraded J1 1, J2 26, J3 18, J4 1) with one colour and no lens part; but the shape is wrong (above).

**R.0 Re-measure with v2 finished 21:22 (`logs/r21-remeasure-all-v2.log`, `logs/r21-chain3.log`).** All 35 judging
runs now have `summary_v2.json`; the 16 tuning 3D files still on disk have `<ID>_compare_v2.json` (list in
`results/frame3d/tuning_v2_list.json`). The tuning numbers moved by at most 0.03 mm Chamfer and 0.02 in F-score
(for example M2 T1 run 1: 1.700 -> 1.688 mm; M2b T1: 1.008 -> 0.998; M5 check T1: 0.355 -> 0.346 mm, F@1 0.971 ->
0.970; M4 printed T1: 7.311 -> 7.305), so no tuning decision depended on the bug. M1's six tuning runs of 17:42
to 18:00 stay "measured with the pre-fix tool; GLB deleted; not re-measured" (E.1). The first M1 run (17:38)
re-measured: Chamfer 0.541 mm (v1 0.557), F@1 0.803 (0.796). M4's first good run and its 19:08 camera-size run
give the same v2 numbers (Chamfer 3.280 mm, F@1 0.296), as expected from identical files. No re-measure was
skipped by the memory gate.

**R.7 All judged methods side by side, v2 numbers (MEASURED; `results/frame3d/methods_overview_v2.json`,
printed by `scripts/frame3d/compare_methods.py` at 21:13).** Chamfer in mm / F@1 per frame J1, J2, J3, J4.
- M1 clean: 0.204/0.974, 0.233/0.974, 0.333/0.959, 1.085/0.625. Degraded: 0.231/0.970, FAILED, 0.339/0.958,
  1.089/0.622. Time 1.0 to 1.6 s.
- M2 clean: 1.824/0.735, 7.362/0.336, 0.758/0.700, 1.571/0.409. Degraded: 1.867/0.731, 7.801/0.300,
  0.808/0.672, 1.588/0.407. Time 24 to 43 s.
- M2b backlit: 1.180/0.615, 0.601/0.849, 0.610/0.850, 1.398/0.451. Degraded: 1.230/0.607, 0.707/0.763,
  0.720/0.736, 1.414/0.449. Time 63 to 108 s.
- M5 (4 of 8 runs): clean 0.389/0.956, 7.362/0.336; degraded 0.432/0.944, 7.801/0.300. Time 25 to 47 s.
- M4: clean 4.626/0.222, 23.917/0.046, 3.970/0.152, 8.592/0.064; degraded 5.140/0.213, 20.472/0.023,
  3.260/0.246, 4.351/0.234. Time 67 to 154 s.
- Limits for comparison (P.7): Chamfer at most 0.25 mm, F@1 at least 0.95. Met together only by M1 on J1 and
  J2 clean and J1 degraded; no run met every
limit (35 of 35 measured runs "PASSED ALL: no"; the 36th, M1 J2 degraded, failed with no file).
- JUDGEMENT on the pattern: M1 is best where its built-in idea of a frame matches (my own frames J1 to J3) and
  drops on the frame made by someone else (J4); the hulls are steadier across frames in outline (IoU 0.92 to
  0.98 when the silhouettes are good) but never thin enough in depth; M4 is far off everywhere.

**R.6 Side by side (SEEN, opened 21:00): `results/frame3d/sheets/final_J1.png` to `final_J4.png`** (held-out
views V1 and V2, clean or backlit inputs; M5 only where it was run).
- J1 (acetate): every method gives a recognisable frame. M1 is the cleanest but its rim edges are uneven; M2,
  M2b and M5 have lumpy (voxel) surfaces, M2 has no lenses, M5 has; M4 is lumpy, its arms start in the wrong
  place and bend wrongly.
- J4 (Khronos aviator): M1 has the right outline but silver, too-thick arms; M2 is a dark lumpy shape; M2b came
  out BLUE all over (its frame colour is the median colour of the lit photo, which the dark blue-iridescent
  lenses dominated, then "brightened" as metal: a material miss); M4 is a dark lumpy shape with thick arms.
  None shows the true silver frame, black printed arms and coloured lens coating together.

## E. Experiments (all on synthetic renders; see P.1 for what that does not prove)

**E.0 The test set as built (MEASURED, files named).**
- True models: `results/frame3d/gt/T1..J3/<ID>.glb` (made by `gt_frames.py`, 15,652 to 25,212
  triangles, every part watertight) and J4 = `work/downloads/sunglasses-khronos/SunglassesKhronos.glb`
  (371,188 bytes; downloaded 17:14 from raw.githubusercontent.com; licence file beside it).
- Pictures: `results/frame3d/renders/<ID>/{product,ring,heldout}/` (photo, mask, plate; 164 per
  frame), rendered by `render.js` + `web/render.html` in headless Chrome on the Intel UHD GPU (WebGL2,
  ANGLE D3D11); about 5 s per frame. Degraded copies: `results/frame3d/renders_degraded/` (104 per
  frame). SEEN: `results/frame3d/sheets/gt_inputs_overview.png` and `gt_views_check.png` (all seven
  frames look like glasses; clear lenses show the background; J4's lenses are dark and iridescent).
  NOTE 19:19 (monitor A): those two sheets (17:26 and 17:27) show T1 and J1 BEFORE their rebuild at
  17:28:35 (lens groove 0.6/0.5 mm -> 0.05 mm); the rebuilt T1 and J1 were rendered 17:28:37 to 17:28:54
  (`logs/r21-render-capture-T1J1.log`). All of this was before the protocol was fixed at 17:30.
  J4's `printed.json` says "corrected at 17:35" but the file's last write is 17:34:22 (wording only;
  still before the first method run at 17:38:51).
- Measuring floor (the true model measured against itself, two different samplings; MEASURED,
  `results/frame3d/floor/J1_vs_itself.json`): Chamfer 0.057 mm, H95 0.112 mm, F-scores 1.0. Errors
  below about 0.06 mm (Chamfer) cannot be seen by this measure. [SUPERSEDED 19:19: that file was
  overwritten at 18:23 and the 18:23 numbers were wrong (bug, P.8 change 3); the v2 floors of all
  seven true models are given in E.0b when re-measured.]
- E.0b Measuring floors with measure.py v2 (MEASURED 21:08 to 21:09, `results/frame3d/floor/<ID>_vs_itself_v2.json`,
  true labels on BOTH sides; printed by `scripts/frame3d/floors_table.py`): Chamfer 0.041 to 0.059 mm, H95
  0.079 to 0.115 mm, maximum 0.157 to 0.236 mm, F@0.5 and F@1 1.000 for all seven; every component present
  (J4's lens openings too, now that its lenses are read as lenses on both sides); dimension errors 0 except front
  depth within ±0.007 mm (a sampling effect); rim thickness and front depth not applicable on the rimless J3
  and T3. Hidden true surface left out of recall: 0.5% (J4) to 9.8% (T1). So the measure's own noise is about
  0.06 mm on Chamfer and 0.24 mm at worst; M1 J1's v1 maximum of 2.5 mm is far above this v2 floor.

**E.1 M1, parametric builder from 3 product photos + printed size (`scripts/frame3d/m1_parametric.py`).**
- What it does: segments each photo against its plate; finds the two lens openings in the front
  photo (holes for clear lenses; large blobs for tinted ones, with the rim removed by colour for
  full-rim tinted frames); real size from the printed A + DBL = the distance between the two opening
  centres; front curve (wrap) and front depth from the top photo (with the camera geometry: the top
  camera sees the back face of the front, which the first version did not know and so read the
  depth 2.6 mm too thick on T1); arm paths from the top photo (sideways) and the side photo (up and
  down); arms seen through/next to the rims in the front photo removed by projecting M1's own arms
  into the front camera; front = the front mask extruded on a 0.25 mm voxel grid and bent by the
  wrap; lenses = the openings, 2 mm thick; hinge = a small block (assumed shape); materials: frame
  colour = median colour of frame pixels, metal or plastic from the product page, lens tint = photo /
  plate inside the openings.
- Tuning record (tuning frames only; every run kept in `results/frame3d/m1/tuning/tuning_log.csv`,
  6 runs from 17:42 to 18:00): (1) base; (2) arm removal added; (3) front threshold 40 for acetate and
  30 for metal: metal 30 lost T2-degraded's openings (FAILED), so metal stayed at 14; (4) arm tracking
  stop near the front (no change); (5) skip columns without an arm run (small change); (6) stop the
  side-photo arm tracking where its run grows taller than 3 times the arm's height (fixed T1-degraded:
  temple error from +6.66 to +3.26 mm, hinges back to "present"). The first run (17:42) was measured
  before protocol change 2. Frozen at 18:01 (copy `results/frame3d/m1/m1_parametric_FROZEN_1801.py`,
  SHA-256 953B39F2...36E30). Last tuning run (T1, T2, T3; clean / degraded): A error -0.10 / +0.02,
  +0.27 / +0.10, -0.18 / -0.43 mm; Chamfer 0.172 / 0.218, 0.287 / 0.301, 0.272 / 0.270 mm; nose pads
  never "present".
- ADDED 19:19 (monitor A): one more M1 tuning run is not in that CSV: the very first M1 run, 17:38:51,
  T1 clean, output `results/frame3d/m1/tune/clean/T1.glb`, evaluated with `evaluate.ps1` (renders and
  `results/frame3d/eval/m1_tune_clean_T1/`): Chamfer 0.557 mm, H95 1.59 mm, F@1 0.796, front depth
  +2.61 mm, rim +1.2 mm; SEEN `results/frame3d/sheets/visual_m1_tune_clean_T1.png` (front too thick).
  So the "first run (17:42)" above is the second; the 17:38 run was measured before protocol change 2.
- MARKED 19:53 (lead's order): the six M1 tuning runs in the CSV above (17:42 to 18:00) were ALL measured
  with the pre-fix measuring tool (v1; P.8 change 3), and their 3D files were deleted at 19:12 (disk clean-up)
  before the bug was found. So every number in this tuning record from those runs is "measured with the
  pre-fix tool; GLB deleted; not re-measured" and is not quoted anywhere as fixed. Only the 17:38 run's file
  (`results/frame3d/m1/tune/clean/T1.glb`) still exists; it is re-measured with v2. From now on nothing is
  deleted before the final measuring is done.
- Judging results: see section R (all five measures per frame).

**E.2 M2, visual hull from the 49 lit turntable photos (`scripts/frame3d/m2_visual_hull.py`).**
- What it does: silhouette = colour difference to the plate above 14; carving on a 1.2 -> 0.6 -> 0.3
  mm voxel grid; smoothing; marching cubes; one colour from the photos. Uses no frame-type facts.
- Tuning record (`results/frame3d/m2/tuning/tuning_log.csv`, tuning frames, clean only): run 1
  (smoothing 0.7, a voxel carved if ONE view says "outside"): T1 Chamfer 1.70 mm, H95 10.1 mm. SEEN in
  `results/frame3d/sheets/visual_m2_tune_base_clean_T1.png`: the shape is right but the clear lenses
  are missing (a clear lens shows the background, so no silhouette contains it) and the surface is
  rough. Run 2 (smoothing 1.2): no real change (T1 1.70); T2 (thin silver metal): Chamfer 6.41 mm,
  recall at 1 mm only 0.23 while precision at 0.5 mm was 0.99: what the hull kept was in the right
  place, but the thin silver rims were carved away (silver reflects the grey studio, so in many
  photos the rim is not different enough from the background); T3 (rimless): arms lost (temple
  -30 mm). Run 3 (a voxel carved only if 3 views say "outside"): T3 arms back (temple +3.45 mm,
  Chamfer 0.75), T1 unchanged 1.70, T2 still without rims (Chamfer 6.16). FROZEN 18:43 with run 3's
  settings (copy `results/frame3d/m2/m2_visual_hull_FROZEN_1843.py`). Three tries did not fix thin
  silver metal, so the capture was changed instead (M2b, rule 25).
- ADDED 19:19 (monitor A): failed tuning runs that the CSV also holds: three rows "smooth12" at
  18:13:29 to 18:13:30, FAILED with "json.decoder.JSONDecodeError" (my quoting of the settings in the
  window's command line; no hull was made), and the 18:13:55 run's T2 "MEASURE FAILED": I stopped that
  slow measurement at 18:26 (see the measuring note); T2 of run 2 was measured afterwards by hand into
  `results/frame3d/m2/tuning/smooth12/clean/T2_compare.json` (the 6.41 mm above).
- Measuring note: the T2 measurement of run 2 ran over 5 minutes; cause found by a stack dump: the
  nearest-point search for true points far (over 5 mm) from a thin reconstruction. Since 18:33
  measure.py gives points farther than 5 mm their distance from a 1-in-20 subsample (error under
  about 0.3 mm on distances over 5 mm; no pass limit is near 5 mm). M1's judging results were measured
  again with this code at 18:53 (`logs/r21-remeasure-m1.log`) so all methods share one measure.

**E.3 M2b, visual hull from a BACKLIT turntable (`scripts/frame3d/m2b_backlit.py`).** New capture,
same cameras: white glowing backdrop, dark room (as the "backlit neutral background" of Fittingbox's
patent, desk-a 1.6), 49 photos + plates per frame, also degraded (`renders/<ID>/ring_backlit/`).
SEEN (`results/frame3d/sheets/backlit_check.png`): metal frames are black lines on white; clear
lenses are light grey; J4's dark lenses are as black as its frame. Two carvings: "all" (darker than
the backdrop by over 12: frame + lenses) and "frame" (darker by over 120); lens = all minus frame.
- Tuning record (one run so far, tuning frames, backlit clean; `results/frame3d/m2b/tuning/tuning_log.csv`):
  T1 Chamfer 1.01 mm, F@1 0.62, front depth +2.56 mm; T2 Chamfer 0.58 mm, F@1 0.87 (the silver rims
  are now there), A +2.97 mm (the lens part is wider than the true opening); T3 Chamfer 0.60, F@1
  0.84, A +0.53 mm. JUDGEMENT: the backlit capture fixes the missing thin metal; the hull is still too
  thick where no view sees between parts (front depth), a known limit of any visual hull (desk-b E6).
  ADDED 19:19 (monitor A): the same tuning run's lens results, from the compare files: T1 lens_L and
  lens_R "missing" (no lens part separated); T2 lens_L, lens_R and both lens openings "distorted", B
  +1.54 mm, DBL -3.02 mm; so the lens split by brightness did not work well on the tuning frames,
  while T2's rims were "present".

**E.4 M3 (partial), classic photogrammetry's first step with known cameras (`scripts/frame3d/m3_features.py`).**
SIFT features (OpenCV) in the 49 lit ring photos, matched between neighbouring views, triangulated
with the known cameras, kept if they reproject within 2 pixels. No dense step: COLMAP's dense
reconstruction needs an NVIDIA GPU (desk-b B11) and none is on this PC; so M3 gives points, not a
3D file, and it is judged only on its points. Not tuned (standard settings). Results (MEASURED,
`results/frame3d/m3/judging/<cond>/<ID>_m3_eval.json`, synthetic renders):
- Clean: J1 984 points, 36% within 0.5 mm of the true surface, they cover 3.1% of the surface
  (within 1 mm); J2 724 points, 73%, 3.2%; J3 1,120 points, 75%, 4.4%; J4 3,563 points, 84%, 8.0%.
  Degraded: J1 927, 32%, 2.9%; J2 847, 66%, 3.3%; J3 1,138, 68%, 4.3%; J4 4,471, 81%, 10.1%.
  Median keypoints per photo: 92 to 302 (clean), 137 to 446 (degraded; noise adds features).
  Time 13 to 16 s per frame.
- JUDGEMENT: feature matching finds almost nothing to match on smooth plastic and thin metal (as
  desk-b C4 and E1 report for real frames); J4 does best because its arms carry printed logos. With
  3 to 10% coverage, no usable surface can be made from these points.

**E.5 M4, TripoSR single-image AI model on the CPU (`scripts/frame3d/m4_triposr.py`).**
- Getting it to run on this PC (all recorded): TripoSR's own mesh step needs the compiled torchmcubes,
  so the same density field is turned into a mesh with scikit-image marching cubes instead; trimesh
  and rembg imports are stubbed (background removed with the clean plate); transformers 5.14.1 is
  used from where it already is (another project's venv, read only) after our own numpy and torch
  2.11 are loaded (first try failed: "safetensors>=0.8.0 is required"; second: "operator
  torchvision::nms does not exist" from mixing two torch versions); the checkpoint's DINO layer names
  are those of transformers 4.x, so they are renamed on loading (third failure: "Missing key(s) in
  state_dict").
- Memory: free memory read just before the first try (between clock reads 18:47:36 and 18:53):
  3.76 GB; 3.84 GB after the failed third try; 4.28 GB just after the first good run. Nothing of the
  owner's was closed. One heavy job at a time.
- First good run (tuning frame T1, clean, between 18:47 and 18:53): 77.2 s in all (model load 16.8 s, network 18.6 s,
  density grid 256^3 40.1 s), 18,288 triangles, 439,928 bytes. Measured (synthetic render input):
  Chamfer 3.29 mm, H95 10.3 mm, F@1 0.29; front width -16.7 mm, lens width A -10.95 mm; silhouette IoU
  0.24 to 0.31. SEEN (`results/frame3d/sheets/visual_m4_tune_base_clean_T1.png`): a recognisable
  glasses shape, right way round, but about 12% too small, lumpy, arms too thick and wavy, no lenses.
  The size came from TripoSR's assumed camera (see the script); it is wrong by about 12%.
- Change after that tuning run (18:56): when the model has two lens openings seen from the front,
  M4 now scales it so that the distance between the opening centres equals the printed A + DBL (as
  M1 does); otherwise it keeps the camera-based size. It finds the openings with the same function
  the measuring script uses (shared code, disclosed: the method sets exactly the quantity A + DBL
  that is later measured, as any "scale from the printed size" does).
- Tuning run 2 (printed-size scale, T1 clean): A -1.40 mm, DBL +1.25 mm, but the whole model became
  too big elsewhere: front width +6.53 mm, temple +27.6 mm, overall depth +17.5 mm; Chamfer 7.31 mm,
  F@1 0.25 (`results/frame3d/m4/tuning/tuning_log.csv`). TripoSR's proportions are wrong, so no single
  scale fits both the lens spacing and the arms. The T2 and T3 runs of this tuning were STOPPED by me
  at 19:07 (memory, below); the log keeps a "FAILED: ?" line for the first T1 attempt, which I stopped
  at 18:59 for the same reason.
- Memory on this laptop (the lead's rule from 19:07: start a heavy job only if committed memory is at
  most 29 GB and C: has at least 1.2 GB free, because Windows' page file is on C:). Readings: at 18:58
  free RAM fell to 0.17 GB while one TripoSR process held 4.26 GB resident and 6.1 GB private; I
  stopped it (my own process; nothing of the owner's was closed). After releasing the memory-mapped
  checkpoint the process holds 2.07 GB resident / 3.72 GB private after loading, 2.46 / 4.22 GB after
  the density grid (MEASURED by psutil inside the run). Building the model on the "meta" device did
  not lower this (same 3.72 GB). Committed memory 29.54 of 32.39 GB at 19:07 (with a TripoSR run going),
  25.62 GB at 19:08 after stopping it; C: free 1.89 to 2.16 GB. A TripoSR run therefore needs about
  4.2 GB of committed memory on top of what the owner's programs use; this is part of its cost here.
  Speed varies with the load: 62.7 s and 71.5 s on idle runs, 122.8 s on a run at 19:08.
  [Label corrected 19:19: these memory readings and times were READ LIVE in the session (PowerShell and
  psutil output, the runs' printed times), not saved by a script at the time; copied by hand at about 19:19
  into `results/frame3d/m4/memory_and_time_readings.json`.]
- Every M4 run, in order (ADDED 19:19, monitor A): 18:4x three failed tries (errors above); first good
  T1 run (camera size, evaluated: Chamfer 3.29); 18:58:05 tuning "printed": T1 stopped by me at 18:59
  (memory; CSV row "FAILED: ?"), its T2 stopped at 18:59:30 before any output; 19:00 to 19:01:09 a
  printed-size T1 run by hand with memory reports (71.5 s) into the "printed" folder, overwritten by the
  next run; 19:01 to 19:02 a memory test (62.7 s, output deleted); 19:02:47 tuning "printed": T1 done
  and measured (Chamfer 7.31, CSV row 19:03:57), T2 stopped at 19:07:57 (memory), T3 never started;
  19:08 to 19:10 a camera-size T1 run with the meta-device load (122.8 s; output 439,928 bytes, the same
  size as the first good run; not measured).
- FROZEN 19:10 with the camera-based size (T1: Chamfer 3.29 mm against 7.31 mm with the printed-size
  scale; only T1 has both). Copy `results/frame3d/m4/m4_triposr_FROZEN_1910.py`.
- The judging runner now checks committed memory and C: free space before every run and writes the
  readings into its log (`logs/r21-judging-<method>.log`); it waits if the limits are not met.

**E.7b Decision at 20:03 (time; clock read 20:03:36):** each judging run takes 3 to 5 minutes with its
measurement, so after M2b the first chain is stopped and a second one (`scripts/frame3d/run_chain2.ps1`,
started by `switch_to_chain2.ps1`, log `logs/r21-switch.log`) runs M5 ONLY on J1 and J2 clean (the clear-lens
frames: for tinted lenses M5 adds nothing to M2 by its design, so its output there would be M2's), then M4 on
all frames and both conditions, then the v2 re-measure of everything. M5 on J3, J4 and on degraded pictures:
NOT RUN (time). [Changed 20:06: M5 degraded J1 and J2 were added back to chain 2, so M5 has 4 of 8 runs; J3
and J4 are not run, see P.8 change 6.]

- KILLED RUN (recorded 20:12): chain 1 reached "start m5" at 20:12:19 and its memory gate at 20:12:21, so it
  started M5 on J1 clean (python process 29736); the switch script stopped it at 20:12:27, about 6 s in,
  before any file was written (only the empty folder `results/frame3d/m5/judging/clean` exists from it;
  `logs/r21-switch.log`, `logs/r21-judging-m5.log`). Chain 2 then ran M5 J1 clean from 20:12:33. So M5 J1 clean
  has a first, killed run with no output, and the judged run is the second.

**E.7c Chain 3 (recorded 20:59).** The lead's stricter memory gate of 20:58 (a TripoSR run starts only if
committed memory + 4.5 GB is at most the commit limit - 0.5 GB; other heavy jobs only if committed is at most
the limit - 2 GB; wait up to 10 min, else "NOT RUN: memory") could not be put into the running chain 2, so I
stopped chain 2 at 20:59:3x during the EVALUATION of M4 J2 degraded (its 3D file and time were already
written; only its measuring process was stopped, before it wrote anything) and started chain 3
(`scripts/frame3d/run_chain3.ps1`, log `logs/r21-chain3.log`): evaluate M4 J2 degraded again, then M4 J3 and J4
degraded with the new gate, then the v2 re-measure. Readings at 20:59:04: committed 25.98 of 30.76 GB, free
RAM 3.27 GB, C: 2.54 GB free.

**E.7 Freezes before judging.** M2b frozen 18:59 with its first settings (one tuning run; copy
`results/frame3d/m2b/m2b_backlit_FROZEN_1859.py`); M5 has no settings of its own (copy
`results/frame3d/m5/m5_hull_lenses_FROZEN_1859.py`). Judging chain M2 -> M2b -> M5 -> M4 started
19:10:56 in a visible window (`logs/r21-chain.log`), one heavy job at a time.

**E.6 M5, M2's hull plus lenses fitted into the hull's own openings (`scripts/frame3d/m5_hull_lenses.py`).**
One check run (tuning frame T1, clean, 18:44): Chamfer 0.355 mm (M2 alone: 1.70), H95 0.90 mm, F@1
0.971; front depth +2.3 mm (from the hull). It adds nothing for tinted lenses (the hull already holds
them) and nothing where the hull lost the rims (T2).

## W. The ways that look most promising (JUDGEMENT, written 20:13; evidence for and against each)

All evidence below is from synthetic renders (P.1) and from the desk research (D). No method passed
every limit on any judging frame (checked at 21:08:43 by reading all 35 judging summaries, v2 where it exists
and v1 otherwise: passed_all true in 0; M1's v2 re-check at the end). M5 was judged on 4 of its 8 planned runs (P.8 change
6); M4 on all 8.

**W.1 A backlit turntable with calibrated cameras for the outline, plus a clean model fitted to it.**
- For: the backlit capture kept thin silver rims that the lit capture lost (J2 clean: minimum silhouette IoU
  over the held-out views 0.953 against 0.108; Chamfer 0.60 mm against 7.36 mm, both v2; R.2, R.3); real size comes from the camera
  calibration, without the printed size (on J1: A -0.30, DBL +0.40 mm,
inside ISO's ±0.5; but A was within ±0.5 mm in only 2 of 8 M2b runs, the lens parts were 0.9 to
3.2 mm too wide on J2 and J3, and the front width was 0.6 to 1.0 mm too wide in all 8); it is plain
  CPU work (63.4 to 107.8 s per frame here) and it is what Fittingbox's own patent describes (backlit
  background, silhouettes, calibration spheres, lenses modelled separately; desk-a 1.6, 1.7).
- Against: a visual hull cannot see hollows, so the front came out 2.4 to 2.6 mm too deep on the acetate
  frame J1, and F@1 stayed at 0.45 to 0.85 (limit 0.95); dark sunglass lenses look like frame in a
  backlit photo (J4: the lens split failed); surfaces are lumpy and files are 7 to 16 MB; it needs a
  turntable and a light panel (cheap, but the owner said buy nothing: a laptop or monitor screen as the
  white backdrop is an idea, NOT TRIED). The "fit a clean model to the silhouettes" half (Fittingbox's
  second patent, desk-a 1.7) was NOT TRIED here.

**W.2 A parametric frame built from 3 product photos and the printed size (M1).**
- For: the most accurate shapes in this test on the frames made by me: J1 Chamfer 0.20 mm, F@1 0.97;
  J2 0.23 mm, 0.97; J3 0.33 mm, 0.96 (v2, R.1b); lens width A within ±0.5
  mm on 4 of 7 measured runs (dimensions are the
same in v1 and v2); 1 to 2 s per frame; every part watertight and frame, lenses, arms and hinges are separate parts (but the
  front part itself is in 3 pieces in 4 of the 7 measured runs: bits of the front mask that did not join);
  materials per part are possible.
- Against: it failed outright on the thin silver frame with noisy photos (J2 degraded: no openings
  found); on the frame NOT made by me (J4, Khronos aviator) it was poor (Chamfer 1.09 mm, F@1 0.63, arms
  too thick and of the wrong material); nose pads were never right (they sit behind the front, where 3
  photos do not see them); its arm length was off by up to +6 mm; it carries my own assumptions about
  how frames are built (P.2), which is exactly what helped it on J1 to J3; Fittingbox says the same
  2-photo idea cannot be trusted for thin, rimless or sports frames (desk-a 1.3).

**W.3 The maker's CAD files** (Fittingbox Premium from CAD, desk-a 1.9): NOT TRIED (no CAD available);
for: exact by design; against: only for brands that share CAD, and the CAD still needs materials.

**W.4 Single-photo AI (TripoSR, M4)**: judged on all 8 runs (R.5): Chamfer 3.26 to 23.9 mm, F@1 0.02 to 0.25,
silhouette IoU min 0.005 to 0.44; arms, rims and bridges missing or misplaced; on the thin silver frame (J2)
almost nothing (IoU 0.05). For: MIT licence, small files (0.13 to 1.06 MB), 67 to 154 s on this CPU. Against:
the shape and size are far from the frame, and it needs about 4.2 GB of committed memory here. JUDGEMENT: not
usable for frames as it is; TripoSR, as run here, did not keep the 1 to 5 mm thin parts (other image-to-3D models were NOT
TRIED).

**W.5 Classic photogrammetry (M3)**: covered 3 to 10% of the frame surface with points; not usable for
frames without a matte spray or texture (desk-b E1, E2).

**My reading (JUDGEMENT):** the evidence points to a studio-style capture (backlit turntable,
calibrated cameras, a caliper or calibration target for size) feeding a parametric part model (front
outline, lenses, bridge, hinges, arms) that is FITTED to the silhouettes, with materials taken from lit
photos per part. That combines W.1's real size and thin-metal robustness with W.2's clean, light,
separable parts. It was not built or tested here; the next experiment that would test it is named in N.

## N. What this work did NOT answer (first written 19:12; completed at the end)

- Nothing here was measured on a REAL frame or a real photo. All numbers are on synthetic renders of
  7 known 3D frames (6 of them made by me in code). Real light, lens glare, camera lens distortion,
  real backgrounds, dust, a frame that has to stand on something, colour of real acetate and real
  metal finishes: none of these were tested. The optional check against real product photos with a
  printed size was NOT TRIED (time went to the synthetic experiments; no 3D truth exists for such
  photos anyway).
- Only 4 judging frames (J1 to J4) and 3 tuning frames. No sports / wrap-around frames, no
  semi-rimless (nylon-thread) frames, no clear-acetate (see-through plastic) frames, no gradient or
  mirror lenses except J4's iridescent coating, no frames with spring hinges, decorations or logos
  except J4's printed arms.
- Real size was tested only from the printed numbers (M1; M4 in one tuning run only) and
from known camera geometry (M2,
  M2b, M5, M4). A caliper measurement (Fittingbox's way, desk-a 1.11) and a calibration target in the
  photo (Fittingbox's patent, desk-a 1.6) were NOT TRIED. A real turntable's calibration error was not
  simulated (the cameras here are exact).
- The temple length was measured by my own rule (from 15 mm behind the front, P.6), not by ISO 8624's
  rule (from the hinge screw axis, drop straightened); so the ±2 mm ISO tolerance is compared with a
  different but consistent quantity.
- LPIPS (a learned picture-similarity measure) was NOT TRIED: it needs extra network weights (a
  download) and time; SSIM and silhouette IoU were used.
- Reducing triangle counts (mesh simplification) to meet the 150,000-triangle / 3 MB web budget was
  NOT TRIED; so whether the methods' files can meet the budget without losing accuracy is not known.
- Texture (logos, tortoiseshell patterns, printed decorations) was not reconstructed by any method:
  every method gives the frame one colour. Fittingbox-level "realistic" materials were not reached or
  measured as such.
- GPU methods (neural fields, Gaussian splatting, TRELLIS, InstantMesh, Hunyuan3D-2) and gated or
  conditionally licensed models (Stable Fast 3D, SPAR3D) were NOT TRIED (no GPU; no logins; licence;
  docs/research/skipped-and-why.md).
- Dense photogrammetry was NOT TRIED: COLMAP's own dense step needs CUDA; a separate
dense tool (COLMAP's FAQ points to one; OpenMVS is AGPL-3.0) was not tried; only the feature step
(M3).
- How long a human would need to fix each method's output was not measured.
- Added 21:24: M5 was judged on 4 of its 8 planned runs (P.8 change 6); M2b was tuned with ONE run; M3 was not
  tuned; M1's six tuning runs could not be re-measured with the fixed measure (files deleted before the bug was
  found). The "fit a parametric frame to backlit silhouettes" way that W calls the most promising was NOT
  built or tested. Run times on this laptop changed by about 2 times between runs (M4: 67 to 154 s), probably with
the other load (JUDGEMENT; not measured per run), so
  every time here is one reading, not an average. Whether a laptop screen can serve as the backlight was not
  tried. The temple (arm) length rule and the rim-thickness rule gave artifacts on odd shapes (R.2, J4).

## C. Disk clean-up (only r21's own files; written 21:23)

- Free space on E: read from the disk: 11.13 GB at 16:27 (start), 8.775 GB at 19:02:58 (before the first
  clean-up), 8.769 GB at 21:22:49 (before the final clean-up), 10.681 GB at 21:23:11 (after). C: 2.53 GB free at
  21:23 (3.8 GB at 16:24; cause of the drop not
found (monitor B: a 0.92 GB drop at 19:35 to 19:46 was not the page file); nothing of r21 was
  written to C:, checked at 21:23: no `C:\Users\Lenovo\.cache\huggingface`, TEMP and TMP were inside `work/`).
- Deleted at 19:03: my debug pictures and scratch scripts in `work/frame3d-tmp` (about 32.6 MB) and the pip
  cache `work/pip-cache` (1.51 MB).
- Deleted at 19:12: the 35 M1 tuning 3D files (273.7 MB), BEFORE the measuring bug was found, so those tuning
  results could not be re-measured (E.1, marked).
- Deleted at 21:23, after every result was measured (list with sizes: `logs/r21-cleanup-list.txt`, 39 items,
  1,951.2 MB listed, 1,957.0 MB freed by the disk's own count): the TripoSR weights (1,677,246,742 bytes;
  re-download URL in `work/downloads/RECORD.md` and `memory/already-on-this-pc.md`), the TripoSR code, the
  `work/pylib` packages, the DINO config, the headless-Chrome profile (`work/chrome-rig/frame3d`), the degraded
  input pictures and the ring / backlit-ring input pictures of all 7 true models (`degrade.py` and
  `render.js`
should make them again from the kept true models and scripts; not tested, and a re-render may not
be identical, so the exact inputs of 31 of the 35 measured judging runs are gone), the 16 tuning 3D files (after their
  v2 re-measure; their numbers stay in `*_compare_v2.json`), M5's intermediate copies of the hull, and
  `work/frame3d-tmp`.
- Kept, because results or the report depend on them (375.0 MB in `results/frame3d`): every judging 3D file
  (M1 71.1 MB, M2 60.3, M2b 86.9, M4 4.9, M5 92.9), every result JSON / CSV (eval, floor, tuning logs),
  the comparison sheets (11.8 MB), the true models (`results/frame3d/gt`, 3.3 MB, and
  `work/downloads/sunglasses-khronos`, 0.4 MB, with its licence), the product and held-out pictures and every
  method's held-out renders (42.9 MB; the visual measure uses them), the scripts (1.1 MB), the logs (26 r21
  logs, 0.19 MB) and `models/triposr/config.yaml` + `README.md` (3.5 KB). Desk-research page copies in
  `work/pages/` are kept as the evidence for the quotes.
- Programs I started and stopped at the end: the local web server (node, stopped 21:23:03), the headless
  Chrome renders (each closed after its job; none left), all Python runs (none left at 21:23:03), all my
  PowerShell run windows (closed when their runs ended, or by me at 19:16 and 21:23).

Status: FINISHED 21:24 (clock read 21:24:02).
