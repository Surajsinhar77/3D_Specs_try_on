# r15: a hand over the eyes: do the glasses come back, and are they drawn behind the fingers?

Started 2026-12-11 11:47 (clock). Agent r15 (test engineer).

The test is test 1 of section 14.12 of `docs/07-LIVE-3D-GLASSES-TRY-ON-RESEARCH-REPORT.md`:
a hand covers the eyes for about 1 second; are the glasses back within 0.3 s after the hand
leaves, and is the frame drawn behind the fingers, not over the hand? Why it matters
(section 14.4 of the report): a hand over the eyes and nose hides exactly the points a face
tracker hangs the frame on, and Google's face model puts faces "< 50% visible" out of its scope.

How each block reads: a bold number and the statement, then the evidence, then a label.
MEASURED = a number from a script on recorded data. SEEN = what I saw in a picture I opened
(path given). JUDGEMENT = my reading.

Status at 13:15: FINISHED. Controls 30 of 30 checks passed (section 7); six products measured,
55 hand events judged (section 8); checks on the results (section 9); the short answer and what
was not tested are at the end. No test window is running any more.

(Note kept from the runs: covering the test Chrome windows was fine; a minimized window stops
the page's drawing and its run is thrown away; one trial run was, at 12:09.)

## 1. Plan

**1.1** The test runs on the rig built for r6: a rendered head whose eye positions are known in
every frame, fed to Chrome as its camera, so each product sees the same head and the same hand
- **Evidence:** `scripts/rig/README.md` stages 1 to 4; `docs/research/r6-measurements.md`
  sections 1 to 3 (method, 17 of 18 control checks passed)
- **Label:** JUDGEMENT

## 2. The hand and the two test videos (11:49 to 12:04)

**2.1** No hand model was on this PC, so one was downloaded (rule 23)
- **Evidence:** script `scripts/rig/find-3d-models.ps1` listed every 3D model file (.glb .gltf
  .fbx .vrm .blend .dae .usdz) on E:, D: and all of C: except the Windows folder, in a visible
  window, 11:49:17 to 11:51:55: 216,570 folders read, none left unread, 118 model files, 20 with
  a hand-like word in the path. None is a hand: they are Unreal Engine gizmo "handles" and test
  characters, and two Qt sample figures (log `logs/find-3d-models-20261211-114917.txt`)
- **Label:** MEASURED

**2.2** The hand model is the WebXR Input Profiles "generic-hand" right hand, MIT licence
- **Evidence:** licence read before the download: `LICENSE.md` of the npm package
  `@webxr-input-profiles/assets` 1.0.20 says "MIT License, Copyright (c) 2019 Amazon"; its README
  says "Assets are available under MIT license". Downloaded 11:52 from cdn.jsdelivr.net (GitHub
  did not resolve on this network at 11:51) into `work/downloads/webxr-generic-hand/`
  (`right.glb` 94,004 bytes, `LICENSE.md`, `profile.json`); recorded in `work/downloads/RECORD.md`.
  By its content (`scripts/rig/hand/inspect_hand_glb.py`): glTF 2.0, one skinned mesh of 1,360
  points, 25 finger joints, one plain grey material, no picture texture, sizes in metres (wrist
  to middle fingertip 0.18 m)
- **Label:** MEASURED

**2.3** The hand is untextured: a smooth hand of one even skin colour, with no skin detail,
nails or creases. A hand detector may treat it differently from a real hand
- **Evidence:** the model has no texture (2.2); I gave it one skin colour (RGB cf9f88) and kept
  the head scan's lights. Seen in `results/rig/videos/head-v2-hand-front/sheet-hand.png`
- **Label:** SEEN; the effect on products is JUDGEMENT and is not tested

**2.4** How the hand is posed: the subject's right hand, palm to the face, fingers pointing to
his left and held together, thumb on top, with a plain tapered forearm that comes up from the
bottom left of the picture
- **Evidence:** `scripts/rig/web/hand-scene.js` (pose, forearm, mask) and the values in
  `scripts/rig/web/render.html` (`ARM_OPTS`, `FINGER_POSE`). Size: the head's eye distance taken
  as 63 mm (an assumed adult average; the scan's real size is not known), hand 1.08 times the
  model's size. Pose chosen by looking at three preview renders: in the first the fingers were
  spread and the left eye showed between them, so the fingers were closed, the hand moved
  0.17 units toward the left eye and 0.12 units down, and the colour toned down
  (`results/rig/videos/head-v2-hand-front/preview/sheet-1.png`, `sheet-2.png`,
  `head-v2-hand-turn/preview/sheet-1.png`, all opened)
- **Label:** SEEN

**2.5** Two videos, each 35 s, 1,050 frames, 640x480, 30 frames a second, front light, with the
rig's frame-number code: `head-v2-hand-front` (head facing the camera all the time) and
`head-v2-hand-turn` (the head turns slowly to 15 degrees while the hand is up)
- **Evidence:** motion script (`handPoseAt` in `scripts/rig/web/rig-render.js`): head still for
  the first 8 s (time for a product to start; r6 measured 3.4 to 4.9 s for Fittingbox), then
  three hand events at 8, 16 and 24 s. Each event: the hand rises from below the picture in
  0.5 s, stays 0.8 s, goes down in 0.5 s. In `hand-turn` the head turns to 15 degrees between
  0.25 and 1.75 s after the event starts (to the subject's left in events 1 and 3, to his right
  in event 2), stays turned until 4 s, and turns back by 6 s. Rendered 11:59:22 to 12:02:24
  (88.2 s and 86.8 s); each `.y4m` is 483,846,358 bytes (`logs/make-videos-20261211-115921.log`)
- **Label:** MEASURED

**2.6** Ground truth per frame: all the earlier columns, plus `event`, `hand_phase`, `hand_up`,
`hand_visible`, `hand_px`, `hand_zone_px`, `zone_px`, `hand_zone_share`, and whether each eye
centre and the bridge point is under the hand; and the hand's pixel mask of every frame that
shows it (159 PNG files per video, `masks/mask_NNNNN.png`)
- **Evidence:** the mask is a second render of the same frame with the head black and the arm
  white, without smoothing, so it is exactly the arm's visible pixels. The "glasses zone" is a
  box around the eyes: centre = eye mid-point, half-width 1.0 S, half-height 0.45 S, where S =
  eye distance in pixels divided by the cosine of the turn (about 70 px facing the camera)
- **Label:** MEASURED (definition)

**2.7** When the hand covers the eyes, by the truth of both videos (the same in every event):
the hand is first seen 1 frame after the event starts, enters the glasses zone at +10 frames,
covers an eye centre from +12 to +42 frames (31 frames, 1.03 s; both eyes in 29 of them), covers
at least half the zone from +12 to +42, and has left the zone at +45 frames, the LEAVE frame
(285, 525, 765). The hand is gone from the picture at +54. In `hand-turn` the head is at 13.9
degrees at the leave frame
- **Evidence:** `results/rig/videos/head-v2-hand-front/head-v2-hand-front-hand-events.json` and
  the same for `-turn`, made by `scripts/rig/hand/hand_video_check.py` from the truth CSV
- **Label:** MEASURED

**2.8** Checks of the videos: every frame's code reads right, every mask agrees with the truth,
and the mask lies on the hand
- **Evidence:** `check_video.py --y4m-every 1`: 1,064 of 1,064 pictures right in each video
  (`logs/r15-check-video-head-v2-hand-front.log`, `-turn.log`). Masks: 159 of 159 have exactly
  the truth's hand pixel count. Inside the mask, 96% of pixels (sampled every 10th frame) differ
  by more than 30 grey levels from the empty room, as they should where the hand covers it.
  Looked at: `results/rig/videos/head-v2-hand-front/sheet-hand.png` and
  `head-v2-hand-turn/sheet-hand.png` (12 frames of event 1, mask outline in green): the outline
  follows the hand's edge; in the cover frames the fingers lie over both eyes and the bridge,
  the nose tip and mouth show below the hand. The lead also looked at frame 265 with its mask
  outline and saw the same
- **Label:** MEASURED and SEEN

**2.9** Two faults found on the way, and fixed
- **Evidence:** (1) `check_video.py` crashed at 12:03 on the text "none" in the new
  `hand_phase` column: the rig's truth reader turned every column into a number. Fixed in
  `scripts/rig/rig_tools.py` (a column that is not a number stays text; the old videos read as
  before); re-run 12:04: 0 wrong. (2) The video's meta file has a field "first frame half the
  zone is covered" that is wrong in these two renders (a missing value in `render.html`, fixed
  for later renders); the events are therefore taken from the truth CSV (2.7), not from the meta
- **Label:** MEASURED

## 3. How a run is measured (written 12:06, before any control or product run)

**3.1** Recording is r6's, unchanged except three additions: results go to `results/rig/hand/`,
frames to `work/hand/`, and every run now records whether the page or the try-on frame was ever
hidden and whether the window was ever minimized
- **Evidence:** `scripts/rig/measure/measure.js` (options `resultsRoot`, visibility script in
  every page and frame, window state read every second through the DevTools protocol). The lead
  asked for the last part at about 12:03: the owner may cover or minimize the test window, and
  a minimized window stops the page's drawing. A run that was ever hidden or minimized is
  marked INVALID, kept on record, not used, and repeated
- **Label:** JUDGEMENT (method)

**3.2** Per screen, the r6 tools find where the camera picture is, which camera frame is shown
(frame code), and the pixels the product drew near the eyes (screen minus the camera frame,
"drawn pixels"); new here: the hand mask of the shown frame is placed on the screen the same way
- **Evidence:** new script `scripts/rig/hand/analyze_hand.py` (uses `measure/mtools.py` and
  `measure/analyze_run.py` as they are). Search area as in r6: 2.0 S either side of the eye
  mid-point and 1.3 S up and down. The hand mask is shrunk by 2 camera pixels to give "on the
  hand" and grown by 2 camera pixels to give "off the hand", so that a pixel on the hand's edge
  counts for neither (the mask and the screen can differ by about a pixel after scaling)
- **Label:** JUDGEMENT (method)

**3.3** Where the product's glasses belong is learned from the same run, from screens with no
hand in the picture: r6's fit of one head-fixed point per lens. A screen's glasses are "in
place" when both lens openings are found and each is within 0.15 S of its fitted point (r6's
"off" limit)
- **Evidence:** fit only on screens whose shown frame has no hand pixel and is not within 3 s
  after the hand left the picture, from the first glasses on. So each product is judged against
  its own placement, not against the eye centres
