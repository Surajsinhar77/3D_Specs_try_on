# 01. Review of the owner's research plan

Written 2026-12-13 at 19:53:06. The owner gave an 8-point research plan ("Corrected research plan") and
asked: review it, check which parts were already done (not to be done again), what is new, and add
items only with a valid reason. The rewritten plan is `02-RESEARCH-PLAN.md`.

What was checked:
- Each point against the earlier work for this project: r21 (computer-made pictures of 7 frames),
  r22 (real photos of one frame), and the decisions in `try-ON/docs/11` (D9, D10). Those files are in
  `research/earlier/` of this folder.
- Each source the plan cites. Opened today (copies in `try-ON/work/pages/`, logged in
  `try-ON/logs/fetch-log.csv`): the COLMAP issue 1653 and the MDPI paper. Already read on 2026-12-12 by
  r21's desk research, saved copies re-searched today: arXiv 2408.05402 (the 2024 paper) and arXiv
  2602.16281 (the 2026 paper).
- Not opened: `www.iri.upc.es` (the name lookup failed on this PC's network, 19:44:53) and the
  ScienceDirect record (HTTP 403, 19:44:56). Both are in `try-ON/docs/research/skipped-and-why.md`.

Labels: CONFIRMED (the source says it), PARTLY RIGHT, NOT VERIFIED (source not opened), JUDGEMENT
(Claude's own reading).

## Part A. The sources the plan cites

**A1. The 2026 study measures the frame trace (the lens-opening contour), not a full 3D frame; the
glasses are worn; the cameras are a fixed set of four.** CONFIRMED.
- Evidence: "we observe users who wear the eyeframe at approximately 50 cm. It has four calibrated
  cameras"; "multi-view processing ... for precise frame contour measurement" (arXiv HTML copy
  `work/pages/arxiv.org/arxiv-html-2602.16281-submm-frame.txt`, line 50; r21 desk-b C6).
- Source: https://arxiv.org/abs/2602.16281, Guzman and Agudo, "Breaking the Sub-Millimeter Barrier:
  Eyeframe Acquisition from Color Images". The plan's iri.upc.es PDF has the same title; that copy
  itself was not opened.
- Note: the paper's text calls 0.4238 mm the "mean" error, its tables say "median" (r21 desk-b C6).

**A2. The 2024 paper's numbers are on computer-made frames and on normalised geometry, not millimetres
on real frames.** CONFIRMED.
- Evidence: "we conducted quantitative experiments only on synthetic datasets due to the difficulty of
  obtaining accurate measurements of real eyeglass frames"; the error is "normalized by the diagonal
  distance of the ground-truth model's bounding box" (r21 desk-b C3).
- Source: https://arxiv.org/abs/2408.05402, Zhang et al., Graphical Models 135 (2024).

**A3. The 2024 paper: accuracy falls as the view turns away from the front and as occlusion grows; its
template fails when the frame's topology differs or the thickness changes abruptly.** CONFIRMED.
- Evidence: "as the shooting angle increases, the reconstruction accuracy begins to decrease gradually,
  especially when the occluded parts of the frame increase" (HTML copy line 614); "it can only
  reconstruct surfaces with fixed topology ... not good at the reconstruction of structures with abrupt
  changes in thickness or hollows" (r21 desk-b C4).

**A4. The 2024 paper: general multi-view methods gave noisy or missing thin parts.** CONFIRMED.
- Evidence: "There are 68 input images for PMVS and COLMAP ... the reconstruction results ... contain
  significant noise and missing parts" (r21 desk-b C4).
- Our own measurement agrees: feature matching found surface points on only 3 to 10% of a frame (r21
  E.4; computer-made pictures only).

**A5. The 2024 paper's data are confidential.** NOT VERIFIED.
- The plan's source, the ScienceDirect record, refused this PC (HTTP 403). The arXiv text has no data
  statement and no data or code link (searched for "confidential", "data availability", "github",
  "available": r21 desk-b C2 and again today).
- Either way, nothing from that paper's data can be used, which is what the plan advises.

**A6. The 2026 paper's datasets are its own, of worn glasses, for trace measurement.** CONFIRMED.
Whether they are available: not stated in the lines read.
- Evidence: a segmentation set of "1,002 images" from "more than 20 InVision systems distributed around
  the world"; "A new dataset with 500 measurements (4 images for each one)" (HTML copy lines 53, 64).

**A7. Photos alone do not give absolute size; a calibrated camera is not enough either; a known
distance between cameras or a known object size fixes it.** CONFIRMED.
- Evidence: a COLMAP contributor: "Even if the camera is calibrated, you cannot recover the scale of
  the scene. The reason is that due to the dehomogenization during the projection, scaling the scene by
  any non-0 factor will have no impact on the projections"; "If you have a multi-camera rig and you know
  the distances between the cameras in meters / centimeters / ..., then scale becomes observable."
- Source: https://github.com/colmap/colmap/issues/1653, opened 19:44:54, copy
  `work/pages/github.com/colmap-issue-1653-scale.txt` (lines 116, 130).
- The "known object size" part is not in that thread; it follows from the same geometry (JUDGEMENT),
  and r22 used it (a bank card).

**A8. Measuring accuracy needs independent reference measurements (the MDPI paper).** PARTLY RIGHT as
a citation.
- What the paper is: "Methodology to Evaluate the Performance of Portable Photogrammetry for
  Large-Volume Metrology" (Metrology 2022, 2(3), 320-334). It is about scenes of 3 to 64 m, judged
  against a "reference artefact" (PTB's reference wall; PTB, Braunschweig, Germany, per the authors' list). It
  supports the principle, but it is not about small objects.
- Useful rule it quotes (second-hand, from the German standard VDI/VDE 2634 Part 1): "The actual
  dimensions of the artefact shall be known to an uncertainty of less than one-fifth of the maximum
  permissible LME" (copy `work/pages/www.mdpi.com/mdpi-2673-8244-2-3-320.txt`, line 136).
- What it means here (JUDGEMENT): for a ±0.5 mm limit on lens width, the reference must be known to
  better than 0.1 mm. r22 used a looser rule of Claude's own (the reference's uncertainty at most half
  the limit). Plan item 7 adopts the one-fifth rule.

