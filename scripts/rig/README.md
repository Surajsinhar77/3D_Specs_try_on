# Test rig: the same head, the same movements, for every live try-on product

Built 2026-12-10/11. Purpose: test every live glasses try-on website with one rendered
head whose exact position is known in every frame, so that each product's glasses can be
measured against the right place, and its lag counted in frames.

Status on 2026-12-11, 00:21:

- **Stage 1 (head videos with ground truth): works.** Four videos, 1,050 frames each.
- **Stage 2 (fake camera in Chrome): works.** The head appears, moves, and its frame number
  reads in every screenshot, as delivered and mirrored.
- **Stage 3 (Fittingbox): NOT done. Stopped at Fittingbox's privacy consent screen.** The
  try-on opens, but it starts only after "I agree" is clicked. My click on "I agree" was
  refused by the assistant tool's permission system (agreeing to a third party's privacy
  terms is the owner's decision). So it is **not known** yet whether Fittingbox's face
  detection accepts the rendered head.
- Stage 4 (measurements): not started, as the brief says.

## The head scan, and its credit

"Infinite, 3D Head Scan by Lee Perry-Smith is licensed under a Creative Commons
Attribution 3.0 Unported License. Based on a work at www.triplegangers.com. Permissions
beyond the scope of this license may be available at http://www.ir-ltd.net/"
(Infinite Realities). Taken from the three.js examples
(`examples/models/gltf/LeePerrySmith/` in github.com/mrdoob/three.js). The licence file was
read in the official repository before the download, and a copy sits beside the model:
`work/downloads/leeperrysmith/LeePerrySmith_License.txt`. Downloads are recorded in
`work/downloads/RECORD.md`.

What the scan is (seen in renders, `results/rig/landmarks/views-1/`): a bust of a bald man
(head, ears, neck, shoulders), **eyes closed**, no hair. 9,279 points, 17,684 triangles.
The colour map has two small red marker dots; renders show they sit just above the inner
corners of the closed eyes, not at the eye centres, so they are not used.

**Real size: not known.** The source states no units. I could not check published adult
head measures (the web search budget of the session was used up), so no size in mm is given
anywhere. The rig does not need one: framing is set by the eye distance in pixels, and the
placement error is meant to be given in pixels and as a share of the eye-to-eye distance.

## What is used from elsewhere on this PC (read only, not copied)

Before any download, C:, D: and E: were searched by name (script `find-existing.ps1`, log
`logs/find-existing-20261210-234616.txt`, 207,894 folders, 104 s): the head scan was not on
the PC; three.js was.

