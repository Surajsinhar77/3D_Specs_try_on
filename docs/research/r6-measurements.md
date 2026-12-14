# r6: measured speed, lag and placement of live glasses try-on, starting with Fittingbox

Started 2026-12-11 01:52 (clock). Agent r6.

Why: nobody publishes measured camera-to-screen delay or placement accuracy for these
products. Fittingbox only claims "under 400 milliseconds" (its own claim, not measured by
anyone found). This file measures them with the rendered head from the test rig
(`scripts/rig/README.md`), whose exact eye, bridge and ear positions are known in every frame.

Status (06:13): FINISHED, then RE-ANALYSED (section 11). Controls 17 of 18 passed (sections 3, 7); Fittingbox measured alone
(section 8); seven other products measured alone, one run each (section 9); summary and what it
means in section 10. Earlier sections keep the PROVISIONAL runs and the method's failures on
record. I was stopped 03:11 to 03:22 by the account's usage limit.

## 1. Method (written 2026-12-11 02:10, before any control or product run)

Scripts: `scripts/rig/measure/` (driver `measure.js`, analysis `analyze_run.py`, tools
`mtools.py`, self-check `check_tools.py`); control pages `scripts/rig/web/measure/`
(`control.html`, `sim.html`; they sit under `web/` because the rig server serves only that).

