# 02. Research plan: automated 3D eyewear reconstruction

Written 2026-12-13 at 19:53:06, for the owner's review. Nothing in it has started; it starts on the
owner's "go".

Built from the owner's 8 points (checked in `01-REVIEW-OF-OWNER-PLAN.md`). The items keep the owner's
numbers 1 to 8; item 9 is added. Compared with the owner's plan there is one change of order (A1) and seven
additions (A2 to A8), each with its reason. The research ends when every item's decision is written;
then the system design starts.

## How every item is run

1. **Every item has five parts:**
   - Already have: from r21, r22 and try-ON docs/11; never redone.
   - New work.
   - Output file.
   - Stop when.
   - Time box.
2. **Open source first.** A dataset, model or piece of code is used only if all of these hold:
   - it is free;
   - its licence allows company use;
   - it needs no login;
   - it runs on this laptop's processor (there is no NVIDIA graphics card).

   Anything that fails one of these is written down as "not usable", with the reason. It is not
   worked around.
3. **Nothing waits on the owner.** No item needs new photos or measurements from the owner. Where only
   a physical test can answer, it is written down as a gap, with the least it would need, and the
   item still ends. The owner's 165 photos already on disk (one thin metal frame) may be used as one
   real sample. Nothing new is asked for.
4. **No loop.**
   - Every item has a time box.
   - Each way gets at most 3 tries; then a different way, or a skip written in
     `try-ON/docs/research/skipped-and-why.md` (CLAUDE.md rule 25).
   - "Not found by me" is an accepted result.
5. **Tests.**
   - The pass limits are written before a run.
   - The test set is fixed and never used for tuning.
   - All photos of one physical frame stay in one group (tuning, checking or testing).
   - A failed run stays on record.
6. **Labels.** Every statement is labelled MEASURED, SOURCE, COMPANY CLAIM, JUDGEMENT or NOT TRIED. A
   result on computer-made pictures says "computer-made pictures only" in the same sentence.
7. **Decisions.** Each item ends with "Recommended: ..., because ..." in `docs/03-DECISIONS.md`. When
   the owner agrees, the decision is recorded with the owner's own words.
8. **One checker at the end.** It reads every research file against its sources and result files. The same kind of check on r21, r22 and r23 found 2 wrong claims and gave 49 corrections.
9. **Disk and machine.**
   - Every agent deletes its own temporary files and reports the MB freed.
   - Large model files are deleted after their measured run, keeping the re-download address.
   - Nothing is written to C: or D:.
   - Free memory is read before any model run.
   - Long jobs run in a window the owner can see.

## Order (changed from the owner's 1 to 8; reason below)

- **Phase A, desk work, run at the same time:** item 1 (the first result), item 6 (data, code and
  models: the one big search), item 3a (scale references).
- **Phase B, decisions that need phase A:** item 2 (input), item 4 (which parts the photos show),
  item 3b (scale rule), item 7 (accuracy test).
- **Phase C, small runs:** item 5 (two routes).
- **Phase D, the output:** item 8 (what the output claims, and the hand-over to try-on), item 9
  (appearance). Item 9 can run beside item 5.
- **Then:** the checker; the owner reviews `docs/03-DECISIONS.md`; the system design starts.

Reason for the change (A1): the owner wants open data used instead of the owner's own photos. So
which capture mode (item 2) and which accuracy test (item 7) are possible depends on which open data
exist (item 6). If the input mode were decided first, it could pick a mode that has no open data, and
the work would then have to wait for the owner.

## The items