| What | Where | How used |
|---|---|---|
| three.js r160 (`three.module.min.js`), `GLTFLoader.js`, `BufferGeometryUtils.js` | `D:\personal project\NEXA-3\web\gl\vendor\` and `\utils\` | served read only by `server.js` under `/gl/` |
| ffmpeg 7.0.2 (full build, with H.264) | `C:\Users\Lenovo\Documents\windows-retail-app\builds\x64\release\src\ffmpeg.exe` | started by `server.js` to write `.y4m` and `.mp4` |
| Chrome 159 | `C:\Program Files\Google\Chrome\Application\chrome.exe` | visible window, profile and TEMP in `work/chrome-rig/` |
| Node 22.19.0 | `C:\Program Files\nodejs\node.exe` | runs the scripts; built-in fetch and WebSocket drive Chrome |
| Python 3.13 with numpy, opencv | `C:\Python313\python.exe` | checks. numpy and opencv are hidden by `-I` on this PC (tested: `ModuleNotFoundError: No module named 'numpy'`), so the scripts that need them run **without** `-I`; they read only my own renders and the downloaded `.glb`, and are run from my own folder |

Port 8765 is taken on this PC by another program (`watchdog-agent.exe`), so the rig server
uses port 8791; Chrome's debugging ports are 9333 (scripted runs) and 9334 (step-by-step
sessions).

## Stage 1: head videos with ground truth

### What was made

| File (under `results/rig/videos/<name>/`) | What it is |
|---|---|
| `<name>.y4m` | the video for Chrome's fake camera: 640x480, 30 frames a second, 4:2:0, 1,050 frames (35 s), 483,846,358 bytes |
| `<name>.mp4` | the same video in H.264, to watch (not opened by me) |
| `<name>-truth.csv` | ground truth, one row per frame (columns below) |
| `<name>-meta.json` | camera, framing, pose sign conventions, lighting values, code layout, landmark positions, render time |
| `background.png` | the room behind the head for that video, without head, noise or code (for aligning screenshots later) |
| `samples/frame_NNNNN.png` | every 75th frame as rendered (14 per video) |
| `check/frame_NNNNN.png` | the same with the ground-truth points drawn (made by `check_video.py`) |

The four videos, same motion, different light:

| Name | Light |
|---|---|
| `head-v1-front` | even front light, noise 2 grey levels |
| `head-v1-dim` | dim room: front light at 30%, background at 32%, noise 7 grey levels |
| `head-v1-side` | strong light from the subject's right (image left), little fill; half the face in deep shadow when turned |
| `head-v1-back` | bright window behind the head, face lit by weak fill and rim light |

Motion script v1 (the same in all four; times in seconds):

| Segment | Time | Movement |
|---|---|---|
| still | 0 to 3 | facing the camera |
| turn | 3 to 11 | yaw 45 sin(2 pi t/8): to 45 degrees one way, back, 45 the other way, back |
| nod | 11 to 17 | pitch 25 sin(2 pi t/6): chin up 25, down 25 |
| tilt | 17 to 23 | roll 20 sin(2 pi t/6) |
| nearfar | 23 to 29 | nearer, to 0.7 times the distance (eye distance 100 px), then farther, to 1.4 times (50 px) |
| shake | 29 to 33 | yaw 30 sin(2 pi 2t): two shakes a second |
| still2 | 33 to 35 | facing the camera |

Camera and framing: the picture is as a camera delivers it, **not mirrored** (the subject's
right eye is on the image left). Vertical view 50 degrees, focal length 514.7 px, centre
(320, 240). At rest the eye mid-point is at pixel (320, 200) and the eye centres are 70 px
apart. The head turns about a neck point; the shoulders stay still and the neck blends
between, so turning does not swing the shoulders.

Ground-truth columns: `frame, time_s, segment, yaw_deg, pitch_deg, roll_deg, pivot_x/y/z,
eyes_mid_x/y/z` (camera-space positions in scan units), then for each of `eye_r, eye_l,
bridge, ear_r, ear_l`: `_px, _py` (pixel position, (0,0) = top-left corner of the picture)
and `_visible` (1 = not hidden by the head itself, by a ray from the camera), and
`eye_dist_px`. Signs: yaw positive = the subject turns to his own left (nose to the image
right); pitch positive = chin up; roll positive = tilt toward his right shoulder
(counter-clockwise in the picture).

Frame-number code: 11 bits of frame number plus an even-parity bit, written as 8x8-pixel
black and white cells in the order [white, black, bits, the same bits reversed, black,
white]. It reads the same from either end, so a mirrored picture reads the same. Three
copies: a strip at the top centre and a column at the middle of each side edge (a page that
crops the sides keeps the top copy; one that crops top and bottom keeps the side copies).
I moved it from "one corner" (the brief) to these places because try-on pages often crop
the camera picture, and corners go first.

### Landmarks (`results/rig/landmarks/landmarks.json`)

| Point | How it was found | Checked |
|---|---|---|
| eye centres | mid-point of each closed eye's two corners. The corners were **picked by eye** on a gridded front close-up (`jobs/eye-picks.json`), because two scripted tracings of the eye slit (a dark-line filter, then column-by-column tracing) cut the slits short; the third way was picking by eye | the eye mid-point falls on the nose's centre line (x -0.0879 against the nose tip's -0.0878) |
| nose bridge | deepest point of the nose ridge between the tip and the brow, traced by a script along the mesh | drawn on front and three-quarter views |
| ear rest points | **picked by eye** on gridded side close-ups (`jobs/ear-picks.json`): the top of the ear's front attachment, where the free rim fades into the head. A scripted rule (the groove between ear and skull seen from above) gave points away from the ears and was dropped | drawn on front and both three-quarter views (`landmarks/views-3-check/`) |

Two limits of the landmarks:

- The eyes are closed, so the "eye centre" is a point on the closed lid, not a pupil. Seen
  from the front it is the middle of the eye; at a 45-degree turn it lies about 5 px from
  the middle of the visible slit, because the lid bulges forward. A product aims at the
  pupil behind the lid, so at large turns the eye points carry a few pixels of
  uncertainty in meaning.
- Picking by eye: about 5 px (inner eye corners) to 10 to 15 px (outer corners, ears) on
  1,024 px close-ups, which is about 0.01 to 0.02 scan units, or about 0.6 to 1.2 px in the
  640x480 videos at rest (focal length 514.7 px, distance 8.54 units).

### What I checked, and what I saw

- Pass limit set before checking: every frame's code must decode to its own frame number.
  `check_video.py --y4m-every 1` on all four `.y4m` files: 1,050 of 1,050 frames right in
  each, and the 14 samples of each right both as rendered and mirrored (1,064 pictures
  per video, 0 wrong).
- Looked at: 8 check pictures of `head-v1-front` across all motion segments
  (`head-v1-front/sheet-motion.png`): the head turns with shoulders still, nods, tilts,
  comes nearer and farther, and the points move with it; hidden points are drawn as
  circles. Frame 150 (45-degree turn) of all four videos (`videos/sheet-lighting-frame150.png`).
  Frame 0 and frame 150 of the front video at full size, zoomed.
- Not looked at: the other check pictures of the dim, side and back videos (decoded by
  script only), and the `.mp4` previews.
- One change after looking: the side light first left the shadow side well lit, so the fill
  was lowered (0.45 to 0.25) and the key raised (5 to 6) before the final render.
- Render time: 34.5 to 43.1 s per video in a visible Chrome window.

### Known flaws of the videos

- No hair, closed eyes, bare shoulders: a bust, not a person in a room. Whether face
  trackers accept it is stage 3's question, still open.
- The bottom edge of the bust shows at the bottom of the frame, and higher up when the head
  is far (frame 825 in `sheet-motion.png`).
- The camera noise is drawn, not measured from a real webcam.

## Stage 2: fake camera check

`fake-camera-check.js head-v1-front 12 500` started Chrome (visible, not headless) with
`--use-fake-device-for-media-stream --use-fake-ui-for-media-stream
--use-file-for-fake-video-capture=<head-v1-front.y4m>`, a profile and TEMP inside
`work/chrome-rig/`, `--remote-debugging-port=9333` and `--force-device-scale-factor=1`;
opened `web/camera.html`, which shows the camera as delivered and mirrored; and took 12
screenshots 0.5 s apart through the DevTools protocol (`results/rig/fake-camera/head-v1-front/`).

Results (`check_screens.py`, numbers from `shots.json` and the decoded codes):

- Chrome gave the page 640x480 at 30 frames a second (`resizeMode: none`); the first frame
  reached the page 223 ms after the page asked for the camera.
- 12 of 12 screenshots: the frame number read in all three code copies, in both the
  delivered and the mirrored box, and both boxes showed the same frame.
- The frames read rose from 13 to 259 over 8.20 s: 30.0 frames a second. The fake camera
  starts the file at frame 0 when the camera opens. That it loops at the end (35 s) is
  Chrome's known behaviour but was **not tested** here (the run lasted 9 s).
- Looked at: `check_shot_06.png` (frame 150, the 45-degree turn): the ground-truth points
  land on the eyes, bridge and ear in both boxes. The other 11 were checked by script only.
- The fake camera's device label is the file's full path; a page can read it.

## Stage 3: Fittingbox: DONE 2026-12-11, 01:49. It accepts the rendered head

Owner's word, 2026-12-11: "yes man click on agree i told you do everything next time don't
ask". So "I agree" / "Accept" on try-on privacy notices is clicked without asking, with only
the rendered head as the camera.

Run by the lead (Claude), `session.js`, camera `head-v1-front`, screenshots in
`results/rig/fittingbox/run1/`:

1. Opened the demo frame's own address directly,
   `https://vto-demo-native-frame-carousel.fittingbox.com/` (load event 138 ms), instead of
   the iframe inside fittingbox.com: inside it, the try-on itself is a further iframe from
   `vto-advanced.fittingbox.com`.