## Part B. The 8 points against work already done

**Point 1, the first result.** Verdict: keep. Mostly a decision from evidence we already have; no new
search.
- Already done: ISO 12870 limits (lens width and bridge ±0.5 mm, temple ±2 mm) used in r21 (P.7) and in
  D9 target 10A; r21's shape limits (Chamfer, F-score); a patent's targets of about ±0.5 mm for fit and
  ±0.25 mm on nose-pad surfaces (r21 desk-a 1.21); the frame file at most 3 MB (D10, D9 amended).
- New: write down the stand-alone application's first output, every dimension with its limit and its
  error measure, and the frame types left out.

**Point 2, the input.** Verdict: keep, but decide it after the data check (point 6).
- Already done: three product views and 49-photo turntables, lit and backlit (r21, computer-made
  pictures only); hand-held laptop-camera photos on paper with a card (r22, one real thin metal frame);
  Fittingbox's photo rules: front and 90-degree side, plain background, lens of at least 200 mm, top
  view for wrap frames (r21 desk-a 1.3, 1.10, COMPANY CLAIM).
- New: choose one capture mode for the application.
- Why after point 6: the owner wants open data used instead of the owner's own photos. Which capture
  mode can be tested depends on which open data exist.

**Point 3, the scale.** Verdict: keep, with two additions (camera calibration; references ranked by
their own uncertainty).
- Already done: printed size (r21 M1: lens width within ±0.5 mm in 4 of 7 runs, computer-made pictures);
  calibrated cameras (r21 M2b: 2 of 8); a bank card (r22: about 2.5% uncertainty per card, so ±0.5 mm
  could not be judged); the AI model's own scale (10 to 13% too small). Caliper and calibration target:
  NOT TRIED.
- Gap seen in r22: the laptop camera's focal length could not be found from the card.
- New: one scale rule, what is reported when there is no reference, and how the uncertainty is
  computed.

**Point 4, which parts the photos can show.** Verdict: keep. Desk work.
- Already known, but scattered: nose pads hidden behind the front in 3 views (r21 W.2); hollows and
  grooves are invisible to outlines (r21 D.2); clear lenses lost in lit photos (r21 S.1); no arm seen flat
  next to a size reference, and the front's curve not measured (r22 E.5).
- New: the full part-by-part map for the chosen capture mode, and the rule for marking inferred parts.

**Point 5, two routes.** Verdict: keep. Most of the comparison exists; what is missing is the
combination, and real photos.
- Already done on computer-made pictures (r21):
  - part model from 3 photos: best on the frames r21 made itself (Chamfer 0.20 to 0.34 mm), but 1.09 mm
    on the one frame made by someone else;
  - backlit outlines: kept the thin rims, but the front came out 2.4 to 2.6 mm too deep;
  - feature matching: points on only 3 to 10% of the frame;
  - single-photo AI (TripoSR): 3.3 to 23.9 mm off, dropped in D10.
- Real photos so far: one frame only (r22).
- NOT built: a part model fitted to several outlines, which was r21's own top judgement.
- New: choose the baseline and the alternative from this evidence; run each once, small, to prove it
  runs on this laptop.

**Point 6, the data.** Verdict: keep, and do it first. It is the only large search, and points 2 and 7
depend on it.
- Already done: licences and CPU fit of the 3D tools and AI models (r21 D.3); "An openly licensed,
  measured 3D eyeglasses dataset: not found by me"; the release of MEGANE's 43 real frames: not checked;
  one Hugging Face catalogue with no licence (r21 desk-b C8, D.3).
- New: a systematic inventory of data, code and models: what each holds, its licence, and whether it
  can be used.

**Point 7, the accuracy test.** Verdict: keep; adopt the one-fifth rule (A8).
- Already done: r21's measuring code (Chamfer, F-score in mm, 95th percentile, 8 dimensions, a parts
  checklist, silhouette IoU) with a self-test that found a bug; r22's held-out rule and its rule for the
  reference's own uncertainty; the lesson that SSIM alone is not valid for thin frames (0.955 on a model
  with its rims missing).
- 0.4238 mm was never used as a target here; r21 used ISO 12870.
- New: the real reference source, the split by physical frame, reporting by frame type, the
  thresholds.

**Point 8, what the output claims.** Verdict: keep, and add the hand-over contract with try-on.
- Already done: r21 and r22 label every part MEASURED, ASSUMED or "by a rule", but only in the
  research reports.
- New: carry those labels inside the output file and its report. Also the hand-over contract with
  try-on: units, axes, part names, the points try-on needs (added in plan item 8).