**Recording.** `measure.js` starts a visible Chrome 159 (window 1280x860, page area
1264x709 CSS px, device scale 1) whose camera is a rig video, and attaches through the
DevTools protocol to every target: the page, frames running in other processes, workers.
On each it records network traffic and applies the CPU slowdown and network conditions of
the run. On every page and frame it adds one small script that only notes the times when
`getUserMedia` was called and answered (it changes nothing else). The page is opened; the
start button ("I agree") is found by its text in whichever frame holds it and clicked with a
real mouse event; the clock time of the click is kept. The screen is recorded from before
the click with `Page.startScreencast` (JPEG, quality 80, every frame Chrome sends, each with
Chrome's own timestamp).

**Reference strip.** 3 s after the page's own camera request is answered, `measure.js` adds
a 240x20 px strip in the bottom-right corner that shows the same camera in a plain video
element (the top band of the picture, with the frame-number code). Chrome gives every page
of one browser the same camera frames (to be checked by the controls). So every recorded
screen shows two frame numbers at the same instant: the newest camera frame (strip) and the
frame the product is showing. Their difference is the delay the product adds to the camera
picture, with no clock to line up.

**Where the camera picture is on the screen.** SIFT features of the empty room
(`background.png` of the video) matched to a recorded screen (mirrored and not), affine fit
with RANSAC, then sharpened with OpenCV's ECC alignment on the shown camera frame itself.
One mapping per run. Self-check (`check_tools.py`, limits written in the script before its
run): synthetic screen at 2.2x, mirrored, top and bottom cut, JPEG: mapping error 0.063 px
at the eye points (limit 0.3), code read right, projection of the head points 0.001 px from
the truth (limit 0.05), ring centres found within 0.40 px (limit 0.5). ALL PASSED at 02:09.

**Frame shown.** The rig's frame code read through the mapping (any of the three copies).

**Glasses.** The camera frame shown is read from the `.y4m` file, mapped onto the screen,
and compared with the screen near the eyes: pixels that differ by more than a threshold
(Otsu's, kept between 25 and 60 grey levels) are glasses (or anything else the product
draws there). "Glasses shown" = such pixels cover at least 0.04 S², where S is the face size
in screen pixels (eye distance of the truth divided by the cosine of the turn). Lens centres
= centres of the openings enclosed by glasses pixels in at least 75% of 32 directions,
refined by an ellipse fitted to the inner edge of the rim (works when the rim has gaps).

**Glasses lag and tracking error.** Each lens centre is modelled as a point fixed to the
head (3 unknowns per lens, in head coordinates), seen at frame (shown frame - k). The two
points and k (from -4 to +16 frames in steps of 0.25) are fitted to all frames with both
lenses found. k = frames by which the glasses trail the face shown. What the fit leaves =
**tracking error**: shown in source pixels (the camera's 640x480 picture) and as a share
of S. The fitted points also say where the product puts the lenses relative to the eyes
(its own choice of fit, not an error). Also given: the plain distance from each lens centre
to the truth eye centre. A lens is **off** when the fit leaves more than 15% of S.

**Rates.** Over the steady part (from 2 s after the first glasses to the end): screencast
frames a second (the ceiling of what can be seen), changes of the reference frame number
a second (camera seen through the recording), changes of the product's shown frame number
a second (= its displayed frame rate, up to that ceiling).

**Start-up.** From the click to the first recorded screen that shows a camera frame with
glasses; uncertainty = the gap to the screen before it. Bytes: every request in every
target that finished by then (Chrome's encoded size, headers included), fresh profile so
nothing is cached.

**What this does NOT measure.** The delay of a real webcam itself (the same for every
product); the delay from Chrome's compositor to the glass of the display; anything about
how real the glasses look.

## 2. Pass limits for the controls (written 02:10, before the control runs)

The control page (`control.html` showing `sim.html` from the other host name, so in its own
process, like a product's try-on frame) is a try-on that reads the frame code itself and draws
two rings, bridge and temples at the TRUE eye centres, with known faults set in its address.
The method must recover each known value:

| Control | Known value | Pass limit |
|---|---|---|
| V1 frame numbers read | - | product frame and reference strip read in at least 95% of steady screens |
| V2 glasses lag 0 | 0 frames | fitted k within ±0.5 frame |
| V3 glasses lag 4 | 4 frames | fitted k within 4 ±0.5 |
| V4 placement, no offset | 0 px | still-segment mean lens-to-eye distance at most 1.0 source px; tracking error RMS over all segments at most 1.5 source px |
| V5 offset dx=+5, dy=-3 | (+5, -3) source px | still-segment mean (lens mid minus eye mid) within ±1.0 px of (+5, -3) in each axis |
| V6 extra display delay 200 ms | +6.0 frames over V2 | picture delay (reference minus product) rises by 6.0 ±1.0 frames over the lag-0 run |
| V7 frame rate cap 15 | 15 a second | product picture changes 15 ±1.5 a second |
| V8 start-up: glasses 2,000 ms after the first camera frame | the page's own log | click-to-glasses within [page's own value, page's own value + one screencast gap + 50 ms] |
| V9 bytes: page downloads a 5,893,813-byte file after the click | ≥ 5,893,813 | bytes counted at least the file size, at most the file size + 300,000 |
| V10 CPU slowdown reaches the try-on frame and its worker | 4x and 6x | the page's own timing loop is 3x to 5x slower at 4x, 4.5x to 7.5x slower at 6x (main thread; worker reported, no limit) |
| V11 camera shared | - | in V2 the reference minus product delay is between 0 and 3 frames |
| V12 network conditions reach the frame (added 02:12, before its run) | Fast 4G: 1,012,500 bytes a second, 165 ms | the page's own download of the 5,893,813-byte file takes 5.99 s ±20% |
| V7b frame rate cap 20 (added 02:23, before its run) | 20 a second | rate from the median time between changes of the shown frame: 20 ±2 |
| V7c uncapped (added 02:23; judged on the V2 run, already recorded) | 30 a second | rate from the median interval: 30 ±3 |

The lag-0 plumbing run `control/try1` (02:03) was used to debug the scripts; the
validation runs are new runs.

Changes made after the first control runs, said here so that nothing is hidden:

- 02:17, after V3 (lag 4): in the fast shake the lagging rings were found in only 55% of
  frames, because the search area around the true eyes (1.5 x 1.0 S) was too small for
  glasses that trail by 4 frames. Widened to 2.0 x 1.3 S. All control runs are analysed again
  with the final scripts before they are judged.
- 02:22, after V2 and V7: the screen recording sends a frame only when the page itself
  redraws (a plain video element updating does not trigger one), and it drops some under
  load: at 30 shown frames a second it caught 26, at 15 it caught 13.8. So the plain count
  of changes reads low. Added: the rate from the median time between changes (a dropped
  change lengthens one interval, the median stays). Checked on a new run at a rate not used
  before (V7b, 20 a second) and on V2 (V7c). These two analysis edits were made while the
  batch of controls was still running; they only add or widen, and every control number
  below comes from one final re-analysis.

Labels used below:

- MEASURED: from a script on recorded data, with no other heavy program running.
- PROVISIONAL: measured the same way, but while another agent's work was running on this
  laptop (r5's Chrome on port 9335; from about 02:30 also r7, Chrome on 9337 and heavy jobs
  flagged by `work/busy/r7-heavy.txt`); each run records which of these it saw, and the
  whole machine's CPU use. To be re-run alone.
- NOT MEASURED: with the reason.

## 3. Control results (runs 02:12 to 02:28, judged 02:41 by `check_controls.py`)

All control runs were PROVISIONAL: r5's Chrome was running (machine CPU median 43% to 76%
during the runs). One run per control. Results folder `results/rig/measure/control/`.

| Check | Result | Measured | Limit |
|---|---|---|---|
| V1 frame numbers read | PASS | product 100%, reference strip 100% of steady screens | ≥95% |
| V2 glasses lag 0 | PASS | k = 0.0 frames | 0 ±0.5 |
| V3 glasses lag 4 | PASS | k = 4.0 frames | 4 ±0.5 |
| V4 placement, no offset | PASS | still: lens centre 0.14 px from eye centre; tracking error RMS 0.110 px over all segments | ≤1.0 / ≤1.5 px |
| V5 offset (+5, -3) | PASS | still mean (+5.05, -3.30) px | ±1.0 px each |
| V6 extra display delay 200 ms | PASS | delay rose 6.03 frames = 201 ms | 6.0 ±1.0 frames |
| V7 rate cap 15 (plain count) | PASS | 13.79 a second (from median interval: 15.0) | 15 ±1.5 |
| V7b rate cap 20 (median interval, new run) | PASS | 20.0 a second (plain count 18.45) | 20 ±2 |
| V7c uncapped 30 (median interval) | PASS | 29.97 a second (plain count 26.0) | 30 ±3 |
| V8 start-up | PASS | 2.446 s; the page's own 2.421 s + 0.011 s from the driver's click to the page's | [2.432, 2.515] s |
| V9 bytes | PASS | 6,094,765 counted | 5,893,813 to 6,193,813 |
| V10 CPU 4x reaches the frame | **FAIL** | main thread 5.30x slower (15.8 → 83.8 ms) | 3x to 5x |
| V10 CPU 6x reaches the frame | PASS | main thread 7.28x slower (15.8 → 115 ms) | 4.5x to 7.5x |
| V11 camera shared | PASS | reference minus product 0.07 frames | 0 to 3 |
| V12 network reaches the frame | PASS | 5,893,813 bytes in 6.37 s | 5.99 s ±20% |

14 of 15 passed. What the two odd results mean:

- **V10 4x failed its limit by overshooting**: the slowdown does reach the try-on frame, but
  Chrome's "4x" made the frame's main thread 5.3x slower here (the baseline was taken in
  another run under a different load from r5, so the ratio is rough). So the CPU conditions
  below are named by Chrome's setting and are not exact multiples. Not fixable in my
  method; it is what Chrome's throttling does on this laptop under this load. To be re-run
  alone.
- **CPU slowdown does NOT reach workers.** Chrome refused it for the worker target:
  "Emulation.setCPUThrottlingRate: Operation is only supported for pages, not workers"
  (logged in `run.json`), and the control's worker loop was not slower (0.40x and 0.43x,
  i.e. faster, of a noisy baseline). So for any product that runs its face tracking in a
  worker, the 4x/6x runs slow only its page thread, and understate a cheap machine. For
  that reason I added a second stand-in (`affinity`): every process of the test Chrome
  held to two logical CPUs (10 and 11), which slows workers and the GPU process too. It is
  crude and is labelled as such where used.

Also seen in the controls: the control page itself drops from 30 to 20 frames a second at
4x and 6x (its own per-frame work), and its picture delay rises to 1.0 and 2.6 frames: the
method sees a slowed page as slowed. The fake camera loops: frame numbers wrap from 1049 to
0 at 35 s (`fake_camera_wrapped: true` in V2), as the brief asked to check. Chrome's own
figure for the plain video element, capture to expected display, was 22.6 ms (median of
1,105 frames, V2): the reference strip is itself about 1 frame behind the camera; product
delays below are given on top of that.

## 4. A flaw found on Fittingbox's first run, and the fix (02:44 to 02:47)

First Fittingbox run `fittingbox/front-1` (02:41, PROVISIONAL: r5's Chrome running, machine
CPU median 75%). The glasses finder said "glasses shown" 1.604 s after the click. Looking at
the screens (`results/rig/measure/look/fb-front1-start.png`, opened): at 1.6 s Fittingbox shows the
camera picture with everything outside a white-cornered face box **darkened** (its
"searching" screen); the glasses first appear at 5.05 s (screen 402). My finder had counted
the darkening as glasses pixels. The same happened after the fast shake, where it even
"found" two lenses inside the darkened room (screen 1368, `results/rig/measure/look/fittingbox-front-1-1368.png`).
So the first analysis of front-1 was wrong on start-up and on "missing"; it stays on record
here as wrong and is replaced by the re-analysis.

Changes (all in `mtools.find_glasses` / `lens_centres`):

1. Brightness correction: the ratio of screen to camera brightness, median over half a face
   width, is applied to the camera frame before comparing (only where it differs from 1 by
   more than 6%). A darkened screen no longer counts; thin rims are untouched.
2. "Glasses shown" now needs at least one lens opening, not only changed pixels.
3. Plausibility: lens opening radius at most 0.45 S (was 0.6), within 1.4 S of the true eye
   mid-point, and two lenses 0.4 to 1.6 S apart.
4. The rim ellipse is fitted twice, the second time with rays cast from the first centre.

On the way, the tool self-check (`check_tools.py`) FAILED once: after changes 1 to 3 the ring
centres were 0.506 px off (limit 0.5); the cause was that the result depended on the starting
point of the rays. Change 4 removed that: 0.472 px, ALL PASSED (02:46). On the Fittingbox
screens checked by eye: searching screens 331 and 1368 now "not shown"; screen 1317 (the
glasses thrown onto the mouth at the start of the shake) "not shown" (no lens opening: it
counts as missing or unusable); glasses screens 402, 700, 1445 found with the same lens
centres as before within 0.3 px.

All controls are analysed again with this final finder and judged again before any
Fittingbox number is used (next section).

**Controls judged again at 03:01 with the final finder** (all 9 control runs re-analysed
02:47 to 03:00, `logs/r6-reanalyze-20261211-024739.log`; verdict saved in
`results/rig/measure/control/check_controls-0301.txt`): the same 14 of 15 passed, the same
V10 4x overshoot failed. Changed values: V4 still 0.14 px, RMS 0.110 px; V5 (+5.05, -3.30)
px. The section-3 table shows these final values. So the method is used on products, with
the CPU conditions named by Chrome's setting and not taken as exact multiples.

## 5. Second flaw: the far lens behind the nose, and a 3D control (03:03 to 03:24)

Looking at `results/rig/measure/fittingbox/front-1/sheet.png` (opened): when the head is
turned, Fittingbox hides the part of the far lens that is behind the nose (correctly). The
far lens opening is then cut, and my "lens centre" of it lands on the nose or below it
(screens of camera frames 144 and 258 in the sheet). The 2D ring controls have no nose in
front of a lens, so they could not catch this.

Change (03:05, `analyze_run.py`): when the head is turned more than 20 degrees, only the
near lens is used in the fit and in the error figures. The summary now also reports near and
far lens errors by turn angle, to check the 20 degrees. On front-1: |yaw| 30-46 degrees, near
lens 3.3 px RMS, far lens 8.5 px; turn segment tracking error 4.2 -> 2.9 px RMS.

What is still not known after that: how much of the remaining turn and nod error is my
method's own error on real 3D glasses seen at an angle. So a **3D control** was added
(`web/measure/sim3d.html`, opened with `control.html?page=sim3d`): it reads the frame code,
takes the TRUE head pose of that frame, and renders 3D glasses (two elliptical rings, bridge,
temples; three.js r160 used where it is on this PC) fixed to the head, with the same camera as
the rig and the head scan hiding what the head hides (depth only). Its lens centres are
head-fixed points: eye centre + (0, -0.06, +0.30) scan units = (0, -0.052, +0.258) eye
distances. Its true tracking error is zero, so whatever the method reports on it is the
method's own floor. Functional test `control/try3d` (03:10, 8 s, opened its last screen: the
glasses sit on the face, far temple hidden behind the head).

Pass limits, written 03:24 before its runs:

| Control | Known value | Pass limit |
|---|---|---|
| V13 3D glasses, lag 0 | k = 0; lens points (0, -0.052, +0.258) eye distances | k within ±0.5 frame; each fitted lens point within ±0.03 eye distances of the true one in each axis |
| V13b 3D glasses, lag 3 | k = 3 | k within 3 ±0.5 |
| V13 floor | - | no limit: the tracking error per segment on V13 is reported as the method's own floor, and product numbers are read against it |

All product runs and all controls are analysed again with the final scripts before the
numbers are written up (one version for everything).

## 6. Fittingbox start-up, head held still (runs 03:32 to 04:00, all PROVISIONAL)

Video `head-still-front` (the head facing the camera the whole time), fresh Chrome profile
each run (nothing cached), no reference strip. Table made by `make_tables.py` from each
run's `summary.json`. "Gap before" = time since the screen recorded before the first
glasses screen: the recording sends a screen when the page redraws, so the glasses most
likely appeared at the time given and at most that much earlier. "Page open to click"
includes my driver's own wait (4 s after the load event, then until "I agree" is found).
The glasses-lag column has no meaning for a still head. Three repeats only at 1x; one run
for every other condition.

| Run | Label (machine CPU median %) | Video | CPU | Network | Page open to load event s | Page open to click s | Click to camera s | Click to glasses s (gap before) | Bytes to glasses (MB) | Bytes before click (MB) | Shown frames/s (median interval) | Plain count/s | Picture delay frames (ms) | Glasses lag frames (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| start-still-1 | PROVISIONAL (73) | still-front | 1x | - | 0.70 | 5.25 | 1.15 | 4.10 (0.650) | 14.82 | 13.61 | 10.0 | 10.3 | - (-) | n/a (head still) |
| start-still-2 | PROVISIONAL (82) | still-front | 1x | - | 0.81 | 10.70 | 2.90 | 6.29 (0.849) | 14.87 | 12.46 | 14.9 | 13.5 | - (-) | n/a (head still) |
| start-still-3 | PROVISIONAL (75) | still-front | 1x | - | 0.37 | 5.08 | 2.00 | 5.43 (0.750) | 14.61 | 13.68 | 14.9 | 13.8 | - (-) | n/a (head still) |
| start-still-cpu4 | PROVISIONAL (57) | still-front | 4x | - | 0.96 | 17.39 | 8.95 | 12.93 (1.066) | 14.87 | 12.51 | 14.9 | 12.1 | - (-) | n/a (head still) |
| start-still-cpu6 | PROVISIONAL (67) | still-front | 6x | - | 1.14 | 33.55 | 15.44 | 32.35 (6.533) | 14.87 | 14.19 | 7.5 | 2.5 | - (-) | n/a (head still) |
| start-still-fast4g | PROVISIONAL (61) | still-front | 1x | Fast 4G | 0.81 | 18.19 | 1.61 | 5.69 (0.466) | 14.87 | 12.48 | 15.2 | 15.7 | - (-) | n/a (head still) |
| start-still-slow4g | PROVISIONAL (40) | still-front | 1x | Slow 4G | 2.54 | 82.92 | 0.82 | 14.55 (0.016) | 14.87 | 12.45 | 15.2 | 16.6 | - (-) | n/a (head still) |
| start-still-3g | PROVISIONAL (31) | still-front | 1x | 3G | 8.66 | 268.57 | 0.73 | 51.51 (0.150) | 14.87 | 12.45 | 20.0 | 16.7 | - (-) | n/a (head still) |

Read from the table (PROVISIONAL, r5's Chrome running, machine CPU median 31% to 82%):

- From "I agree" to glasses with a still, frontal head: 4.10, 6.29 and 5.43 s in three runs
  (the camera picture shows after 1.2 to 2.9 s; then the face search). Fittingbox claims
  "under 400 milliseconds" (its claim, not checked by anyone found): that cannot be its
  start-up; it may mean something else (per-frame delay is in section 7).
- About 12.5 MB is already downloaded before "I agree" (the engine `FBxLive.wasm` 3.2 MB,
  `FBxLive.data` 1.7 MB, and the demo page's own colour-swatch pictures, two of them about
  2 MB each as SVG); 14.6 to 14.9 MB by the first glasses.
- Chrome's CPU slowdown: 4x -> 12.9 s, 6x -> 32.4 s from the click (and my click came 17 s and
  34 s after the page opened, the button being found that late). One run each. At 6x the screen
  recorded before the first glasses screen was 6.5 s earlier (the page hardly redrew): the
  glasses appeared somewhere in those 6.5 s, most likely at the end.
- Slow networks (Chrome's figures, section 1): Fast 4G 5.7 s from the click (18 s page open
  to click), Slow 4G 14.6 s (83 s page open to click), 3G 51.5 s (269 s page open to click).
  So on Slow 4G a shopper who clicks "I agree" as soon as it shows waits about 1.5 minutes
  in all; on 3G about 5 minutes. One run each. These totals include about 4 MB of the demo
  page's own colour-swatch pictures (two SVG files of about 2 MB each), which a shop page
  using Fittingbox would not necessarily carry.

## 7. 3D controls: results, one FAILED, and the change it caused (04:05 to 04:16)

Runs 04:05 to 04:11 (`results/rig/measure/control/v13-3d-lag0`, `v13b-3d-lag3`, `v14-aff2`;
PROVISIONAL, r5 running). Judged 04:14 by `check_controls.py`:

| Check | Result | Measured | Limit |
|---|---|---|---|
| V13 3D glasses lag 0 | PASS | k = 0.0 | 0 ±0.5 |
| V13 3D lens points | PASS | right (-0.001, -0.050, 0.250), left (0.001, -0.049, 0.250) eye distances; true (0, -0.052, 0.258); worst axis 0.008 | ±0.03 |
| V13b 3D glasses lag 3 | **FAIL** | k = 2.25 | 3 ±0.5 |

The method's own floor with real 3D glasses (V13, tracking error RMS / 95th percentile):
still 0.05/0.07 px, turn 0.12/0.20, nod 0.21/0.42, tilt 0.08/0.13, near-far 0.10/0.16,
shake 0.12/0.22 px (all under 0.7% of S). So product tracking errors of 1 px and more are
the product's, not the method's.

Why V13b failed: fitted on each smooth segment alone, k was 3.0 in turn, nod, tilt and
near-far; the fast shake pulled the overall fit to 2.25. In the shake, glasses 3 frames late
are turned up to about 40 degrees away from the head shown, and the control (like a real
product) hides their far lens with its own, equally late, head; the near/far rule (section 5)
then picks cut lens openings. The failure stays on record.

Change (04:15, `analyze_run.py`, `FIT_EXCLUDE`): the lag and the head-fixed lens points are
fitted on the still, turn, nod, tilt and near-far segments; the shake is scored with that fit
(its errors and missing share are reported) but not used to make it. All controls and all
Fittingbox runs are being analysed again with this version (started 04:16), and the lag
controls V2, V3, V13, V13b judged again.

V14 (information, no limit): every process of the control's Chrome held to two logical CPUs
(10 and 11). The control's own timing loops were not slower (main thread 0.82x, worker
0.96x of the V2 baseline) and it still showed 30 frames a second: two of this laptop's CPUs
are enough for the control page, so this stand-in is mild for light pages. Its effect on
Fittingbox is in the Fittingbox results.

**All controls judged again at 04:22 with the final scripts** (re-analysis 04:16 to 04:20;
verdict in `results/rig/measure/control/check_controls-0422.txt`): **17 of 18 passed.**
V13b now k = 3.0 (PASS); V2 0.0, V3 4.0, V13 0.0 unchanged; the only failure is still the
V10 4x overshoot (5.3x). 3D floor after the change, tracking error RMS / 95th percentile:
still 0.05/0.06, turn 0.13/0.22, nod 0.21/0.41, tilt 0.08/0.13, near-far 0.10/0.16, shake
0.13/0.22 px. This is the version used for every product number below.

r5 finished at 04:20 and r7 at 03:41 (lead's message); from the end of my re-analysis on,
my runs are made alone and labelled MEASURED when the run's own record shows no other
agent's Chrome or heavy job.

## 8. Fittingbox: final numbers, made alone (runs 04:31 to 04:58, MEASURED)

r5 and r7 had finished; each run's record shows no other agent's Chrome and no heavy-job
flag. The machine CPU median during the runs (23% to 52%) is this Chrome and my driver.
Fresh profile every run. Tables made by `make_tables.py` from the runs' `summary.json`
(analysis version of 04:15, mapping fallback of 05:00). How runs were chosen: three repeats
at front light, one run for every other condition; nothing left out except as said below.

**Start-up, head held still** (`head-still-front`, no reference strip):

| Run | Label (machine CPU median %) | Video | CPU | Network | Page open to load event s | Page open to click s | Click to camera s | Click to glasses s (gap before) | Bytes to glasses (MB) | Bytes before click (MB) | Shown frames/s (median interval) | Plain count/s | Picture delay frames (ms) | Glasses lag frames (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A-start-still-1 | MEASURED (42) | still-front | 1x | - | 0.32 | 5.61 | 0.96 | 3.84 (0.483) | 14.87 | 14.19 | 15.2 | 16.8 | - (-) | n/a (head still) |
| A-start-still-2 | MEASURED (40) | still-front | 1x | - | 0.44 | 4.55 | 0.82 | 3.42 (0.449) | 14.87 | 14.20 | 15.2 | 17.9 | - (-) | n/a (head still) |
| A-start-still-3 | MEASURED (49) | still-front | 1x | - | 0.46 | 4.66 | 2.41 | 4.91 (0.400) | 14.87 | 12.46 | 15.2 | 17.2 | - (-) | n/a (head still) |
| A-start-still-cpu4 | MEASURED (30) | still-front | 4x | - | 0.59 | 9.53 | 4.79 | 7.86 (0.550) | 14.87 | 12.46 | 14.9 | 14.1 | - (-) | n/a (head still) |
| A-start-still-cpu6 | MEASURED (26) | still-front | 6x | - | 0.56 | 13.89 | 7.48 | 10.81 (0.634) | 14.87 | 12.46 | 11.9 | 10.3 | - (-) | n/a (head still) |
| A-start-still-fast4g | MEASURED (39) | still-front | 1x | Fast 4G | 1.08 | 17.40 | 0.98 | 4.90 (0.383) | 14.87 | 12.46 | 15.2 | 17.4 | - (-) | n/a (head still) |
| A-start-still-slow4g | MEASURED (23) | still-front | 1x | Slow 4G | 2.66 | 79.98 | 0.77 | 14.71 (0.133) | 14.87 | 12.45 | 20.0 | 21.3 | - (-) | n/a (head still) |

**Motion runs** (`head-v1-*`, reference strip on). "Click to glasses" here is with the head
moving (it turns from 3 s), so it is not the start-up figure; use the table above for that.
"Picture delay" = frames the product's camera picture is behind a plain video element of the
same camera, read in the same screen. "Glasses lag" = frames the glasses trail the face shown,
**fitted on the smooth motions only (still, turn, nod, tilt, near-far); the fast shake is not
used for it and is reported separately below**. A-dim has no numbers yet: SIFT found too few
features in the dim room to place the camera picture on the screen; the fallback (the mapping
of another run of the same page) was added at 05:00 and A-dim is analysed again after the
product runs (section 8b).

| Run | Label (machine CPU median %) | Video | CPU | Network | Page open to load event s | Page open to click s | Click to camera s | Click to glasses s (gap before) | Bytes to glasses (MB) | Bytes before click (MB) | Shown frames/s (median interval) | Plain count/s | Picture delay frames (ms) | Glasses lag frames (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A-front-1 | MEASURED (44) | v1-front | 1x | - | 0.47 | 5.46 | 1.36 | 4.26 (0.417) | 14.87 | 12.46 | 14.9 | 14.3 | 2.33 (78) | 0.00 (0) |
| A-front-2 | MEASURED (52) | v1-front | 1x | - | 0.44 | 5.31 | 1.10 | 3.88 (0.549) | 14.87 | 14.19 | 15.2 | 14.9 | 2.42 (81) | 0.00 (0) |
| A-front-3 | MEASURED (44) | v1-front | 1x | - | 0.43 | 4.84 | 2.65 | 5.26 (0.050) | 14.87 | 12.43 | 15.2 | 15.3 | 2.15 (72) | 0.12 (4) |
| A-dim | MEASURED (43) | v1-dim | 1x | - | 0.47 | 4.87 | 1.18 | 3.80 (0.500) | 14.87 | 14.19 | 14.9 | 14.4 | 2.23 (74) | -0.12 (-4) |
| A-side | MEASURED (51) | v1-side | 1x | - | 0.42 | 4.97 | 1.45 | 8.66 (0.016) | 17.82 | 12.46 | 15.2 | 14.9 | 2.17 (72) | 0.12 (4) |
| A-back | MEASURED (43) | v1-back | 1x | - | 0.36 | 5.09 | 1.35 | 3.81 (0.416) | 14.87 | 12.46 | 14.9 | 15.2 | 2.11 (70) | 0.12 (4) |
| A-cpu4 | MEASURED (34) | v1-front | 4x | - | 0.67 | 10.53 | 4.40 | 7.30 (0.500) | 14.87 | 12.46 | 10.0 | 9.6 | 5.91 (197) | 0.00 (0) |
| A-cpu6 | MEASURED (30) | v1-front | 6x | - | 0.58 | 11.15 | 6.22 | 12.74 (0.016) | 14.87 | 14.19 | 7.5 | 7.2 | 8.76 (292) | 1.12 (38) |
| A-aff2 | MEASURED (29) | v1-front | 1x | - / CPUs 0xC00 | 0.56 | 7.97 | 2.50 | 5.33 (0.600) | 14.87 | 12.46 | 12.1 | 11.8 | 2.49 (83) | 0.00 (0) |

Tracking error = what the head-fixed fit cannot explain, RMS / 95th percentile, in source px (640x480 camera picture) and % of S; lens-eye = mean distance lens centre to eye centre (px, % of S).

| Run | still | turn | nod | tilt | nearfar | shake | still2 |
|---|---|---|---|---|---|---|---|
| A-front-1 | 0.3/0.3 px (0.4/0.4%); lens-eye 13.0 px (19%); n=141 | 2.2/3.5 px (3.5/5.9%); lens-eye 9.6 px (15%); n=491 | 1.4/2.4 px (2.0/3.6%); lens-eye 13.6 px (20%); n=273 | 0.3/0.5 px (0.5/0.7%); lens-eye 13.1 px (19%); n=246 | 0.3/0.6 px (0.6/1.1%); lens-eye 13.6 px (19%); n=281 | 27.5/59.8 px (40.4/85.7%); lens-eye 23.9 px (35%); n=62 | 0.2/0.3 px (0.2/0.4%); lens-eye 13.1 px (19%); n=102 |
| A-front-2 | 0.3/0.3 px (0.4/0.5%); lens-eye 11.0 px (16%); n=140 | 1.5/2.4 px (2.4/3.9%); lens-eye 8.4 px (13%); n=566 | 1.0/1.6 px (1.4/2.2%); lens-eye 11.4 px (16%); n=260 | 0.3/0.5 px (0.4/0.7%); lens-eye 10.9 px (16%); n=241 | 0.3/0.5 px (0.5/0.7%); lens-eye 11.1 px (16%); n=246 | 19.3/67.2 px (27.6/96.0%); lens-eye 15.4 px (23%); n=38 | 0.2/0.2 px (0.2/0.3%); lens-eye 11.0 px (16%); n=91 |
| A-front-3 | 0.3/0.4 px (0.5/0.6%); lens-eye 9.2 px (13%); n=138 | 1.3/1.9 px (2.0/3.0%); lens-eye 8.2 px (13%); n=488 | 0.8/1.2 px (1.1/1.7%); lens-eye 9.9 px (14%); n=261 | 0.3/0.5 px (0.4/0.7%); lens-eye 9.0 px (13%); n=274 | 0.4/0.6 px (0.5/0.8%); lens-eye 9.3 px (13%); n=279 | 10.7/22.0 px (16.0/33.4%); lens-eye 13.2 px (20%); n=27 | 0.2/0.3 px (0.3/0.5%); lens-eye 9.2 px (13%); n=99 |
| A-dim | 4.1/4.5 px (5.8/6.4%); lens-eye 5.5 px (8%); n=150 | 7.4/20.6 px (11.0/29.9%); lens-eye 7.1 px (11%); n=488 | 2.4/3.6 px (3.5/5.4%); lens-eye 11.7 px (17%); n=238 | 1.2/1.5 px (1.7/2.1%); lens-eye 10.4 px (15%); n=261 | 1.2/2.0 px (1.6/2.1%); lens-eye 10.6 px (15%); n=265 | 20.9/27.0 px (30.3/38.9%); lens-eye 18.9 px (28%); n=18 | 3.8/4.3 px (5.4/6.2%); lens-eye 6.2 px (9%); n=38 |
| A-side | 0.2/0.4 px (0.4/0.5%); lens-eye 6.4 px (9%); n=136 | 6.4/15.9 px (10.7/27.8%); lens-eye 14.0 px (23%); n=207 | 0.9/1.2 px (1.3/1.8%); lens-eye 7.7 px (11%); n=260 | 1.0/1.8 px (1.4/2.6%); lens-eye 6.4 px (9%); n=176 | 0.3/0.6 px (0.5/0.9%); lens-eye 6.3 px (9%); n=160 | 37.9/48.2 px (57.1/74.2%); lens-eye 31.9 px (48%); n=12 | 0.2/0.3 px (0.3/0.4%); lens-eye 6.4 px (9%); n=87 |
| A-back | 0.6/0.8 px (0.9/1.2%); lens-eye 9.1 px (13%); n=155 | 3.8/5.2 px (5.9/7.6%); lens-eye 7.8 px (12%); n=523 | 1.2/1.9 px (1.8/2.9%); lens-eye 10.4 px (15%); n=258 | 0.5/0.8 px (0.7/1.1%); lens-eye 9.2 px (13%); n=273 | 0.5/0.9 px (0.8/1.4%); lens-eye 9.6 px (13%); n=195 | 7.8/12.1 px (11.3/17.5%); lens-eye 9.3 px (13%); n=12 | 0.5/0.7 px (0.8/1.0%); lens-eye 9.1 px (13%); n=34 |
| A-cpu4 | 0.2/0.3 px (0.3/0.4%); lens-eye 11.5 px (16%); n=117 | 2.8/6.1 px (4.5/10.3%); lens-eye 8.8 px (14%); n=525 | 1.1/1.7 px (1.6/2.4%); lens-eye 12.0 px (17%); n=449 | 0.4/0.7 px (0.6/0.9%); lens-eye 11.4 px (16%); n=390 | 0.4/0.6 px (0.6/1.0%); lens-eye 11.8 px (16%); n=230 | 2.9/3.1 px (4.4/4.7%); lens-eye 9.7 px (14%); n=8 | 0.1/0.2 px (0.2/0.3%); lens-eye 11.5 px (16%); n=71 |
| A-cpu6 | 0.3/0.3 px (0.4/0.5%); lens-eye 13.2 px (19%); n=102 | 12.6/37.1 px (20.1/59.4%); lens-eye 13.1 px (20%); n=372 | 1.9/2.5 px (2.8/3.6%); lens-eye 12.8 px (18%); n=423 | 0.6/0.9 px (0.8/1.2%); lens-eye 13.1 px (19%); n=327 | 0.6/1.0 px (0.9/1.3%); lens-eye 13.6 px (19%); n=218 | - | 0.3/0.4 px (0.5/0.6%); lens-eye 13.3 px (19%); n=76 |
| A-aff2 | 1.1/2.0 px (1.5/2.9%); lens-eye 12.8 px (18%); n=105 | 1.8/2.9 px (2.9/4.7%); lens-eye 9.3 px (14%); n=421 | 1.0/1.4 px (1.4/2.1%); lens-eye 13.2 px (19%); n=317 | 0.3/0.5 px (0.5/0.7%); lens-eye 12.7 px (18%); n=140 | 0.3/0.6 px (0.5/1.0%); lens-eye 13.0 px (18%); n=241 | 23.3/37.6 px (35.9/58.4%); lens-eye 23.0 px (35%); n=40 | 0.5/0.3 px (0.6/0.5%); lens-eye 12.7 px (18%); n=103 |

Glasses not shown (no lens opening found) / both lenses found, share of screens where the product's picture was read, after the first glasses:

| Run | still | turn | nod | tilt | nearfar | shake | still2 | off (fit > 15% S) |
|---|---|---|---|---|---|---|---|---|
| A-front-1 | 0% / 100% (n=141) | 0% / 100% (n=491) | 0% / 100% (n=273) | 0% / 100% (n=246) | 0% / 100% (n=281) | 67% / 29% (n=190) | 5% / 95% (n=107) | 1.7% |
| A-front-2 | 0% / 100% (n=140) | 0% / 100% (n=566) | 0% / 100% (n=260) | 0% / 100% (n=241) | 0% / 100% (n=246) | 77% / 22% (n=163) | 8% / 92% (n=99) | 0.3% |
| A-front-3 | 0% / 100% (n=138) | 0% / 100% (n=488) | 0% / 100% (n=261) | 0% / 100% (n=274) | 0% / 100% (n=279) | 83% / 17% (n=158) | 7% / 93% (n=107) | 0.5% |
| A-dim | 0% / 100% (n=150) | 0% / 45% (n=488) | 0% / 100% (n=238) | 0% / 100% (n=261) | 0% / 100% (n=265) | 88% / 11% (n=148) | 58% / 42% (n=90) | 3.8% |
| A-side | 0% / 0% (n=136) | 25% / 20% (n=399) | 0% / 0% (n=260) | 0% / 0% (n=176) | 0% / 0% (n=160) | 93% / 0% (n=170) | 5% / 0% (n=92) | 4.0% |
| A-back | 0% / 100% (n=155) | 0% / 100% (n=523) | 0% / 100% (n=258) | 0% / 100% (n=273) | 0% / 100% (n=195) | 93% / 7% (n=166) | 60% / 40% (n=86) | 0.8% |
| A-cpu4 | 0% / 100% (n=117) | 0% / 100% (n=525) | 0% / 100% (n=449) | 0% / 100% (n=390) | 0% / 100% (n=230) | 95% / 5% (n=164) | 3% / 97% (n=73) | 0.2% |
| A-cpu6 | 0% / 100% (n=102) | 15% / 74% (n=453) | 0% / 100% (n=423) | 0% / 100% (n=327) | 0% / 100% (n=218) | 100% / 0% (n=166) | 18% / 82% (n=93) | 3.7% |
| A-aff2 | 0% / 100% (n=105) | 0% / 100% (n=421) | 0% / 100% (n=317) | 0% / 100% (n=140) | 0% / 100% (n=241) | 78% / 22% (n=186) | 9% / 91% (n=113) | 1.5% |

Not shown, by head angle (|yaw|, |pitch|, |roll| in degrees; frames from all segments):

| Run | yaw 0-10 | yaw 10-25 | yaw 25-35 | yaw 35-46 | pitch 10-20 | pitch 20-26 | roll 10-21 |
|---|---|---|---|---|---|---|---|
| A-front-1 | 3% (n=1157) | 23% (n=172) | 32% (n=195) | 0% (n=205) | 0% (n=94) | 0% (n=115) | 0% (n=174) |
| A-front-2 | 3% (n=1090) | 24% (n=213) | 26% (n=167) | 0% (n=245) | 0% (n=88) | 0% (n=102) | 0% (n=152) |
| A-front-3 | 3% (n=1153) | 30% (n=194) | 31% (n=163) | 0% (n=195) | 0% (n=93) | 0% (n=101) | 0% (n=190) |
| A-dim | 8% (n=1096) | 33% (n=165) | 25% (n=165) | 0% (n=214) | 0% (n=70) | 0% (n=108) | 0% (n=182) |
| A-side | 4% (n=903) | 46% (n=140) | 45% (n=150) | 44% (n=200) | 0% (n=86) | 0% (n=116) | 0% (n=111) |
| A-back | 8% (n=1058) | 32% (n=176) | 37% (n=178) | 0% (n=244) | 0% (n=82) | 0% (n=115) | 0% (n=180) |
| A-cpu4 | 3% (n=1370) | 35% (n=195) | 37% (n=139) | 0% (n=244) | 0% (n=152) | 0% (n=178) | 0% (n=256) |
| A-cpu6 | 4% (n=1239) | 45% (n=198) | 50% (n=189) | 12% (n=156) | 0% (n=150) | 0% (n=175) | 0% (n=216) |
| A-aff2 | 4% (n=1022) | 28% (n=166) | 36% (n=182) | 0% (n=153) | 0% (n=94) | 0% (n=146) | 0% (n=94) |

Loss episodes (`episodes.py`: stretches with the picture read but no glasses, after the
first glasses): A-front-1 5 episodes, 2.88 s in all, all in the shake or just after; A-front-2
4, 3.30 s, all in the shake; A-front-3 2, 3.42 s (one of 2.88 s from the shake into the still
part); A-side 5, 9.08 s: 2.92 s in the turn (camera frames 118 to 203, head 28 to 45 degrees
toward the dark side; checked by eye on screen 433: no glasses drawn) plus the shake;
A-back 3, 4.98 s, shake; A-cpu4 1, 3.87 s, shake; A-cpu6 2, 5.82 s (1.52 s in the turn, rest
shake); A-aff2 4, 3.85 s, shake.

### What the Fittingbox numbers say (MEASURED unless marked)

- **Start-up** (still head, from "I agree"): 3.84, 3.42, 4.91 s (median 3.84 s); the camera
  picture shows after 0.8 to 2.4 s. Bytes by the first glasses: 14.87 MB, of which 12.5 to
  14.2 MB load before "I agree" is even clicked. With Chrome's CPU slowdown 4x: 7.86 s; 6x:
  10.81 s. Fast 4G: 4.90 s after the click, but the click itself (button found) came 17.4 s
  after the page opened; Slow 4G: 14.71 s after a click at 80.0 s, so about 95 s from opening
  the page. 3G only PROVISIONAL (section 6): 51.5 s after a click at 269 s.
- **Shown frame rate**: 15.0 a second in all three front runs (median interval 66.7 ms: every
  second camera frame), 10.0 at CPU 4x, 7.5 at 6x, 12.0 with Chrome held to two CPUs. The
  PROVISIONAL runs with r5's Chrome also running gave 12.0.
- **Delay of the camera picture**: 2.15 to 2.42 frames (72 to 81 ms) behind a plain video
  element of the same camera; Chrome's own capture-to-display estimate for that plain video
  element was 31 to 32 ms. So the shown picture is about 100 to 115 ms after capture at 1x.
  At CPU 4x: 5.9 frames (197 ms) behind the plain element, 6x: 8.8 frames (292 ms). In those
  two runs the plain element's own estimate also rose (43 and 71 ms), because it sits in the
  same slowed page, so these two delays are, if anything, understated.
- **Glasses lag** (smooth motions only, shake excluded): 0.0, 0.0, 0.12 frames at front
  light; 0.62 side, 0.12 back, 0.0 at 4x, 1.12 at 6x, 0.0 two CPUs. Fittingbox draws the
  glasses for the same frame it shows: it holds the picture back (the delay above) instead of
  letting the glasses trail. Total from camera to glasses on screen at 1x: about 100 to 115 ms.
- **What "under 400 milliseconds" could mean**, and what tests it: (a) the delay from camera
  to glasses on screen: tested by the delay + lag numbers above, about 0.1 s at 1x and about
  0.3 s at CPU 6x, so on this laptop it holds for that meaning; (b) the time to first glasses:
  tested by the start-up runs, 3.4 to 4.9 s, so it does not hold for that meaning; (c) the
  time to put on a different frame, or the time per frame of its face tracker: NOT measured.
  Fittingbox's page does not say which meaning it has (its claim, as quoted in the brief).
- **Placement while tracking** (tracking error, RMS, source pixels of the 640x480 camera
  picture; the method's own floor with 3D glasses is 0.05 to 0.21 px, section 7): still 0.3,
  tilt 0.3, near-far 0.3 to 0.4, nod 0.8 to 1.4 (1.1 to 2.0% of S), turn 1.3 to 2.2 px (2.0 to
  3.5% of S; 95th percentile up to 5.9% of S). So it slips mostly when the head turns and nods.
  With the face size of these videos (eye distance 70 px at rest), 1 px is about 0.9 mm on a
  face with a 63 mm eye distance (JUDGEMENT: an adult average, not measured here).
- **Where it puts the lenses**: lens centres 9.2 to 13.0 px (13% to 19% of S) from the eye
  centres in the still part, mostly below and outside them; and this changes from run to run
  (13.0, 11.0, 9.2 px in the three front runs): its first fit of the face differs per session.
  What changes is the frame's SIZE: the checker measured the lens spacing in the three runs as
  92.8, 88.1 and 83.6 px against the head's 70 px eye distance; my head-fixed fit gives 91.0,
  86.4 and 81.5 px (1.300, 1.234, 1.164 eye distances; the two differ in method, the pattern
  is the same): the same head got glasses about 10% wider in one session than in another.
- **Fast shake (2 shakes a second, 30 degrees)**: glasses missing in 67%, 77%, 83% of the
  shake screens; when shown there, tracking error RMS 10.7 to 27.5 px (16% to 40% of S): off the
  eyes. Lost 2.9 to 3.4 s each time, back only after the head was still. Same in every
  condition.
- **Light**: back light no worse than front in the smooth motions; side light loses the
  glasses for 2.9 s when the head turns toward the dark side, and the turn tracking error is
  9.4 px RMS (14.8% of S). Dim: pending (section 8b).
- **Weak machine**: at CPU 6x the turn tracking error is 12.6 px RMS (20% of S) with 15% of
  turn screens missing glasses; at 4x 2.8 px. Two CPUs: about like 1x (1.8 px in the turn).
- **Method limits seen here**: in side light my finder sees only the lens on the lit side
  (the rim over the deep shadow does not stand out), so the side-light placement figures come
  from one lens; the counts of "both lenses found" in side light are my finder's limit, not
  Fittingbox's (looked at in `results/rig/measure/fittingbox/A-side/sheet.png`).

## 8b. Fittingbox dim light (A-dim, analysed again 05:17 with the mapping fallback)

MEASURED, one run: shown 15.0 frames a second; picture delay 2.23 frames (74 ms); glasses lag
-0.12 frames (smooth motions only); click to glasses 3.80 s with the head moving. Dim light
did not hurt Fittingbox in this run more than front light. (The mapping came from another
run of the same page, accepted because the frame code read through it.)

## 9. Other products, made alone (runs 04:59 to 05:46, MEASURED, one run each)

One motion run per product (front light, reference strip, 45 s, fresh profile), in the lead's
order of priority. Not run for them: still-head start-up, other lights, CPU and network
conditions (usage). Steps per product are in `scripts/rig/measure/make_product_configs.js`
(from r5's and r7's notes). Table by `product_table.py`; Fittingbox's three final front runs
on top for comparison. "Click to glasses" is with the head moving; for ShopAR and WebAR.rocks
(no start button, camera on page load) it counts from opening the page.

| Product (run) | Label | Click to camera s | Click to glasses s (head moving) | MB to glasses (before click) | Shown frames/s | Picture delay frames (ms) | Plain video capture-to-display ms | Glasses lag frames, smooth motions | Tracking error RMS turn / nod px (% of S) | Lens-eye still px (% of S) | Shake: glasses missing | Glasses missing s after first glasses |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fittingbox (A-front-1) | MEASURED | 1.36 | 4.26 | 14.87 (12.46) | 14.9 | 2.33 (78) | 30.6 | 0.00 | 2.2 (3.5%) / 1.4 (2.0%) | 13.0 (19%) | 67% of 190 | 2.9 |
| fittingbox (A-front-2) | MEASURED | 1.10 | 3.88 | 14.87 (14.19) | 15.2 | 2.42 (81) | 31.1 | 0.00 | 1.5 (2.4%) / 1.0 (1.4%) | 11.0 (16%) | 77% of 163 | 3.3 |
| fittingbox (A-front-3) | MEASURED | 2.65 | 5.26 | 14.87 (12.43) | 15.2 | 2.15 (72) | 32.1 | 0.12 | 1.3 (2.0%) / 0.8 (1.1%) | 9.2 (13%) | 83% of 158 | 3.4 |
| auglio (A-front-1) | MEASURED | 1.76 | 7.93 | 20.21 (16.90) | 30.3 | 1.73 (58) | 28.1 | 0.25 | 3.0 (4.9%) / 6.2 (8.9%) | 7.6 (11%) | 0% of 209 | 0.8 |
| shopar (A-front-1) | MEASURED | 6.12 | 6.12 | 6.60 (-) | 30.3 | 1.22 (41) | 30.0 | 0.12 | 2.8 (4.4%) / 17.3 (25.9%) | 6.8 (10%) | 0% of 172 | 1.2 |
| jeeliz (A-front-1) | MEASURED | 2.44 | 2.85 | 7.17 (6.76) | 29.4 | 2.19 (73) | 69.8 | 1.38 | 5.5 (8.7%) / 7.1 (10.3%) | 2.5 (4%) | 0% of 111 | 0.0 |
| warbyparker (A-front-1) | MEASURED | 11.15 | 11.15 | 20.70 (17.27) | 29.4 | 1.01 (34) | 16.1 | 0.25 | 2.0 (3.1%) / 1.4 (2.1%) | 8.3 (12%) | 0% of 98 | 0.0 |
| trylive (A-front-1) | MEASURED | 34.58 | 36.03 | 12.93 (3.11) | 30.3 | 0.73 (24) | 21.6 | 0.12 | 1.6 (2.7%) / 1.3 (1.9%) | - | - | 0.0 |
| webarrocks (A-front-1) | MEASURED | 11.55 | - | - (-) | 29.4 | 0.32 (11) | 54.9 | - | - / - | - | not seen by my finder | - |
| virtualtry (A-front-1) | MEASURED | 8.13 | 9.53 | 17.34 (1.43) | 30.3 | 1.44 (48) | 31.4 | 5.38 | 16.6 (25.4%) / 27.5 (39.8%) | 32.1 (46%) | 42% of 209 | 18.1 |

Checked by eye before use (sheets opened: `results/rig/measure/<product>/A-front-1/sheet.png`
for auglio (first analysis), shopar, jeeliz, warbyparker, trylive, virtualtry):

- **VirtualTry: placement, lag, missing and "click to glasses" are NOT valid.** Its default
  frame has a clear lower rim; my finder does not see a clear rim, so it puts "lens centres"
  on the nose (sheet). Its glasses do follow the face in every screen of the sheet, the
  shake included. Valid: camera shown 8.13 s after "Try on", 30 frames a second, picture
  delay 1.44 frames (48 ms).
- **WebAR.rocks**: its default glasses have strongly tinted purple lenses; my finder saw no
  lens opening at all, so only the picture figures are given: camera 11.55 s after opening the
  page, 29.6 frames a second, picture delay 0.32 frames (11 ms). Its page shows only a narrow
  middle part of the picture, so the mapping came from the head itself (fallback added 05:43).
- **TryLive**: in this run a loading circle stayed for 34.6 s after "TRY ON" (screens opened:
  `results/rig/measure/look/trylive-early.png`); r5 saw glasses 1.6 s after "TRY ON" in its run
  (rough). One run cannot say which is usual. Only about 10 s of tracking were recorded after
  that (turn and nod only), so its placement figures rest on few frames.
- **Auglio**: its first "glasses" in the first analysis were its loading spinner (fixed,
  section 4 rules: start-up needs a pair of lens openings; the fit uses only screens from the
  first glasses on). Its default frame is large tinted sunglasses; the lens centres found sit
  in the lenses (sheet).
- **ShopAR**: nod error 17.3 px RMS (26% of S): in the sheet the glasses stay level while the
  head nods (screen of camera frame 463, chin down: lenses above the eyes).
- **Jeeliz**: glasses lag 1.38 frames (46 ms) in the smooth motions; in the shake the
  head-fixed fit leaves 27 px RMS while the plain lens-to-eye distance is only 6 px: its lag
  is not the same in the shake as in the smooth parts (JUDGEMENT from the two numbers). Its
  glasses look faded when the head moves fast (sheet, screens 239 and 911). Chrome's own
  capture-to-display figure for the plain video element was 69.8 ms in this run (about 30 ms
  in the others): its page loads the browser more.
- **Warby Parker**: no failure seen; picture delay 1.01 frames (34 ms), lag 0.25 frames, turn
  2.0 px and nod 1.4 px RMS, glasses kept in the whole shake (shake error 4.0 px RMS). Its
  start is NOT settled: my run read the product's picture first at 11.15 s after "I'm ready"
  (camera and glasses together), but r5 saw glasses 4.5 to 5.4 s after it (r5, front2
  b05/b06). In my run the page asked for the camera 2.9 s before my click and again 5.4 s after;
  from 5 to 11 s the reference strip read in every screen but the product picture did not.
  So either Warby showed no camera picture for about 6 s, or my one mapping per run did not fit
  Warby's layout during its consent/countdown overlay. The screens of that run were deleted, so
  this cannot be looked at. **Check run** `warbyparker/A-check-start` (06:00, MEASURED, screens
  KEPT in `work/measure/warbyparker/A-check-start/frames/` for the checker; sheet of six
  screens `results/rig/measure/look/warby-check-start.png`, opened): after "I'm ready" Warby
  shows a darkened countdown "Look at your camera in... 3, 2, 1" over the camera picture, with
  the glasses ALREADY drawn on the head under it (my sheet: screen at about 1 s; the checker,
  looking at the kept screens: glasses under the overlay at 0.97 s); then a blue flash "Look at
  your camera" (my sheet: 4.5 s; the checker: by 3.72 s); the live view without overlay from 4.79 s. My method reads the
  picture only from 4.79 s (the darkened code does not read). So in this run: glasses drawn by
  about 1 s, live view at 4.79 s, which agrees with r5 (4.5 to 5.4 s). The first run's 11.15 s
  stays unexplained (no screens kept); two runs, 4.79 and 11.15 s: not ranked.

Shake (glasses kept / error when shown, RMS): Auglio 100% kept / 5.9 px; ShopAR 100% / 3.9 px;
Warby Parker 100% / 4.0 px; Jeeliz 100% / see above; Fittingbox 17% to 33% kept / 10.7 to
27.5 px.

**NOT MEASURED** (rows in `docs/research/skipped-and-why.md`): Camweara (my driver clicked the
jewellery card's "Try Live" twice; the eyewear card's button was not reached; no third try,
usage); GlamAR (the click opened a product dialog, not the live view; its default frame is
rimless, which my finder cannot see); Perfect Corp on makeupar.com (the live view opened but in
a panel about 170 px wide at this window size: the frame code is about 2 px a cell there, below
what my decoder reads); KiXR, the Shopify-app stores, Clearly, EyeBuyDirect, TouchTry and the
retailers that reuse a measured engine (reasons in that file).

## 10. Summary, what was not measured, and what it means (written 06:02)

**Method validation**: 17 of 18 control checks passed against limits written before the
runs (sections 2, 5, 7; verdict file `results/rig/measure/control/check_controls-0422.txt`).
Failed and kept on record: V10 (Chrome's "4x" CPU setting slowed the frame 5.3x, so the CPU
conditions are named by Chrome's setting, not exact multiples); on the way, the tool
self-check once (0.506 px, fixed) and V13b (lag 3 read as 2.25, fixed by fitting the lag on the
smooth motions only and re-judged: 3.0). Five method changes were made after looking at real
products (sections 4, 5, 7, 8, 9: brightness correction, near lens only when turned, shake out
of the lag fit, mapping fallbacks, start-up needs a pair of lenses). The controls were judged
again after the first four (last full re-analysis 04:16 to 04:20, verdict 04:22); the later
edits (mapping fallbacks 05:00 and 05:43, start-up pair rule 05:01, fit from the first glasses
on 05:45, no-glasses branch 05:49) were applied to every run only at 06:08 to 06:11, from the
saved per-frame results, because the screen pictures had been deleted (section 11); the
verdict after that is the same, 17 of 18 (`check_controls-0611.txt`). Known blind spots of the glasses finder: clear-rim frames (VirtualTry),
strongly tinted lenses (WebAR.rocks), rimless frames, and the lens on the shadow side in side
light.

**Fittingbox, MEASURED alone** (section 8): start-up with a still head 3.4 to 4.9 s after
"I agree" (14.9 MB downloaded, 12.5 to 14.2 MB of it before the click); shown 15 frames a
second (every second camera frame); camera picture held back 2.2 to 2.4 frames (72 to 81 ms)
behind a plain video element, glasses lag 0 frames (smooth motions only), so about 0.10 to
0.11 s from capture to glasses on screen; tracking error RMS 0.3 px still / 0.8 to 1.4 px nod /
1.3 to 2.2 px turn (2.0 to 3.5% of the face size), against a method floor of 0.05 to 0.21 px;
the fast shake loses the glasses in 67% to 83% of its screens for 2.9 to 3.4 s each time.
Chrome CPU 4x / 6x: start-up 7.9 / 10.8 s, 10 / 7.5 frames a second, picture delay 197 / 292
ms, turn error 2.8 / 12.6 px. Slow 4G: about 95 s from opening the page to glasses.
"Under 400 ms" holds if it means camera-to-glasses delay on this laptop; not if it means
start-up; other meanings not measured.

**Other products, MEASURED alone, one run each** (section 9): every working one shows 30
frames a second on this laptop (Fittingbox 15); picture delay 0.3 to 2.2 frames; glasses lag
0.1 to 0.4 frames (Jeeliz 1.4); Auglio, ShopAR, Jeeliz and Warby Parker keep the glasses in
the fast shake, Fittingbox does not; Fittingbox, Warby Parker and TryLive have the smallest
turn/nod errors (1.3 to 2.2 px turn; TryLive's rest on only about 10 s of tracking, turn and
nod only, after its 34.6 s loading circle), ShopAR does not follow nods (17 px), Auglio and Jeeliz
are in between. Start-up with the head moving ranged from 2.9 s (Jeeliz) to 36 s (TryLive's
one run); Warby Parker 4.8 s or 11.2 s in two runs, not settled.

**Not measured, and why**: Camweara, GlamAR, Perfect Corp (makeupar.com), KiXR, the
Shopify-app stores, Clearly, EyeBuyDirect, TouchTry, retailers reusing a measured engine
(`skipped-and-why.md`); placement for VirtualTry and WebAR.rocks (finder blind spots); other
products under other lights, CPU and network conditions; Fittingbox 3G alone (only
PROVISIONAL, section 6); the delay of a real webcam and of the display itself; anything about
how real the glasses look; phones (all runs are Chrome on this laptop). Variance: three repeats
only for Fittingbox front light and start-up; everything else is one run.

**What it means for building a product better than Fittingbox (JUDGEMENT, from these
numbers):**

1. Fittingbox buys steady placement by showing every second frame and holding the picture
   back about 2 frames so the glasses always match it. Auglio, ShopAR, Warby Parker and TryLive
   show all 30 frames with less delay (0.7 to 1.7 frames); Jeeliz shows 30 frames with about the
   same delay as Fittingbox (2.19 frames). A product that tracks every frame with Fittingbox's accuracy would beat it on
   smoothness and delay at once; on this i7 laptop Auglio, Warby Parker and ShopAR already
   show 30 frames a second, so the hardware allows it.
2. The fast head shake is Fittingbox's clearest failure: glasses gone for about 3 s every
   time, and they come back only when the head is still. Four other products keep them.
   Fast re-acquisition (or not losing the face) is a concrete, testable target: on this rig,
   0% missing in the shake and under 5 px error there.
3. Start-up: 3.4 to 4.9 s and 14.9 MB before glasses, and about 95 s on Slow 4G. A product
   that shows glasses within about 1 s and downloads a few MB (Jeeliz and ShopAR started with
   6.6 to 7.2 MB) would be far better for cheap phones and slow networks. The demo page's two
   colour pictures of about 2 MB each show that page weight, not only the engine, matters.
4. Turn and nod are where every product slips (1 to 17 px); still, tilt and near-far are
   nearly perfect for the good ones. Training effort should go to large turns and nods, and
   to dark-side light (Fittingbox lost the glasses for 2.9 s turning toward the shadow).
5. On a weak CPU (Chrome 6x) Fittingbox falls to 7.5 frames a second, about 0.3 s delay and
   12.6 px turn error. Chrome's CPU slowdown does not reach workers, so a product that runs
   its tracker in a worker would look better here than it is: the test for "any PC" needs a
   real low-end device, not only Chrome's slowdown.
6. This rig can now judge our own product the same way, frame by frame, against the truth:
   that is the main asset of this work.

FINISHED 06:02

## 11. Re-summary of every run with the final scripts (06:07 to 06:13, after the checker's last round)

Why: the controls had last been judged at 04:22, but analysis edits followed (mapping
fallbacks 05:00 and 05:43, `mtools.register` 05:44, start-up pair rule 05:01, fit from the first
glasses on 05:45, no-glasses branch 05:49), and Fittingbox's section-8 numbers came from the
05:17 to 05:29 analysis, before some of them.

What could and could not be redone: the bulk screen pictures had been deleted at 05:59 (rule
18, and they were over the 3 GB limit), so the picture stage (placing the camera picture on
the screen, reading the frame code, finding the glasses) could NOT be run again. Its code had
not changed since 02:47 except the mapping fallbacks, which act only when SIFT fails (used by
A-dim, from another run's mapping at 05:17, and WebAR.rocks, from the head itself at 05:53).
Everything after the picture stage (fits, rates, start-up, missing counts) WAS run again for
all 61 runs from their saved per-frame results `frames.csv` with the final code
(`analyze_run.py PRODUCT RUN --from-csv`, driver `resummarise_all.py`; log
`logs/r6-resummarise-20261211-060757.log`; every changed figure, run by run, in
`results/rig/measure/resummarise-changes-20261211-060757.txt`; old summaries kept as
`summary-before-resummary.json`). All tables in sections 6, 8 and 9 were then replaced by
tables made from the new summaries (`swap_tables.py`, `swap_motion_tables.py`).

Verdict: controls judged again at 06:11 (`results/rig/measure/control/check_controls-0611.txt`):
**17 of 18, unchanged**; same failure (V10 4x, 5.30x).

What changed, and by how much:

- Rate from the median interval: by -0.57 to +0.34 a second (49 runs), e.g. 29.97 -> 30.3
  (V2), 14.99 -> 14.93 (Fittingbox A-front-1). Cause: `frames.csv` keeps timestamps to 1 ms,
  so the median interval reads 33 or 34 ms instead of 33.37 ms. The full-precision values
  in the text of sections 3, 8, 9 and 10 (e.g. "15.0 a second") are the more precise ones; the
  tables now show the 1-ms ones. No conclusion changes.
- Start-up gap ("gap before"): by 1 ms in some runs; plain change counts by 0.01 a second;
  picture delay by 0.001 frames. Same cause.
- No lag, tracking error, lens-to-eye, missing or start-up figure of any run cited in the
  tables or text changed, except: control V10-cpu6 still lens-to-eye 0.14 -> 0.13 px, V7
  still2 0.13 -> 0.14 px, Fittingbox back-1 shake 22.71 -> 22.70 px (PROVISIONAL, not cited).
- Still-head runs: the "glasses lag" moved (e.g. -2.5 -> -4.0); it has no meaning for a still
  head and is shown as "n/a" in the tables.
- PROVISIONAL `fittingbox/side-1` (not cited anywhere): with the pair rule its first glasses
  move from 7.35 s to 37.37 s, because in side light my finder sees one lens only for most
  screens; its missing counts became "none valid". This shows the pair rule's weakness in
  side light; the MEASURED `A-side` run found both lenses at 4.20 s and did not change.
- `control/try1` (the 02:03 debug run with the old crossing temple; not a validation run):
  turn tracking error 2.51 -> 0.11 px with the near-lens rule.

RE-ANALYSED 06:13