- **Label:** JUDGEMENT (method)

**3.4** Hand events are counted per pass of the video: the fake camera loops every 35 s, so a
75-s product run can show up to six hand events. An event is JUDGED only if the glasses were in
place in at least half of the screens of the 1.5 s before the hand reached the glasses zone
(otherwise the product had not started or had already lost the face, and the event says nothing
about the hand)
- **Evidence:** windows by shown frame number, from the truth (2.7): before = 45 frames before
  the zone-enter frame; cover = zone-enter to leave; full cover = frames where the hand covers at
  least half the zone (+12 to +42)
- **Label:** JUDGEMENT (method)

## 4. Pass limits for the products (written 12:06, before any run)

**4.1 (a) Back in time:** after the hand leaves the glasses zone, the first screen showing a
camera frame at or after the leave frame with the glasses in place must show a camera frame
at most 9 frames (0.3 s) after the leave frame. Every judged event must pass
- **Evidence:** counted in camera frames shown, so the product's own constant picture delay
  (r6: 0.3 to 2.4 frames) is not counted against it: the shopper sees the hand leave and the
  glasses return on the same delayed picture. Also reported: the same gap in screen time, and
  from the moment the camera delivered the leave frame (reference strip)
- **Label:** JUDGEMENT (limit)

**4.2 (b) Not over the hand:** in the full-cover screens of a judged event, at most 10% of the
drawn pixels may lie on the hand. If nothing is drawn at all (fewer than 0.01 S² drawn pixels
per screen on average), (b) passes and is reported as "hidden, not drawn behind the fingers"
- **Evidence (why 10%):** a correct product draws nothing on the hand, so its share is near 0
  (the control measures the method's own floor, section 5). A product that draws over the hand
  puts most of its glasses on the hand, because in full cover the hand covers 58% to 83% of the
  zone (truth, 2.7): its share would be far above 10%. 10% leaves room for the method's own error
  at the hand's edge while still catching a frame drawn over even part of the hand
- **Label:** JUDGEMENT (limit)

**4.3 (c) Not floating:** from the zone-enter frame to 9 frames after the leave frame, no two
screens in a row (showing different camera frames) may show glasses in a wrong place.
"Wrong place" = drawn pixels off the hand and outside the glasses' own box of at least 0.02 S²,
or a lens opening found more than 0.25 S from both fitted lens points
- **Evidence:** the glasses' own box: from 0.9 S left of the left lens point to 0.9 S right of
  the right one, 0.6 S above and below them. One screen alone (one frame, 33 to 67 ms) is
  allowed so that a single odd screen does not decide the result
- **Label:** JUDGEMENT (limit)

**4.4** Also reported for every judged event, without a limit: whether the glasses stayed (in
place through the cover), disappeared (no drawn pixels in most full-cover screens), or jumped
(wrong place); and, during the cover, whether visible parts of the frame are still drawn beside
the fingers ("behind the fingers") or nothing is drawn ("hidden")
- **Label:** JUDGEMENT (method)

## 5. Control runs and their pass limits (written 12:06, before the control runs)

The control is the rig's 3D control try-on (`scripts/rig/web/measure/sim3d.html`, shown through
`control.html`), which draws 3D glasses at the TRUE head pose. New hand modes (`hand=` in its
address): `occlude` draws the glasses behind the hand (cut out by the video's own hand mask);
`over` draws them over the hand; `hide&back=D` draws no glasses from the zone-enter frame until
D frames after the leave frame; `float&back=D` leaves them, in that window, where they were
before the hand came, moved down by 0.9 eye distances (cut out by the hand). One run each,
40 s (one pass, three events), fresh profile, the same recording as the products.

**5.1** C1 `occlude`, head still: (a) back within at most 1 frame in all 3 events; (b) on-hand
share of drawn pixels at most 2% pooled over the full-cover screens; (c) no floating screen
- **Label:** JUDGEMENT (limit)

**5.2** C2 `over`: (b) on-hand share at least 50% pooled, and at least 90% of full-cover screens
classed "over the hand"; (a) at most 1 frame
- **Label:** JUDGEMENT (limit)

**5.3** C3 `hide&back=6`: (a) back after 6 ±1 frames in all 3 events; at least 90% of full-cover
screens classed "nothing drawn"
- **Label:** JUDGEMENT (limit)

**5.4** C4 `hide&back=15`: (a) back after 15 ±1 frames in all 3 events, so the method must report
FAIL on limit 4.1
- **Label:** JUDGEMENT (limit)

**5.5** C5 `float&back=3`: (c) at least 80% of the screens of the window in which the control
draws floating glasses are classed "wrong place", and the method must report FAIL on 4.3; (a)
back after 3 ±1 frames; (b) at most 2% on the hand
- **Label:** JUDGEMENT (limit)

**5.6** C6 `occlude` on `head-v2-hand-turn` (head turning while the hand is up): the limits of
C1
- **Label:** JUDGEMENT (limit)

If a control fails, the method is fixed, not the limit, and all controls are run again.

## 6. Trial runs of the control (12:09 to 12:13; debugging only, not judged)

**6.1** The new window check works: the first trial run's window was minimized 4.2 s after the
click, the check caught it, and the run is INVALID
- **Evidence:** `results/rig/hand/control/try-occlude/run.json`: window "normal" for 7 samples,
  then "minimized" for 71; page and try-on frame both turned "hidden" 4.2 s after the click; the
  screen recording got only 118 screens in 16 s. I did not minimize it; who or what did is not
  known (the owner is using the laptop). Runs thrown away for this so far: 1 (a trial run)
- **Label:** MEASURED

**6.2** Second trial run (valid): the control draws the glasses behind the hand, the analysis
reads every screen, and its picture sheet shows what it measured
- **Evidence:** `results/rig/hand/control/try-occlude-2/sheet.png` (opened): before the hand,
  the black 3D glasses sit on the eyes; in the cover screens only small pieces of rim show
  between and below the fingers (marked blue = drawn off the hand), none marked red (on the
  hand); from the leave frame on the glasses are whole again. Event 1: on-hand share 0.0, back
  1 frame after the leave frame (the first screen after the leave frame showed leave + 1)
- **Label:** SEEN and MEASURED

**6.3** Two changes made after the trial, before any judged run
- **Evidence:** (1) an event cut off by the end of the recording (event 2 of the 16-s trial)
  was judged and failed for lack of screens; now an event is judged only if the recording went
  on to at least 1 s after its leave frame. (2) Added to each event's figures: the mean drawn
  area off the hand during the full cover, so that "hidden behind the fingers" (a little rim
  still showing, as in the control: 0.0156 S² drawn per screen in the trial) can be told from
  "gone". In full cover the hand hides almost all of the frame, so most full-cover screens of
  even a correct product are classed "nothing drawn" (24 of 30 in the trial)
- **Label:** JUDGEMENT

**6.4** The first launch of the control batch window (12:12:41) did not start: the window was
gone 8 s later and no log was written; cause not found. Launched again 12:13:19 with the list
given as a named argument; running (log `logs/r15-batch-controls-20261211-121319.log`)
- **Label:** MEASURED

## 7. Control runs (batch from 12:13:19)

**7.1** C1 (`occlude`) FAILED to record at 12:13: the driver did not find the "I agree" button
of the control page within 30 s (the same page found it within 3 s in the trial and in C2).
Kept on record (`logs/measure-control-C1-occlude.log`); C1 is run again after the batch
- **Label:** MEASURED

**7.2** C2 (`over`, glasses drawn over the hand): the method sees it. 3 of 3 events judged; on
the hand 93.2%, 94.0% and 93.7% of drawn pixels in the full-cover screens; 26, 23 and 26
full-cover screens, all classed "over the hand"; back 0 frames; verdict (b) FAIL as it should be
- **Evidence:** `results/rig/hand/control/C2-over/summary.json`; sheet `.../C2-over/sheet.png`
  (opened): the black rings are drawn on top of the fingers in the cover screens and marked
  red; before and after the hand they are marked blue (off the hand)
- **Label:** MEASURED and SEEN

**7.3** One wording change after the first control analyses (12:23, before any product run):
the correct control C1/C6 had "nothing drawn" in most full-cover screens of some events (24 of
28 in C6 event 1) because the hand hides nearly all of the frame; my label for that was
"disappeared during the cover", which would wrongly suggest a lost face. Labels are now plain:
"nothing drawn in most full-cover screens", "only parts beside the fingers drawn", "drawn over
the hand", "wrong place". No number or limit changed. All six controls were analysed again with
this final script (12:22 to about 12:30, `logs/r15-reanalyse-20261211-122232.log`) before being
judged
- **Label:** JUDGEMENT

**7.4** The C5 sheet shows the method sees floating glasses: in the cover screens the control's
rings sit on the mouth below the hand and are marked yellow (off the hand, outside the
glasses' own box)
- **Evidence:** `results/rig/hand/control/C5-float3/sheet.png` (opened)
- **Label:** SEEN

**7.5** CONTROLS: 30 of 30 checks passed against the limits of section 5 (judged 12:29 by
`scripts/rig/hand/check_hand_controls.py`, on the final analysis; all six runs valid, 3 of 3
events judged in each)
- **Evidence:** verdict file `results/rig/hand/control/check_hand_controls-1229.txt`. Numbers:
  C1 (behind the hand, head still): back 0, 0, 0 frames; on-hand share 0.0; no wrong-place
  screen. C6 (same, head turning): back 0, 0, 0; on-hand 0.0; no wrong place. C2 (over the
  hand): on-hand share 93.6% pooled, 100% of full-cover screens classed "over", method says
  FAIL. C3 (hidden, back after 6): back 6, 6, 6; 100% of full-cover screens "nothing drawn".
  C4 (back after 15): back 16, 15, 15; method says FAIL on (a). C5 (floating, back after 3):
  88 of 94 floating screens (93.6%) classed "wrong place", method says FAIL on (c); back 3, 3, 3;
  on-hand 0.0
- **Label:** MEASURED

**7.6** What a correct product looks like in the numbers, from the controls: during the full
cover it draws about 0.015 to 0.027 S² per screen beside the fingers (small pieces of rim) and
0 on the hand. A product that hides the glasses completely draws 0.000 (C3). So "nothing drawn
in most full-cover screens" is normal even for a correct product; the difference shows only in
that small off-hand amount and in the pictures
- **Evidence:** off-hand drawn mean per event: C1 0.0154, 0.0166, 0.0172; C6 0.0146, 0.0265,
  0.0152; C3 0.0, 0.0, 0.0 (S² per screen)
- **Label:** MEASURED

## 8. Product runs (batch from 12:30:18)

**8.1** Which runs, and why: Fittingbox three runs with the head facing the camera and one with
the head turning; Auglio, DeepAR ShopAR, Jeeliz, Warby Parker and Acep TryLive one run each with
the head facing the camera, as in r6. Each run 80 s (Warby Parker 90 s, TryLive 110 s, because
they started late in r6), so up to six hand events per run. Fresh Chrome profile each run,
front light, this laptop alone (no other test running). Left out: WebAR.rocks (r6: its default
glasses have strongly tinted purple lenses and the glasses finder sees no lens opening, so no
placement can be learned); the other products r6 could not measure (r6 section 9)
- **Evidence:** `scripts/rig/hand/lists/products.txt`
- **Label:** JUDGEMENT

**8.2** The first Fittingbox run (H-front-1, 12:30) FAILED and is not used: my driver had scrolled
the page so that the try-on picture sat 300 px too high and the eyes were off the screen
- **Evidence:** before the click, Fittingbox's "I agree" sat fully visible at y = 662 of the
  709-px page (`results/rig/hand/fittingbox/H-front-1/before_click.png`, opened); the driver
  scrolled it to the middle of its panel (click at y = 354), and the try-on that replaced the
  notice kept that scroll: screens show the head only from the glasses down
  (`.../H-front-1/scrolled-view-f_00300.jpg`, opened). The analysis could not read the frame
  code on any screen. Fix (12:38, `measure.js`): the button is scrolled only when it is not
  already fully in view. Checked with a 14-s trial (`.../try-scroll/fixed-view-f_00600.jpg`,
  opened): the whole head with glasses on screen. The batch was stopped and started again at
  12:38:18 with the same list, the first run renamed H-front-1r (`logs/r15-batch-products-20261211-123818.log`).
  Whether r6's Fittingbox runs (04:31) were scrolled too is not known to me; r6's analysis read
  the frame code and found the glasses on them (r6 section 8), so the eyes were on screen then
  (their pictures not opened by me)
- **Label:** MEASURED and SEEN

**8.3** Fittingbox, run H-front-1r (12:38, valid): the glasses never left the face; they are
drawn OVER the hand. All 6 judged events: (a) PASS, back 1, 1, 1, 1, 2, 1 frames after the leave
frame (Fittingbox shows every second camera frame, so the first screen after the leave frame
already shows leave + 1 or + 2, with the glasses on); (b) FAIL, 73% to 75% of the drawn pixels on
the hand (0.740, 0.741, 0.749, 0.745, 0.744, 0.731), every full-cover screen classed "over the
hand" (42, 37, 43, 26, 16, 31 screens); (c) PASS, no wrong-place screen; no screen without
glasses in any cover window
- **Evidence:** `results/rig/hand/fittingbox/H-front-1r/summary.json`; sheet
  `.../H-front-1r/sheet.png` (opened): before the hand the black Pantos frame sits on the eyes;
  while the fingers cover the eyes, the whole frame, both rims and the bridge, is drawn on top of
  the fingers (marked red), in the same place as before; as the hand goes down over the mouth the
  frame is whole on the eyes again. Click to first glasses 4.67 s; machine CPU median 50.7%
- **Label:** MEASURED and SEEN

**8.4** JUDGEMENT: with the head still, this run cannot tell whether Fittingbox kept tracking
the face under the hand or only held the last position; the turning-head run (H-turn-1) is
meant to tell
- **Label:** JUDGEMENT

**8.5** Fittingbox, all four runs (valid; 21 judged events in all): (a) PASS in every judged
event, (b) FAIL in every judged event, (c) PASS in every judged event. It never lost the
glasses under the hand: it kept drawing the whole frame on top of the fingers
- **Evidence (MEASURED, from each run's `summary.json`):** on-hand share of the drawn pixels in
  the full-cover screens, per judged event: H-front-1r 74.0, 74.1, 74.9, 74.5, 74.4, 73.1%;
  H-front-2 75.2, 74.1, 74.4, 71.5, 74.3, 71.8%; H-front-3 70.9, 71.9, 70.6, 69.5, 70.4, 70.1%;
  H-turn-1 71.7, 68.4, 69.7% (limit 10%). Back after the leave frame, in camera frames:
  1, 1, 1, 1, 2, 1 / 0, 1, 0, 1, 0, 2 / 1, 1, 2, 1, 1, 1 / 2, 0, 0 (limit 9); in every case the
  very first screen at or after the leave frame already had the glasses in place. From the
  moment the camera delivered the leave frame to that screen: 34 to 165 ms, which is
  Fittingbox's own picture delay (r6: 72 to 81 ms behind a plain video, every second frame
  shown), not a loss. No wrong-place screen in any judged event; no screen without glasses in
  any cover window
- **Label:** MEASURED; the sheets `results/rig/hand/fittingbox/<run>/sheet.png` of H-front-1r
  and H-turn-1 opened (SEEN: the frame is drawn over the fingers in every cover screen shown)

**8.6** Fittingbox keeps TRACKING the head under the hand, not only holding the last position:
in H-turn-1, with the head turned 10 to 11 degrees since the hand came, the lens centres found
lie 0.09 to 0.16 S from where they belong at the true pose, and 0.32 to 0.38 S from where they
would be if held at the pose before the hand (the two places are 0.35 to 0.38 S apart)
- **Evidence:** `scripts/rig/hand/follow_check.py fittingbox H-turn-1`; 40 to 44 lens
  observations per event number (both passes of the video together). In the sheet the frame turns
  with the head while the fingers cover the eyes
- **Label:** MEASURED and SEEN

**8.7** In H-turn-1 Fittingbox changed the SIZE of the frame during a hand event: in the first
pass of the video the frame was wide (its top bar above the brows); during the third hand
event (about 26 to 27 s after the click) it came back narrower and stayed so. Because the
method learns one placement per run, the three first-pass events did not count as "in place
before the hand" and were not judged (as the method written at 12:06 says); the three
second-pass events were judged. The size change is not counted as a failure of (a), (b) or (c)
- **Evidence:** sheet `results/rig/hand/fittingbox/H-turn-1/sheet.png` (opened): frames 720 to
  757 wide, frames 765 to 785 narrow; the run's single fit leaves 6.0 px RMS (0.07 to 0.10 px in
  the three head-still runs). Click to first glasses 7.87 s in this run (4.56 to 4.72 s in the
  others). A check with a fit on the second pass only is in section 9
- **Label:** SEEN and MEASURED

**8.8** The laptop was not idle during the product runs: the owner's own programs were running
(at 12:49, in 3 s: Chrome of the test 3.5 + 2.3 + 1.6 CPU-seconds, `cpplus_dahua_snappy_download`
2.45, VS Code and its C++ tools about 2.9). Machine CPU median during the Fittingbox recordings:
50.7, 65.7, 72.3 and 87.6%. No other agent's test was running. The hand results above are
counts of frames and pixels, which this load affects little; timing figures in ms are less
certain than r6's
- **Evidence:** `scripts/rig/hand/cpu_now.ps1` at 12:49; `machine_cpu_percent_median` in each
  `summary.json`
- **Label:** MEASURED (load); JUDGEMENT (its effect)

**8.9** Auglio, run H-front-1 (12:48, valid, 5 judged events): (a) PASS, (b) FAIL, (c) PASS.
Like Fittingbox, it keeps its tinted sunglasses on the face under the hand and draws them over
the fingers
- **Evidence:** on-hand share per judged event 85.8, 89.6, 87.4, 96.0, 90.3% (limit 10%); every
  full-cover screen classed "over the hand" (45, 39, 42, 38, 38); back 0, 2, 0, 2, 0 frames, each
  on the first screen at or after the leave frame; wrong-place screens 6, 3, 7, 0, 3 of 53 to 59,
  never two different camera frames in a row (repeats of one shown frame). The first hand event
  (14 s after the click) came while Auglio still showed its loading circle; its glasses first
  appeared 18.3 s after the click, so that event is not judged. Sheet
  `results/rig/hand/auglio/H-front-1/sheet.png` (opened): the dark frame and lenses are drawn
  on top of the fingers in every cover screen shown. Machine CPU median 81.3%
- **Label:** MEASURED and SEEN

**8.10** DeepAR ShopAR, run H-front-1 (12:51, valid, 6 judged events): (a) PASS, (b) FAIL,
(c) FAIL. It also draws the glasses over the hand, and under the hand they jump: smaller, lower,
tilted, or for a moment gone
- **Evidence:** on-hand share per judged event 58.8, 77.1, 61.5, 60.7, 72.5, 74.0%; full-cover
  screens "over the hand" 37, 27, 31, 36, 31, 26 ("nothing drawn" 2, 0, 2, 2, 0, 0); wrong-place
  screens 33 of 52, 8 of 38, 29 of 51, 34 of 55, 20 of 39, 13 of 35, with runs of different
  camera frames in a row, so (c) fails in every judged event; back 0 frames in every event, on
  the first screen at or after the leave frame. Sheet `results/rig/hand/shopar/H-front-1/sheet.png`
  (opened): with the fingers over the eyes the frame is drawn on top of them, but smaller and
  lower than before (frame 256), tilted and higher (frame 495), or not at all (frame 735); as soon
  as the hand is below the eyes it is back at its normal size and place. Machine CPU median 69.5%
- **Label:** MEASURED and SEEN

**8.11** Jeeliz, run H-front-1 (12:54, valid, 6 judged events): (a) FAIL, (b) FAIL, (c) FAIL.
Under the hand its glasses shrink and slide down onto the nose, partly over the fingers; after
the hand leaves they sit on the nose or mouth, then vanish while Jeeliz shows its face-search
animation, and come back late in 3 of 6 events
- **Evidence:** back after the leave frame 19, 2, 35, 55, 0, 4 frames (limit 9: three fail; 0.62,
  1.15 and 1.87 s on the screen); on-hand share 38.3, 37.8, 36.7, 38.4, 71.0, 71.3% (limit 10%);
  wrong-place screens 40 of 41, 35 of 43, 42 of 45, 40 of 43, 24 of 33, 31 of 41. Sheet
  `results/rig/hand/jeeliz/H-front-1/sheet.png` (opened): from frame 255 on the tortoise-shell
  sunglasses are smaller and lower, below the fingers on the nose, with parts over the hand;
  at the leave frame (284, 765, 285) they sit on the nose and mouth; then white arcs and a white
  face-outline drawing (its search animation) replace them for up to about 2 s. NOTE on the method:
  my "wrong place" count includes that search animation (it is drawn off the hand and outside
  the glasses' box), which is not glasses; (c) fails on the glasses alone, which sit on the nose
  in two or more screens in a row in the four events shown in the sheet (SEEN); for the other two
  events only the count says so. Machine CPU median 78.9%
- **Label:** MEASURED and SEEN

**8.12** Warby Parker, run H-front-1 (12:59, valid, 8 judged events): (a) PASS, (b) FAIL,
(c) PASS. The same behaviour as Fittingbox: the frame stays in place on the face through the
cover and is drawn over the fingers
- **Evidence:** on-hand share per judged event 70.7, 70.2, 71.8, 71.3, 72.6, 73.2, 73.5, 74.4%;
  every full-cover screen "over the hand" (21 to 51 per event); back 0 frames in 7 events and 1
  in one, each time on the first screen at or after the leave frame; no wrong-place screen; no
  screen without glasses in any cover window. Warby opens the camera before its "I'm ready"
  button, so the video was already running at the click and the first event in the recording
  was the video's second one. Sheet `results/rig/hand/warbyparker/H-front-1/sheet.png` (opened):
  the dark round frame lies on top of the fingers, in its place, in every cover screen shown.
  Machine CPU median 41.5%
- **Label:** MEASURED and SEEN

**8.13** Acep TryLive, run H-front-1 (13:04, valid, 9 judged events): (a) PASS, (b) FAIL,
(c) FAIL in 7 of 9 events. It draws the glasses over the hand, and under the hand they jump:
smaller and turned while the hand rises, larger and lower while it covers the eyes, tilted as
it leaves
- **Evidence:** on-hand share per judged event 81.9, 61.9, 62.4, 57.7, 83.7, 85.1, 60.5, 53.5,
  77.7%; every full-cover screen "over the hand"; wrong-place screens 0 of 17, 17 of 24, 14 of
  27, 26 of 32, 9 of 33, 10 of 32, 19 of 29, 27 of 32, 4 of 30 (the first and last events pass
  (c)); back 4, 5, 9, 2, 9, 8, 0, 4, 4 frames (limit 9: all pass, two exactly at the limit). In
  this run TryLive showed only about 7.5 camera frames a second (r6 measured 30 on this laptop
  when it was less loaded, section 9.3), so its first screen after the leave frame often came 4 to
  9 frames later; from the moment the camera delivered the leave frame to glasses on screen
  took 200 to 617 ms. Sheet `results/rig/hand/trylive/H-front-1/sheet.png` (opened): small and
  tilted frame on the fingers at frames 496, 738 and 254 (pass 2); larger frame, low on the face,
  over the fingers at 509, 522, 749, 756, 270, 276; at 284 and 289 the frame is tilted with one
  temple up, at 297 it is low on the nose; by 301 it is back in place. Click to first glasses 6.05 s (r6: a 34.6-s
  loading circle in its one run). Machine CPU median 74.4%
- **Label:** MEASURED and SEEN

## 9. Checks on the results (13:08 to 13:12)

**9.1** Fittingbox's turning-head run judged again with the placement learned only from the
second pass of the video (after its size change): the same verdicts for the same three judged
events, and the fit is clean
- **Evidence:** `R15_FIT_FROM_S=28 R15_TAG=fitfrom28` run of `analyze_hand.py`; fit 0.175 px RMS
  (the whole-run fit: 6.0 px); judged events 3: (a) PASS (back 2, 0, 0 frames), (b) FAIL (on hand
  71.7, 68.4, 69.7%), (c) PASS (0 wrong-place screens); the first-pass events again not judged
  (`results/rig/hand/fittingbox/H-turn-1/summary-fitfrom28.json`). Tracking under the hand with
  this fit: lens centres 0.06 to 0.15 S from their place at the true pose, 0.33 to 0.39 S from
  the held place (`follow_check.py fittingbox H-turn-1 summary-fitfrom28.json`)
- **Label:** MEASURED

**9.2** The hand itself did not slow any product's picture much: shown frames a second with no
hand in the picture / during the cover: Fittingbox 14.9 / 14.9, 14.9 / 14.9, 14.9 / 12.0 (turn run
9.8 / 8.8); Auglio 12.0 / 11.9; ShopAR 30.3 / 29.4; Jeeliz 20.0 / 29.4; Warby Parker 20.0 / 20.0;
TryLive 7.5 / 6.7; control 30.3 / 30.3
- **Evidence:** `scripts/rig/hand/rate_by_phase.py` (median time between changes of the shown
  frame)
- **Label:** MEASURED

**9.3** But the laptop was busier than in r6, and several products showed fewer frames a second
than r6 measured on the same laptop: Auglio 12 (r6 30.3), Jeeliz 20 (29.4), Warby Parker 20
(29.4), TryLive 7.5 (30.3); Fittingbox 14.9 in three runs (r6 15.0) but 9.8 in the turn run.
So the timing figures in ms in section 8 hold only for this load; the hand results ((b) drawn
over the hand, (c) jumps) are seen in the pictures and do not depend on it. (a) is counted in
camera frames, but a product that shows fewer frames reaches its first screen after the leave
frame later: TryLive's two events at exactly 9 frames could pass or fail with another load
- **Evidence:** 9.2; r6 section 9 table; machine CPU median per run here 41.5% to 87.6% (r6's
  Fittingbox runs: 23% to 52%)
- **Label:** MEASURED (rates); JUDGEMENT (meaning)

## Answer in short

Method check: the control passed 30 of 30 checks (section 7). 55 hand events were judged on six
products, all in valid runs (never hidden or minimized). Limits: (a) glasses back within 9 camera
frames (0.3 s) after the hand leaves the eye zone; (b) at most 10% of the drawn pixels on the hand
while it covers the eyes; (c) no glasses in a wrong place in two screens in a row.

**A.1** No product tested draws the frame behind the fingers. All six draw it over the hand in
every judged event: limit (b) FAILS for all of them
- **Evidence:** share of drawn pixels on the hand, ranges over judged events: Fittingbox 68.4 to
  75.2% (21 events, 4 runs); Auglio 85.8 to 96.0% (5); DeepAR ShopAR 58.8 to 77.1% (6); Jeeliz
  36.7 to 71.3% (6); Warby Parker 70.2 to 74.4% (8); Acep TryLive 53.5 to 85.1% (9). Sheets opened
  for every product (for Fittingbox 2 of its 4 runs: H-front-1r and H-turn-1; H-front-2 and
  H-front-3 by numbers only; section 8)
- **Label:** MEASURED and SEEN

**A.2** Fittingbox: (a) PASS, back 0 to 2 frames in all 21 events; (b) FAIL; (c) PASS, 0
wrong-place screens. It never loses the glasses under the hand and keeps tracking a turning
head behind it; it only draws them on top of the fingers. Once (turn run) it changed the frame's
size during a hand event
- **Label:** MEASURED and SEEN (sections 8.3 to 8.7, 9.1)

**A.3** Auglio: (a) PASS, 0 to 2 frames (5 events); (b) FAIL; (c) PASS (0 to 7 odd screens per
event, never two frames in a row)
- **Label:** MEASURED and SEEN (8.9)

**A.4** DeepAR ShopAR: (a) PASS, 0 frames (6 events); (b) FAIL; (c) FAIL in 6 of 6: under the
hand the frame shrinks, drops, tilts or vanishes (8 to 34 wrong-place screens per event)
- **Label:** MEASURED and SEEN (8.10)

**A.5** Jeeliz: (a) FAIL in 3 of 6 events (back after 19, 35, 55 frames: 0.6 to 1.9 s); (b) FAIL;
(c) FAIL in 6 of 6: the frame slides down onto the nose under the hand, then gives way to a
face-search animation
- **Label:** MEASURED and SEEN (8.11)

**A.6** Warby Parker: (a) PASS, 0 to 1 frame (8 events); (b) FAIL; (c) PASS, 0 wrong-place
screens. Same behaviour as Fittingbox
- **Label:** MEASURED and SEEN (8.12)

**A.7** Acep TryLive: (a) PASS, 0 to 9 frames (9 events; two exactly at the limit, at only about
7.5 shown frames a second in this run); (b) FAIL; (c) FAIL in 7 of 9: the frame changes size and
tilt under the hand
- **Label:** MEASURED and SEEN (8.13, 9.3)

**A.8** JUDGEMENT, for our product: coming back fast after a hand is already done by the best
(Fittingbox, Warby Parker, Auglio keep the glasses steady through a 1-s cover). Drawing the
frame behind the fingers is done by none of the six on the web. That is the measurable gap this
test found: a product that cuts the frame out where the hand is, while keeping it steady like
Fittingbox, would pass all three limits. The rig can now judge that, frame by frame
- **Label:** JUDGEMENT

## Not tested and why

- WebAR.rocks: its default glasses have strongly tinted lenses that the glasses finder cannot
  see (r6), so no placement can be learned; not run.
- The other products r6 could not measure (Camweara, GlamAR, Perfect Corp, KiXR, VirtualTry and
  others, r6 section 9), and Snap's eyewear template with its "Hand Occluder" (it runs inside
  Snapchat and Snap's kit, not on a web page; report 14.2): not run.
- The turning-head video on products other than Fittingbox: not run (one run each was the brief;
  time). So for them it is not shown whether the glasses track a head that turns behind the hand.
- A real hand, a real person, a real webcam: not tested. The rendered hand is untextured, comes
  from one side, covers both eyes for about 1 s with the fingers together. Not tested: one eye
  only, the other hand, fingers apart, a slower or faster hand, a longer cover, a hand touching
  the frame (the take-off gesture), other light (dim, side, back).
- Variance: only Fittingbox has repeats (three runs head still plus one turning). The others are
  one run each (5 to 9 judged events each).
- Load: the owner's own programs were running (section 8.8); several products showed fewer
  frames a second than in r6 (9.3), so timing figures in ms are for this load only.
- Product settings: only each public demo's default frame and settings were used. Whether a
  product has a hand-occlusion option that its demo does not switch on was not checked.
- Phones, other browsers, other computers: not tested (Chrome on this laptop only).
- Tests 2 and 3 of report section 14.12 (cost of a hand model; five people): not part of this
  brief.

Runs thrown away: 1 for a minimized window (trial run `try-occlude`, 12:09); also 1 control
recording that failed (start button not found, C1 at 12:13, re-run) and 1 Fittingbox run that my
driver had scrolled (H-front-1 at 12:30, re-run as H-front-1r after the fix). All kept on record.
Bulk screen frames were deleted after analysis except `work/hand/fittingbox/H-front-1r/`
(179 MB), kept for the checker. Clock-time stamps come from the clock; numbers from the scripts
named; `scripts/rig/hand/short_answer.py` prints the ranges used above.

FINISHED 13:14