2. Clicked "I agree" at 01:49:07.
3. Screenshot at 01:49:14: the try-on is running. A green box is drawn round the face and
   "Pantos" glasses sit on the rendered head during a turn (`04_after_agree.png`). At
   01:50:38 the head is tilted and the glasses tilt with it (`05_later.png`).

So Fittingbox's face detection accepts the rendered bust (closed eyes, no hair). Looked at:
both pictures. Not yet measured: anything (lag, placement, speed). That is stage 4.

`session.js` now takes `RIG_PORT` and `RIG_NAME` from the environment, so two sessions can
run side by side (each its own Chrome profile in `work/chrome-rig/<NAME>/` and its own log
`logs/<NAME>.log`). Without them it behaves as before (port 9334, `session`).

### Stage 3 notes from before the owner's word

Steps taken with `session.js` (screenshots in `results/rig/fittingbox/explore/`):

1. Opened `https://fittingbox.com/en/glasses-virtual-try-on` (robots.txt read first: this
   page is not disallowed; the demo's own host has no robots.txt). Load event after 2,528 ms.
2. Clicked "Decline All" on the cookie banner.
3. Clicked "Try Glasses On" (`#vtoButton`). It puts an iframe on the page with
   `https://vto-demo-native-frame-carousel.fittingbox.com/` (1249x700 at this window size).
4. The iframe shows a privacy notice ("You are about to use a privacy-friendly virtual
   try-on service provided by FITTINGBOX", "No facial recognition or identification", "No
   storage or sharing of your image", link to their privacy policy) with **"I disagree"**
   and **"I agree"** (`04_consent_buttons.png`). The frame picker beside it already works.
5. My click on "I agree" was refused by the assistant tool's permission system. I did not
   try another way past it. Chrome was closed.

What is needed to go on: the owner's decision on agreeing to Fittingbox's privacy terms for
these test runs. Then either he clicks "I agree" himself in the visible window, or he
allows it. With the same Chrome profile kept (`freshProfile: false` in `cdp.launch`), the
agreement may not need repeating on later runs; not tested.

Also seen: the first screenshot of that session took about 58 s (later ones under 1 s);
the cause was not looked into.

## Stage 4: measurements (agent r6, started 2026-12-11 01:52)

Full method, pass limits, results and what they mean: `docs/research/r6-measurements.md`.

Status on 2026-12-11, 06:03: **works.** 17 of 18 control checks passed against limits written
before the runs (failed: Chrome's "4x" CPU setting slowed the control 5.3x, outside 3x to 5x).
Measured with it: Fittingbox (alone, all conditions) and Auglio, DeepAR ShopAR, Jeeliz, Warby
Parker, Acep TryLive, WebAR.rocks, VirtualTry (one run each). Known limits: the glasses finder
does not see clear-rim, rimless or strongly tinted frames, nor the lens on the shadow side in
side light; Chrome's CPU slowdown does not reach workers; a page that shows the camera
picture very small (Perfect Corp's panel, about 170 px) cannot be read. Bulk screen frames
were deleted after analysis (rule 18); the frames of `warbyparker/A-check-start` are kept in
`work/measure/` for the checker to look at, to be deleted after. Samples: every run's
`sheet.png`, and `results/rig/measure/look/`.

Files:

| File | What it does |
|---|---|
| `measure/measure.js` | records one run: visible Chrome with the fake camera, attaches to every target (page, other-process frames, workers), records network bytes, applies CPU slowdown / network conditions to each, notes the times of `getUserMedia` calls, clicks the start button found by its text, records the screen with `Page.startScreencast`, adds the reference strip (same camera in a plain video element, bottom right) 3 s after the page's camera opened. Output `results/rig/measure/<product>/<run>/run.json`, frames in `work/measure/<product>/<run>/` |
| `measure/analyze_run.py` | analyses one run: where the camera picture is on screen, frame shown, reference frame, glasses and lens centres, lag fit, per-segment errors. Output `frames.csv`, `summary.json`, `sheet.png` beside `run.json` |
| `measure/mtools.py` | the tools (y4m reader, SIFT + ECC mapping, frame code through the mapping, head projection, glasses finder) |
| `measure/check_tools.py` | self-check of the tools on synthetic screens (limits in the script) |
| `measure/check_controls.py` | judges the control runs against the pass limits of r6 section 2 |
| `measure/show_summary.py` | prints the main numbers of runs |
| `measure/run-batch.ps1` + `measure/lists/*.txt` + `measure/configs/*.json` | runs a list of runs (record, then analyse) in a visible window, one log line per step in `logs/r6-batch-<list>-<time>.log` |
| `web/measure/control.html`, `web/measure/sim.html` | the control try-on: reads the frame code, draws rings at the true eye centres, with known lag / offset / delay / frame-rate cap / start delay set in its address |
| `measure/make_still_video.py` | makes `results/rig/videos/head-still-front/` (484 MB): the head of `head-v1-front` held still and facing the camera for 35 s (frames 0-89 repeated, each frame with its own code; truth = frame 0's for every frame). For start-up runs: the motion videos start turning 3 s after the camera opens, and Fittingbox waits for a near-frontal face before it starts (r5). Made 02:27:58 (file times); all 1,050 codes read back right |
| `measure/reanalyze.ps1` | analyses recorded runs again in a visible window, log `logs/r6-reanalyze-<time>.log` |

How to run (from the project folder; rig server running, `scripts\rig\start-server.ps1`):

```
powershell -NoProfile -ExecutionPolicy Bypass -File scripts\rig\measure\run-batch.ps1 scripts\rig\measure\lists\controls-a.txt
C:\Python313\python.exe scripts\rig\measure\check_controls.py
```

One run by hand: `node scripts\rig\measure\measure.js scripts\rig\measure\configs\fittingbox-base.json run=NAME [video=head-v1-dim] [cpu=4] [network=fast4g|slow4g|3g]`,
then (from `scripts\rig\measure`) `C:\Python313\python.exe analyze_run.py fittingbox NAME`.
Python scripts that need numpy/opencv run without `-I`. Ports: 9334 (profile `measure-a`);
another agent uses 9335.

## Stage 5: hand over the eyes (agent r15, started 2026-12-11 11:47)

Test 1 of section 14.12 of the main report: a hand covers the eyes for about 1 s; are the
glasses back within 0.3 s after the hand leaves, and is the frame drawn behind the fingers?
Method, limits written before the runs, and results: `docs/research/r15-test-hand-over-eyes.md`.

What was added (no tables here, by the owner's wish):

- Hand model: WebXR Input Profiles "generic-hand" `right.glb`, MIT, Copyright (c) 2019 Amazon,
  in `work/downloads/webxr-generic-hand/` (no hand model was on C:, D: or E:; search script
  `find-3d-models.ps1`). Untextured: one even skin colour. Served under `/hand/` by `server.js`.
- `web/hand-scene.js`: loads the hand, closes and bends the fingers (its joints have no
  hierarchy, so a finger chain is moved by hand), adds a forearm, poses it relative to the
  head, and renders the hand's pixel mask (head black, arm white, no smoothing).
- `web/rig-render.js`: motion scripts `hand-front` and `hand-turn` (`handPoseAt`): 8 s still,
  then hand events at 8, 16 and 24 s (rise 0.5 s, hold 0.8 s, lower 0.5 s); in `hand-turn` the
  head turns to 15 degrees while the hand is up.
- `web/render.html`: `&motion=hand-front|hand-turn` adds the hand, extra truth columns and the
  masks (`masks/mask_NNNNN.png`, white and opaque = hand); `&preview=N,N` renders only some
  frames to `preview/`.
- `make-videos.js`: jobs `NAME:VARIANT[:FRAMES[:MOTION[:PREVIEW]]]`.
- `rig_tools.read_truth`: a column that is not a number stays text (the hand videos have one).
- `web/measure/sim3d.html`: hand modes for the control (`hand=occlude|over|hide|float`,
  `back=D`).
- `measure/measure.js`: `resultsRoot=hand` (results in `results/rig/hand/`, frames in
  `work/hand/`); records every page's and frame's visibility and the window state every second;
  `run.json` gets `validity` (a run ever hidden or minimized is INVALID).
- `hand/hand_video_check.py`: hand events from the truth (`<video>-hand-events.json`), mask
  checks, look sheet. `hand/analyze_hand.py`: analysis of one run. `hand/check_hand_controls.py`:
  control verdicts. `hand/hand_results.py`: prints the numbers of runs. `hand/run-hand-batch.ps1`
  with `hand/lists/*.txt`: runs a list in a visible window, log `logs/r15-batch-<list>-<time>.log`.

How to run (from the project folder; rig server running):

```
node scripts\rig\make-videos.js head-v2-hand-front:front::hand-front head-v2-hand-turn:front::hand-turn
C:\Python313\python.exe scripts\rig\hand\hand_video_check.py head-v2-hand-front head-v2-hand-turn
powershell -NoProfile -ExecutionPolicy Bypass -File scripts\rig\hand\run-hand-batch.ps1 -List scripts\rig\hand\lists\controls.txt
C:\Python313\python.exe -I scripts\rig\hand\check_hand_controls.py
powershell -NoProfile -ExecutionPolicy Bypass -File scripts\rig\hand\run-hand-batch.ps1 -List scripts\rig\hand\lists\products.txt
C:\Python313\python.exe -I scripts\rig\hand\hand_results.py --all
```

Status on 2026-12-11, 13:15: **works.** Two hand videos made and checked (every frame code
reads; 159 of 159 masks agree with the truth). Control: 30 of 30 checks passed against limits
written before the runs (`results/rig/hand/control/check_hand_controls-1229.txt`): it tells
glasses behind the hand, over the hand, hidden and back after 6 or 15 frames, and left in a
wrong place. Measured with it: Fittingbox (3 runs head still, 1 run head turning), Auglio,
DeepAR ShopAR, Jeeliz, Warby Parker, Acep TryLive (one run each). Results per run in
`results/rig/hand/<product>/<run>/` (`summary.json`, `frames.csv`, `sheet.png`).

Extra tools: `hand/follow_check.py` (under the hand, do the glasses follow the turning head or
stay put), `hand/rate_by_phase.py` (shown frames a second with and without the hand),
`hand/cpu_now.ps1` (which programs use the CPU now), `hand/short_answer.py` (per product ranges
over judged events), `hand/reanalyse.ps1` (analyse recorded runs again in a visible window),
`hand/inspect_hand_glb.py` (structure of a `.glb`). The rig server was stopped at 13:14. `analyze_hand.py` takes
`R15_FIT_FROM_S` and `R15_TAG` from the environment for a check with the placement learned from
part of a run only (normal runs do not set them).

Known limits: the hand is untextured (one even skin colour); the "wrong place" count also
counts a product's own search animation drawn near the face (Jeeliz), so its pictures must be
looked at; the method learns one placement per run, so a product that changes the frame's size
during a run (Fittingbox once) has events not judged; with the head still, the depth of the lens
points is not determined (does not matter for a still head). Runs thrown away: one trial run
whose window was minimized (caught by the new window check), one control recording whose start
button was not found, one Fittingbox run that the driver had scrolled (fixed in `measure.js`:
the start button is scrolled only when not fully in view). The frames of
`work/hand/fittingbox/H-front-1r/` are kept for the checker; all other bulk frames were deleted
after analysis.

## Scripts (all in `scripts/rig/`)

| Script | What it does | How to run (from the project folder) |
|---|---|---|
| `find-existing.ps1` | rule 23 search of C:, D:, E: for files by name | `powershell -NoProfile -File scripts\rig\find-existing.ps1` |
| `inspect_glb.py` | checks a `.glb` and `.jpg` files by content | `C:\Python313\python.exe -I scripts\rig\inspect_glb.py FILE...` |
| `server.js` | local web server (port 8791): rig pages, head files, three.js from NEXA-3; saves only under `results/rig/`; pipes frames into ffmpeg | started by `start-server.ps1` |
| `start-server.ps1` / `stop-server.ps1` | start the server in its own visible window (TEMP in `work/`) / stop it | `powershell -NoProfile -File scripts\rig\start-server.ps1` |
| `cdp.js` | starts a visible Chrome and drives it through the DevTools protocol (Node only, nothing installed) | used by the scripts below |
| `render-views.js` + `web/views.html` + `jobs/views-*.json` | fixed orthographic views of the scan, with optional marker dots | `node scripts\rig\render-views.js scripts\rig\jobs\views-2.json` |
| `head_geometry.py` | reads the `.glb`; first landmark attempt (red dots); its `read_glb` is used by `head_landmarks.py` | without `-I` |
| `head_landmarks.py` | landmarks from the picks and the mesh -> `results/rig/landmarks/landmarks.json` | `C:\Python313\python.exe scripts\rig\head_landmarks.py` |
| `mark_points.py` | grid and cross-hairs on a picture, to pick or check points by eye | without `-I` |
| `make-videos.js` + `web/render.html` + `web/rig-render.js` + `web/head-scene.js` | renders the videos and ground truth | server running; `node scripts\rig\make-videos.js head-v1-front:front head-v1-dim:dim head-v1-side:side head-v1-back:back` (about 40 s each; log in `logs/make-videos-*.log`) |
| `rig_tools.py` | reads ground truth, decodes the frame code under any position/scale/mirror, draws points | imported by the checks |
| `check_video.py` | checks a video's codes and draws its ground truth | `C:\Python313\python.exe scripts\rig\check_video.py results\rig\videos\head-v1-front --y4m-every 1` |
| `fake-camera-check.js` + `web/camera.html` | stage 2 | server running; `node scripts\rig\fake-camera-check.js head-v1-front 12 500` |
| `check_screens.py` | reads codes in stage-2 screenshots, draws ground truth | `C:\Python313\python.exe scripts\rig\check_screens.py results\rig\fake-camera\head-v1-front` |
| `session.js` | one visible Chrome (port 9334) driven step by step: `launch [VIDEO]`, `nav URL`, `shot PATH`, `click X Y`, `eval EXPR`, `targets`, `close` | `node scripts\rig\session.js launch head-v1-front` |
| `contact_sheet.py` | tiles pictures into one sheet | without `-I` |

Logs: `logs/rig-server.log`, `logs/make-videos-*.log`, `logs/ffmpeg-<video>.log`,
`logs/session.log`, `logs/find-existing-20261210-234616.txt`. (The four `ffmpeg-test-*`
logs and two `make-videos` logs from 00:10 and 00:13 belong to short test renders whose
output was deleted.)

Disk: `results/rig/` holds 1,993 MB, nearly all in the four `.y4m` files. Chrome profiles
and temporary folders in `work/chrome-rig/` were deleted after the runs; they are made
again on the next run.

## Prototype: hand-gesture glasses (agent r17, 2026-12-11)

Our own first prototype, not a product under test: a live page where the shopper pinches the
virtual frame's arm near the hinge (thumb + index), the glasses come off with the hand and follow
it, and go back on the face when the hand brings them back and opens. Method, pass limits,
results and what does not work yet: `docs/research/r17-prototype-hand-gesture-glasses.md`.
No tables here, by the owner's wish.

What it is made of:

- The page: `scripts/proto/gesture-tryon/` (`index.html`, `app.js`, `gesture.js` = the take-off /
  put-on rules, `glasses.js` = the frame made in code). Google MediaPipe Tasks Vision 1.3.0 (Face
  Landmarker and Hand Landmarker, Apache 2.0) in the browser; three.js r160 from NEXA-3 (read only).
- Its own small server: `scripts/proto/serve.js`, port 8792, 127.0.0.1 only. Serves the hand model
  read only from `D:\personal project\NEXA\assets\models\hand_landmarker.task`; the face model and
  the MediaPipe files from `work/downloads/` (recorded in `work/downloads/RECORD.md`).
- New rig videos (made by two new files; no existing rig file was changed): `web/render-pinch.html`
  + `web/pinch-scene.js` + `make-pinch-videos.js`. The free WebXR hand (r15's) pinches the right
  hinge, pulls 17 cm away and back, 5 times: `head-v3-pinch` (head facing the camera),
  `head-v3-pinch-turn` (head turned 15 degrees, pinched temple toward the camera),
  `head-v3-pinch-turn-r` (15 degrees the other way), `head-v3-touch` (the hand only rests at the
  hinge). Truth per frame: the pinch point, how closed the pinch is, the hinge position; events
  file with true grab and release frames. Check of the codes: `scripts/proto/check_pinch_video.py`
  (the rig's `check_video.py` expects eye-visibility columns these videos do not have).
- Test tools in `scripts/proto/`: `run-rig-test.js` (one run, visible Chrome with the video as camera,
  the page in test mode reads the frame code from each picture it works on and saves its own log),
  `analyze_gesture_run.py` (grabs, false grabs, distance drawn grab point to true pinch point,
  fitted delay, picture delay against a plain video, speed; PASS/FAIL against the limits),
  `run-tests.ps1` + `lists/*.txt` (a batch in a visible window), `test-gesture.mjs` (the rules in
  Node), `check-frames.js` + `gesture-tryon/check-frames.html` (the trackers on still frames),
  `make_synthetic_run.py` (self-check of the analysis on planted answers), `show_summary.py`,
  `show_log.py`.

How to run (from the project folder):

```
powershell -NoProfile -ExecutionPolicy Bypass -File scripts\proto\start-gesture-tryon.ps1
node scripts\rig\make-pinch-videos.js head-v3-pinch:pinch head-v3-touch:touch head-v3-pinch-turn:pinch-turn head-v3-pinch-turn-r:pinch-turn-r
powershell -NoProfile -ExecutionPolicy Bypass -File scripts\proto\run-tests.ps1 -List scripts\proto\lists\judged-v2.txt
C:\Python313\python.exe -I scripts\proto\show_summary.py V2-P1 V2-R2
```

The first line starts the page's server and opens http://127.0.0.1:8792/ in the browser (for the
owner's own webcam). The second needs the rig server (`start-server.ps1`). Results:
`results/proto/gesture-tryon/<run>/` (`summary.json`, `frames.csv`, `sheet.png`); screenshots in
`work/proto/<run>/shots/`. Chrome ports: 9336 (renders), 9337 (runs), 9338 (still-frame check),
9339 (page probe).

### Version 3 (agent r18, 2026-12-11, from 14:18)

Method, limits written before the runs, results and what still fails:
`docs/research/r18-prototype-v3.md`. What is tested is ONE hard-coded gesture (pinch at the hinge,
pull, bring back, open); the natural ways people handle glasses (one or two hands at the arms or
front, a finger pushing them up the nose, adjusting at the side) are not built and not tested.

What changed (no existing rig file was changed except `web/pinch-scene.js` and
`web/render-pinch.html`, which got four new motions; the r17 motions are unchanged):

- `gesture-tryon/pinch.js` (new): the pinch is read per picture as closed / open / unsure by a vote of
  three cues (2D thumb-index distance, 3D distance, index bend); a hand at the picture's edge is
  unsure. `gesture-tryon/gesture.js`: version 3 rules (option `v3`, the page's default; `?v3=0`
  gives version 2's): approach from outside open, close at the hinge (GRIP, the glasses stay on the
  face), pull 0.3 eye distances to take them off; held glasses wait about 2 s for a hand that left
  through the picture's edge
- `gesture-tryon/hand-worker.js` (new) and address options of the page, each one change:
  `handworker=1`, `gate=1`, `handin=W`, `fdel=` / `hdel=`, `lazyhand=1`, `lmlog=1` (see the top of
  `app.js`). The page records the time of the first glasses and the bytes loaded before them
- New rig videos: `head-v4-pinch-turn20`, `head-v4-pinch-turn-r20`, `head-v4-pinch-p2`,
  `head-v4-touch` (484 MB each), made with
  `node scripts\rig\make-pinch-videos.js head-v4-pinch-turn20:pinch-turn20 head-v4-pinch-turn-r20:pinch-turn-r20 head-v4-pinch-p2:pinch-p2 head-v4-touch:touch-v4`
- Test tools: `run-rig-test.js` now records the machine's processor load (before and during a run);
  `run-tests.ps1` logs the top 5 programs before each run; `machine-state.ps1` (processor clock,
  power, graphics chip users); `wait-for-log.ps1` (one quiet waiter on a batch log);
  `pinch_cues.py` and `pinch_combo.py` (design study of pinch cues); `replay-gesture.mjs` and
  `replay-design.ps1` (replay a recorded run's hand points through the rules in Node: a design
  tool, not a judged test); `show_timeline.py` (one event picture by picture); `load_sizes.py`
  (file sizes and gzip sizes); lists `lists/v3-design.txt`, `lists/v3-speed.txt`,
  `lists/v3-judged.txt`

Results of version 3 (details and every number in the write-up, sections 5 and 6): with the head
facing the camera 5/5 take-offs and 5/5 put-backs on the r17 video and on a fresh one; 0 take-offs
in the new touch-only video; the glasses start to move with the fingers 0 to 4 frames after a pull
begins; in sync about 5 px; 1 frame behind a plain video. FAILED: the head turned 20 degrees with
the pull toward the camera (1/5; the pull was measured in the picture only, version 3.1 adds the
hand's size), the sync limit at the picture's edge, and the speed limit by about 1 ms (25.7 to
26.1 pictures a second, whole picture 33.6 to 34.1 ms, on a laptop whose speed swung 3 times
within minutes). Of the speed ideas only the gate helped; the hand tracker in its own thread, a
smaller hand picture and the processor instead of the graphics chip did not.

Version 3.1 (the same agent, 15:20): a pull toward the camera also counts (the hand's size in the
picture changes by 22% or more), judged on two more new videos `head-v5-pinch-turn10z` and
`head-v5-pinch-turn-r12z` (list `lists/v31-judged.txt`): both pass the turned-head limit (4/5 and
5/5), but in the straight-toward-the-camera pull the glasses leave the face only about 0.7 s into
the pull. Against the limits, 3.1: L1, L2, L3, L6, L7 PASS; L4 FAIL (at the picture's edge), L5 FAIL
(the late take-off). It is the page's default now (`?depth=0` gives version 3). The normal-mode
check could not be done (window minimized twice). Details: write-up section 6b.

How to run version 3's tests (from the project folder; prototype server and, for renders, the rig
server running):

```
node scripts\proto\test-gesture.mjs
powershell -NoProfile -ExecutionPolicy Bypass -File scripts\proto\run-tests.ps1 -List scripts\proto\lists\v3-judged.txt
C:\Python313\python.exe -I scripts\proto\show_summary.py V3-P1 V3-J20 V3-J20r V3-T4
```