**Item 1. The first result** (owner's point 1; addition A2)
- Already have:
  - ISO 12870 limits: lens width and bridge ±0.5 mm, temple ±2 mm (r21 P.7, D9 target 10A).
  - r21's shape limits.
  - A patent's targets: about ±0.5 mm for fit, ±0.25 mm on nose-pad surfaces (r21 desk-a 1.21).
  - The frame file: at most 3 MB and 150,000 triangles (D10, D9 amended).
- New:
  - Choose the first output: a full 3D model of a conventional full-rim frame, or the front contour
    first.
  - List every dimension that matters, each with its limit and its error measure: lens width and
    height, bridge, front width, temple length, rim thickness, front curve, nose-pad position.
  - List the frame types left out of the first result.
- A2 (added): also set limits for:
  - fully automatic: no input set by eye (r22 needed three: card edges, rough lens centres, which way
    up);
  - the time per frame on this laptop;
  - the file size;
  - the share of frames that must come out usable.

  Reason: the goal is an automatic system that can run on whole catalogues (scalable), and a frame
  that fails must be flagged, not shipped.
- Output: `research/01-first-result.md`; decision in `docs/03-DECISIONS.md`.
- Stop when: the output, the dimensions with limits and measures, the excluded types, and the
  automation, time, file and success-rate limits are written.
- Time box: 45 minutes. Desk work only.

**Item 6. Data, code and models inventory** (owner's point 6, widened to code and models)
- Already have:
  - r21 D.3: licences and CPU fit of the 3D tools and AI models (TripoSR MIT; Stable Fast 3D gated; TRELLIS
    needs a GPU; COLMAP BSD, its dense step needs CUDA; OpenMVS AGPL; and others).
  - "An openly licensed, measured 3D eyeglasses dataset: not found by me".
  - The Khronos sunglasses model (CC BY 4.0) is already on this PC.
- New: for each candidate, record:
  - what it holds: real photos or computer-made; how many views; worn or unworn; a 3D reference;
    real measurements in mm;
  - its size, its licence, whether it needs a login, and whether it can really be downloaded;
  - for code and models: whether it runs on the processor, and its licence.
- Candidates to check. These are names only; nothing about them is verified yet:
  - MEGANE's 43 real frames.
  - The 2026 paper's InVision data.
  - General real-object collections that may hold eyeglasses: Google Scanned Objects, OmniObject3D,
    MVImgNet, CO3D, Amazon Berkeley Objects.
  - Openly licensed 3D frame models, as computer-made truth: Objaverse, Sketchfab models under CC,
    printable parametric frames.
  - Product pages that publish several photos plus the printed size (real photos with a ±0.5 mm
    reference); licence checked first.
  - Eyeglass segmentation data and open segmentation models (the SAM2 family, which the 2026 paper
    fine-tuned).
  - Camera calibration code (OpenCV ChArUco).
  - Ways to fit a 3D model to outlines on the processor (for example Mitsuba 3, PyTorch3D on CPU).
  - Mesh tools to meet the 3 MB budget (for example meshoptimizer).
- Output: `research/06-inventory.md`, one block per resource with its verdict, usable or not usable,
  and the reason.
- Stop when:
  - every candidate above has a verdict, plus whatever the searches turn up inside the time box;
  - there is a plain answer to: is there open real data with an independent reference good enough
    for ±0.5 mm, that is, known to 0.1 mm (the one-fifth rule, 01 A8)?
  - If the answer is no: "a small project-specific set is needed" is written down, with its smallest
    size.
- Time box: 2.5 hours (one agent). Downloads only for reading a sample after the licence check; no
  full dataset downloads in this item.

**Item 3. Scale and camera** (owner's point 3; additions A3 and A4)
- Already have:
  - printed size (r21 M1);
  - calibrated cameras (r21 M2b);
  - a bank card (r22: about 2.5% uncertainty per card);
  - TripoSR's own scale: 10 to 13% small;
  - photos alone give no absolute size (01 A7, confirmed).
- 3a (desk, phase A), with A3 (added): rank every no-cost metric reference by its own uncertainty,
  taken from its standard or specification, against the one-fifth rule:
  - the printed size inside the arm (ISO 12870 allows ±0.5 mm);
  - an ID-1 card (ISO/IEC 7810 tolerance);
  - a pattern shown on a screen (pixel pitch from the screen's specification);
  - a printed pattern (printer scaling);
  - coins (mint specification);
  - a known distance between cameras.

  Reason: in r22 the card was not exact enough to judge ±0.5 mm.
- A4 (added): the camera model, meaning focal length and lens distortion, found by OpenCV calibration
  with a pattern on a screen or on paper. Reason: r22 could not find the laptop camera's focal length,
  and every multi-view or metric route needs it.
- 3b (decision, phase B):
  - one scale rule;
  - what the application reports when no reference is given (for example a size marked "estimated"
    with its uncertainty, or no millimetres at all);
  - how the uncertainty is computed and carried into the output.
- Output: `research/03-scale-and-camera.md`; decision.
- Stop when: the scale rule, its uncertainty rule and the no-reference behaviour are written.
- Time box: 1 hour.

**Item 2. The input** (owner's point 2; addition A5)
- Already have: the inputs tried in r21 and r22, and Fittingbox's photo rules (01 point 2).
- New: choose ONE capture mode for the first version: unworn on a surface, unworn standing upright,
  worn, or several modes kept separate. Write down the required views, framing, background and focus,
  and whether a scale reference or a measurement is allowed. Chosen with item 6's answer (is there
  open data for it?) and item 3's scale rule.
- A5 (added): where the camera positions come from: a marker or textured board under or behind the
  frame, as MEGANE used ("AR-checker board", r21 desk-b C5). Reason: frames have almost no texture
  (r21 found surface points on 3 to 10% of a frame), and r22's pose tool locked onto wrong places in
  16 of 19 photos.
- Output: `research/02-input.md`; decision.
- Stop when: one mode and its photo list are written.
- Time box: 45 minutes.

**Item 4. What the photos can show, part by part** (owner's point 4)
- Already have: the scattered findings listed in 01, point 4.
- New:
  - For the chosen mode, label each part as visible, partly hidden (so inferred), or not recoverable,
    with its evidence. The parts: front outline, rim thickness, bridge, nose pads, hinges, temples,
    front curve, lens groove, lenses.
  - Write the rule for marking inferred or missing geometry in the output.
- Output: `research/04-parts-map.md`; decision.
- Stop when: every part has a label and the rule is written.
- Time box: 45 minutes. Desk work only.

**Item 7. The accuracy test, written before any method is chosen** (owner's point 7)
- Already have: r21's measuring code with its self-test; r22's held-out rule; the SSIM lesson (01
  point 7).
- New:
  - the reference source (from items 6 and 3, or the written gap);
  - the reference known to better than one fifth of each limit;
  - all photos of one physical frame in one group;
  - errors reported per dimension and per frame type, with failed and missing parts counted;
  - pass thresholds from item 1.
- Two tiers:
  1. Computer-made frames with exact truth: for development only, never counted as proof.
  2. Real frames with an independent reference: the only tier that judges.
- Output: `research/07-accuracy-test.md`; decision.
- Stop when: the reference source, the split, the measurements, the metrics and the thresholds are
  written.
- Time box: 1 hour.

**Item 5. Two routes: choose them, and prove they run** (owner's point 5; addition A6)
- Already have: r21's comparison of 5 routes (computer-made pictures only) and r22 (one real frame);
  see 01 point 5.
- New:
  - Baseline: the route best supported by r21 and r22 for the chosen input.
  - Alternative: a part model fitted to several outlines (r21's top judgement, never built).
  - The final choice is written with its reasons.
  - Then ONE small run of each on one or two open real samples from item 6. If no real ones exist,
    computer-made samples are used, labelled so. The run answers: does it run on this processor, how
    long does it take, does it give every part?
- A6 (added): finding a thin frame in a real photo (segmentation) with one open segmentation model.
  Reason: r22's frame masks and its lens-opening finder failed on real photos.
- Not in this item: tuning, and a full benchmark. The benchmark is the first job after the design,
  with item 7's test.
- Output: `research/05-routes.md`; code `scripts/05-routes/`; results `results/05-routes/`.
- Stop when: the baseline and the alternative are chosen, and each has run once (or failed, on
  record) with its time and what came out.
- Time box: 2 hours.

**Item 8. What the output claims, and the hand-over to try-on** (owner's point 8; addition A7)
- Already have: the part labels in the r21 and r22 reports.
- New: for each part, record:
  - whether it was measured or inferred;
  - which photos and which scale source were used;
  - the views that were missing;
  - the uncertainty;
  - the frame types the application cannot do reliably.

  Appearance estimates are kept apart from material identity.
- A7 (added): the hand-over contract with try-on:
  - units (metres);
  - axes and origin;
  - part names;
  - the points try-on needs (nose-pad contact, hinge axes, temple ends);
  - where the labels and uncertainties live: inside the glTF file (its "extras") and in a side
    report;
  - the file limits from item 1.

  Reason: the owner's words "this application output became the input of this project try-on", and
  D10's note that try-on needs only a finished glTF at real size.
- Output: `research/08-output-and-handover.md`; decision.
- Stop when: the claims list and the contract are written.
- Time box: 45 minutes.

**Item 9. Appearance: materials, colours, textures** (added, A8)
- Reason:
  - The goal's output lists materials, transparency, reflectivity and textures, and its success
    measure includes "realistic visual appearance".
  - The owner's 8 points do not say how to get them.
  - r21 found estimating materials was the weakest part: the dark gun-metal colour was wrong, clear
    lenses got a false grey tint, and no pattern was rebuilt.
  - D10 sets materials by hand for try-on version 1.
- Already have: glTF has the material types frames need, and three.js r160 draws them (r21 S.4); r21's
  material results.
- New:
  - Decide the first representation: a few material classes (metal, opaque plastic, clear plastic,
    lens), the colour taken from the photos, textures later for patterned acetate.
  - Decide how appearance is checked on held-out real photos (not SSIM alone).
  - A short check of open, processor-only, company-licensed ways to find the material class or colour
    from a few photos.
- Output: `research/09-appearance.md`; decision.
- Stop when: the representation, the estimation route and the appearance check are written.
- Time box: 1 hour.

## What this plan does NOT do, to avoid unnecessary research

- No new survey of vendors. r21 desk-a covered Fittingbox, Jeeliz, Zakeke, Auglio, Camweara, GlamAR,
  ZEISS and others.
- No re-reading of the 2024 and 2026 papers (r21 desk-b C1 to C6). Only their data and code
  availability is new (item 6).
- No new test of single-photo AI (TripoSR: 3.3 to 23.9 mm off, dropped in D10). The exception: item 6
  finds a model that runs on the processor, has a company licence and is made for thin objects.
- No methods that need an NVIDIA graphics card (neural surfaces, Gaussian splatting, TRELLIS) and no
  gated models (r21 D.3).
- No phones or other devices, no patents or legal review (the R&D-stage decision).
- No product code. That comes after the design.

## Time and who does what (ESTIMATES, not measured)

- The time boxes add up to 10.5 hours of work. Elapsed time is about 7 to 8 hours, because item 6 (one
  agent) runs beside items 1 and 3a, and item 9 beside item 5.
- Agents:
  - one research agent for item 6;
  - one agent for item 5's code runs;
  - one checker at the end.
- Claude (the lead) writes items 1, 2, 3, 4, 7, 8 and 9 from the evidence plus short searches.

## Risks known now

- An open dataset of real frames with an independent reference may not exist; r21 found none. Then
  the final real-frame judgement needs physical frames and a reference known to about 0.1 mm. That is
  one fifth of ±0.5 mm. A ruler with 0.5 or 1 mm marks cannot give that (JUDGEMENT). This would be
  written as the gap in items 6 and 7, with the least it needs. The research does not stop or wait for
  it.
- Photos of a physical frame can only be taken by a person. The research itself needs none from the
  owner.
- r21's numbers are all on computer-made pictures, and r22 is one thin metal frame (the hard type). No
  real full-rim frame, the first scope, has been tested yet.
