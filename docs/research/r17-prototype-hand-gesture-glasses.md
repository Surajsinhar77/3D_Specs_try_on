# r17: prototype, taking the virtual glasses off and putting them on by hand

Started 2026-12-11, 12:22 (clock). Prototype engineer r17.

The owner's words (2026-12-11, 11:20 and 12:16): "user can remove the eye glass on realtime
using the hand gesture so that he she can feel real he can remove, put just like normal we are
doing when we are physical taking the glass in the store ... at the end real and fast is
matter, how fast everything synchronize and how real it feel"; "whatever you are test doing
till now i never see that he can able to remove the spec and wear again with the hand movement
synchronized".

What is built here: a live web page. The shopper sees virtual glasses on the face (webcam),
pinches the frame's arm near the hinge with thumb and index finger, the glasses come off with
the hand and follow it, and go back on the face when the hand brings them back and opens.

No tables in this file (the owner's wish). Labels: MEASURED (a number from a script), SEEN (a
picture I opened), JUDGEMENT (my reading).

**Answer in short (written at the end, 14:09):** it works on the rig when the head faces the
camera, and it is not finished. With the head facing the camera, the glasses came off with the
hand and went back on 5 of 5 times in every normal-speed run; while held they were drawn 5 px
(median) from the true pinch point with no delay behind the hand, because glasses and fingers come
from the same camera picture. It FAILS four of the limits written before the runs (corrected by the
lead after checker v5, 2026-12-11 14:30: this said "three", counting L7 and L8 as one): speed L7 (21 to
24 pictures a second on this laptop, limit 25), speed under Chrome's 4x slowdown L8 (4.65 to 12.36,
limit 15), the head turned
15 degrees (the hand tracker misreads the closed pinch next to the face or at the picture's edge:
0 of 5 and 3 of 5 worked), and one false take-off in 10 touch-only events. Not tried with a real
person: the owner can try it live with one command (section 11).

## 1. Steps, as they happen

**1.1** 12:22: read `CLAUDE.md`, `memory/nexa-4-mistakes-not-to-repeat.md`,
`memory/already-on-this-pc.md`, `memory/no-tables-in-documents.md`, section 14 of
`docs/07-LIVE-3D-GLASSES-TRY-ON-RESEARCH-REPORT.md`, `scripts/rig/README.md`. The hand-over-eyes
test (r15) was still running at 12:22 (its write-up does not end with FINISHED), so no Chrome
timing run is started by me until it ends.

**1.2** Rule 23 search before any download: only the hand model is on the PC
- **Evidence:** new script `scripts/proto/find-mediapipe.ps1` (visible window, 12:23:29 to about
  12:28:36): every file and folder on E:, D: and all of C: except the Windows folder whose name
  holds face_landmarker, hand_landmarker, tasks-vision, tasks_vision, vision_wasm, vision_bundle or
  mediapipe. 217,356 folders read, none left unread, 307 s, 158 matches (log
  `logs/find-mediapipe-20261211-122329.txt`). Found: `D:\personal project\NEXA\assets\models\hand_landmarker.task`
  (7,819,105 bytes) and NEXA's Python package mediapipe 0.10.35 (Python only, no browser files).
  Not found: any `face_landmarker.task`, any tasks-vision JavaScript or WASM file. The other
  matches are web pages saved by earlier researchers in `work/pages/`
- **Label:** MEASURED

**1.3** Downloaded (licences read first; recorded in `work/downloads/RECORD.md`)
- **Evidence:** `@mediapipe/tasks-vision` 1.3.0 (npm "latest" on jsDelivr at 12:28), Apache-2.0 by
  its `package.json` and `LICENSE`: `vision_bundle.mjs` (155,808 bytes), `wasm/vision_wasm_internal.js`
  (336,957), `wasm/vision_wasm_internal.wasm` (14,936,533), `vision.d.ts` (the API, to check my
  calls) into `work/downloads/mediapipe-tasks-vision-1.3.0/`. Google's `face_landmarker.task`
  (3,758,596 bytes, float16, Apache 2.0 by Google's Face Mesh V2 model card saved in
  `evidence/sources/`) into `work/downloads/face-landmarker/`. The first try at the face model
  failed with "Could not resolve host" (12:29); the same address worked at 12:30. The hand model
  is not downloaded: NEXA's file is served read only from D:
- **Label:** MEASURED

**1.4** Two of my own rule slips, on record: at 12:28 I checked a file list with a
multi-statement `python -c`, and at 12:30 I appended the download rows with a shell heredoc.
Both are against the NEXA rule "code longer than one line goes into a file". Neither changed a
result; from here on, files only through the editor tools and scripts. A third slip at about
12:54: I started a second waiter on r15's batch while one already waited on r15's write-up
(NEXA rule: one waiter per job); I stopped the second one at once
- **Label:** MEASURED (what happened)

**1.5** What the first load costs a shopper (from the file sizes above): WASM 14.9 MB + hand
model 7.8 MB + face model 3.8 MB + script 0.5 MB, about 27 MB, far over the report's 5 MB start
target (docs/07 14.11). Not tackled in this prototype
- **Label:** MEASURED (sizes); JUDGEMENT (that it matters)

**1.6** 12:34 to 12:42: the prototype written (section 2), the state machine tested in Node
(section 4.1), the pinch test video page and the test driver written (section 3). r15's product
batch started 12:38 (9 runs); my Chrome runs wait for it

## 2. What was built

All code in `scripts/proto/` (the page in `scripts/proto/gesture-tryon/`); the rig video maker
in two new files in `scripts/rig/` (nothing of the rig's existing files changed).

**2.1** `scripts/proto/serve.js`: a small local server on port 8792 (127.0.0.1 only; a browser
allows the camera there). Serves the page, the MediaPipe files from `work/downloads/`, the hand
model read only from NEXA on D:, three.js r160 read only from NEXA-3 on D:. It writes only under
`results/proto/gesture-tryon/` (the page log of test runs)

**2.2** `gesture-tryon/index.html` + `app.js`: one loop per camera picture
(`requestVideoFrameCallback`): the picture is frozen once (`VideoFrame`), the same frozen picture
goes to Google's Face Landmarker and Hand Landmarker (MediaPipe Tasks Vision 1.3.0, VIDEO mode,
GPU by default), then the picture is drawn and the glasses are drawn over it in the same step. So
picture, fingers and glasses always belong to one camera picture. A picture that arrives while
the last one is still being worked on is skipped (no queue, so no growing delay)

**2.3** `gesture-tryon/glasses.js`: a black glossy frame made in code: two rounded rims
(50 x 40 mm lenses, 18 mm bridge), end pieces, arms of 108 + 34 mm bent down behind the ear,
light-tinted lenses, lit by a soft room light drawn in code. Sized from the eye distance (63 mm
assumed). Placed with the face's 3D turn from the face points: eye centres = middle of each eye's
corners (33/133, 263/362), up = chin (152) to forehead (10), 5 mm in front of the nose bridge
(168). A head-shaped hidden shape hides the arms behind the head. A light smoothing (One Euro
filter) on the face pose only, not on the held glasses

**2.4** `gesture-tryon/gesture.js`: the take-off / put-on rules as a state machine with
hysteresis ("do nothing when unsure", NEXA). Pinch measure = thumb tip to index tip over palm
length (3D, metres), so it does not depend on distance to the camera: closed below 0.28, open
above 0.42, in between no change. ON_FACE -> ARMED (hand open within 0.55 eye distances of a
hinge) -> CLOSING (pinch closes there) -> HELD after 2 closed pictures in a row (about 67 ms at
30 pictures a second). A hand that arrives already pinched never grabs. HELD: the glasses follow
the pinch point and the hand's turn every picture, no smoothing on the position; for the first
150 ms the glasses slide into the fingers (so they do not jump at the grab). Release = open for 2
pictures: within 1.1 eye distances of the face -> RETURNING (130 ms slide onto the face) ->
ON_FACE; else FREE (stay where let go, can be picked up again at a hinge or the bridge). Hand not
seen while HELD: the glasses wait; after 15 pictures they become FREE. After any release the hand
must leave the grab zone before it can grab again (added after test case 4, section 4.1)

**2.5** Fingers in front of the frame: a hidden shape (spheres and tubes along the 21 hand points,
and the palm) is drawn first, so the glasses are not drawn where the hand is; the real fingers in
the camera picture show there. It always puts the hand in front of the glasses

**2.6** On screen: the state in words (for example "Ready: close thumb and index to hold the
frame"), pictures per second, face, hand and whole-picture milliseconds; a white ring at the hinge
when ready to grab, green while closing. Key d shows the tracking points

**2.7** Logged per picture (kept in the page, saved in test runs): the camera picture's time and
number, the rig's frame number read from the picture (test mode), milliseconds for freezing the
picture, face, hand, drawing and the whole picture, the state and its change, the pinch measure,
the pinch point, the drawn grab point of the held glasses, the glasses' centre, the eye distance

## 3. The rig test (written 12:43, before any run)

**3.1** Three new rig videos (`scripts/rig/web/render-pinch.html`, `pinch-scene.js`,
`scripts/rig/make-pinch-videos.js`), same head, room, front light, noise and frame code as the
rig's other videos, 35 s, 1,050 frames, 640x480, 30 frames a second, with the free WebXR hand
(MIT, already downloaded by r15): `head-v3-pinch`: 5 events at 3, 9, 15, 21, 27 s, head facing
the camera. Each event (5 s): the right hand comes up from below to the right hinge with thumb and
index apart (0.6 s), waits 0.3 s, closes into a pinch (0.2 s), holds 0.2 s, moves 17 cm away
(outward, down and toward the camera, turning 15 degrees) in 1.0 s, pauses 0.3 s, comes back in
1.0 s, settles 0.3 s, opens (0.2 s), rests 0.3 s, leaves (0.6 s). `head-v3-pinch-turn`: the same
with the head turned 15 degrees (the right temple toward the camera) the whole time.
`head-v3-touch`: the hand comes to the same place and rests 1.5 s with a small rub, then leaves;
events 1 to 3 with thumb and index apart, events 4 and 5 with them already together
- **Label:** JUDGEMENT (design)

**3.2** Ground truth per frame: the eye points, the hinge where the prototype would put it on the
true head, the pinch point (between the thumb-tip and index-tip joints, projected), how closed the
pinch is (0 to 1; closed = 0.5 or more), the tip distance, the hand's turn. Events file: arrive,
grab (first closed frame) and release (first open frame after the hold) frames per event

**3.3** How a run is measured: `scripts/proto/run-rig-test.js` opens the page in test mode in a
visible Chrome whose camera is the video, with a plain video of the same camera in the bottom
right corner; the page reads the frame number from each picture it works on and saves its log
after 36 s; screenshots every 333 ms. `scripts/proto/analyze_gesture_run.py` joins the log with
the truth by frame number. Definitions:
- **Grab worked (per event):** a grab logged between the hand's arrival and the truth release
  frame, and HELD in at least 90% of the worked pictures from 10 frames after the truth grab to
  the frame before the truth release
- **Put back worked:** after the truth release frame, the page is ON_FACE again within 15 frames
  (0.5 s), without passing through FREE
- **False grab:** a grab logged outside every event's [arrival - 5 frames, release] span; in the
  touch video every grab is false
- **In sync (distance):** in HELD pictures from 5 frames after the logged grab (the 150 ms slide
  into the fingers excluded), the distance in pixels between the drawn grab point (the hinge
  being held) and the true pinch point of the same frame. Also as a share of the eye distance (S,
  about 70 px)
- **Delay of the glasses behind the hand (frames):** as the rig's method fits it (r6): a shift k
  and a constant offset fitted to the drawn grab point against the true pinch point at frame n -
  k over the same HELD pictures, k on a grid of 1/8 frame; the k with the smallest error
- **Picture delay:** in each screenshot, the frame number shown in the page's picture against the
  one in the plain video beside it (how much later our picture is than a plain video of the same
  camera)
- **Speed:** worked pictures per second over the run; whole-picture milliseconds per picture
  (median, 90th percentile); face and hand milliseconds; share of camera frames worked on

## 4. Pass limits (written 12:43, before any judged run)

**4.0** Pass limits for the rig runs, with GPU (the default), screenshots on:
- **L1 grabs:** `head-v3-pinch`: 5 of 5 grabs worked and 5 of 5 put back
- **L2 turned head:** `head-v3-pinch-turn`: at least 4 of 5 grabs and 4 of 5 put back
- **L3 false grabs:** `head-v3-touch`: 0 grabs in 5 touch events; and 0 false grabs in the two
  pinch videos
- **L4 in sync:** distance drawn grab point to true pinch point while HELD: median 12 px or less
  (about 0.17 S) and 90th percentile 25 px or less (about 0.36 S)
- **L5 delay:** the fitted delay of the glasses behind the hand between -0.5 and +0.5 frame (they
  are drawn from the same picture as the hand)
- **L6 picture delay:** median 2 frames or less (67 ms at 30 a second) later than the plain video
- **L7 speed:** at least 25 worked pictures a second (the camera gives 30), whole picture median
  33 ms or less, on this laptop with no slowdown
- **L8 slowed:** with Chrome's CPU slowdown 4x: at least 15 worked pictures a second (the report's
  minimum in 14.12 test 2 was 15 a second, there at 6x). Chrome's CPU slowdown does not slow the
  graphics chip, so with GPU it flatters the result; a CPU run is added for comparison
- **Label:** JUDGEMENT (limits chosen before the runs; L4 rests on the eye distance, 70 px, and
  on the hand being drawn about 30 to 60 px wide)

**4.1** The state machine alone, in Node, on made-up hand tracks (`node scripts\proto\test-gesture.mjs`):
11 of 11 cases pass (12:37). Cases: a normal take-off and put-on; the grab comes on the 2nd closed
picture; a hand resting at the hinge with fingers apart for 2 s (no grab); a hand arriving already
pinched (no grab); put down far away, picked up again, put on; the pinch value wavering inside the
hysteresis band while held (stays held); the hand unseen for 10 pictures (still held) and 15 (put
down); a pinch 0.8 eye distances from the hinge (no grab); a pinch closed for one picture only (no
grab); face lost and found; fingers closing again right after a put-on (no grab until the hand
has left)
- **Evidence:** the first run (12:35) failed case 4. Its trace showed a real fault: after letting
  go, the open hand is still at the hinge and the machine armed again at once, so fingers relaxing
  into a pinch right after a put-on would take the glasses straight off. Fixed in `gesture.js`
  (after a release the hand must first go 0.8 eye distances away, or vanish) and case 10 added for
  it. The second run still failed case 4, this time because of the test itself: its "hand moves
  off" point was only 51 px (0.73 eye distances) from the lying glasses' bridge point, so the hand
  had not left; moved to at least 120 px from every grab point (the change is marked in the test
  file). Third run: 11 of 11
- **Label:** MEASURED

**4.1b** The page's server checked from PowerShell (12:51): every route answers (page, MediaPipe
files, both models, three.js, rig pictures), `/app/../serve.js` gives 404, an encoded `..` path
gives 403, and a save outside `results/proto/gesture-tryon/` gives 403
- **Label:** MEASURED

**4.1c** The analysis script checked on a made-up run with planted answers
(`scripts\proto\make_synthetic_run.py`, finished before the clock read 12:58:02): planted 5 grabs 3 frames late, a release 4 frames
late, one false grab, a held grab point trailing the true pinch point by 2 frames with an offset
of (+3, -2) px and 1 px noise. Found: 5 grabs, 5 put back, 1 false grab, grab delay 3 frames in
each event, fitted delay 2.0 frames, offset (2.98, -2.13) px. The made-up folders were deleted
after the check
- **Label:** MEASURED

**4.2** The prototype's server stopped twice within a minute of starting (12:44 and 12:45), with
nothing in its log; the third start (12:48, same window method as the rig server, node's errors and
exit code written to a file) stayed up. Cause not found; the start script now writes node's errors
and exit code to `logs/proto-server-exit.log` so a stop leaves a record
- **Label:** MEASURED (what happened); cause NOT FOUND

## 5. Before the judged runs: the test hand's pose (13:14 to 13:27)

r15 wrote FINISHED 13:14; at 13:14:20 no test Chrome was running and 2,909 MB memory was free.

**5.1** Try 1 of the rig hand (preview frames of event 1, looked at in
`results/proto/gesture-tryon/checks/try1-pose-preview-sheet.png`): the back of the hand toward the
camera, fingers lying across the right eye toward the nose, the thumb hidden behind the hand. It
looks more like rubbing the eye than holding a temple arm
- **Label:** SEEN

**5.2** Google's trackers on those stills (IMAGE mode, `scripts/proto/check-frames.js`; result
`checks/head-v3-pinch-preview-check.json` and `.png`): the hand found in 10 of 12 frames (not while
coming in from below, and not at the far point at the picture's left edge); the pinch point found
3 to 11 px from the true one. But the pinch measure read 0.45 to 0.47 for the fully closed pinch
(true 0.13) and 0.65 open. With the thumb hidden from the camera, the tracker does not see the
fingers meet; the page's "closed" limit is 0.28, so it would never grab on that video
- **Label:** MEASURED
- **What it means (JUDGEMENT):** a pinch that the camera cannot see cannot be read by this
  method. A shopper whose thumb is hidden behind the hand will not be able to grab; the help
  text should show a pinch where thumb and index are visible. Not tested on real hands

**5.3** Three more poses tried on preview frames (108, 116, 126, 140, 162, 185), each with the
away move turned more toward the camera (outward 0.45, down 0.45, toward the camera 0.77) so the
far point stays in the picture. Pinch measure read by the trackers, open / closed (true 0.93 /
0.13), hand found:
- **a2, palm to the camera, fingers up:** 0.97-0.98 / 0.21-0.26; found 6 of 6; pinch point 4-8 px off. Looks like a wave (SEEN)
- **a3, palm toward the face, fingers forward and up:** 0.59-0.60 / 0.18-0.27; found 6 of 6; pinch point 5-10 px off when closed, 18-19 px when open. Looks like a hand gripping the frame at the temple (SEEN)
- **a4, palm toward the camera and down:** 1.04-1.27 / 0.16-0.37; found 6 of 6. One closed frame at 0.365
- **Chosen: a3**, as the most natural of the poses the camera can read. Its closed pinch read up
  to 0.269 on stills, close to the 0.28 limit; the limit was NOT changed
- **Label:** MEASURED (numbers), SEEN (looks), JUDGEMENT (choice). The trial preview folders were
  deleted after the check; their check sheets and numbers are kept in
  `results/proto/gesture-tryon/checks/`

**5.4** The rig server (port 8791) had been stopped after r15 finished; I started it again at
13:22 with `scripts/rig/start-server.ps1`. My first trial render (13:17) hung on it and was
stopped by my 170 s limit; nothing was saved by it
- **Label:** MEASURED

**5.5** One more rule slip at about 13:23 (between clock readings 13:22:34 and 13:26:42): the printer for the trial numbers was a multi-statement
`python -c`; replaced by the file `scripts/proto/show_check.py`
- **Label:** MEASURED (what happened)

**5.6** 13:26:48: the three full videos started rendering in a visible window (log
`logs/make-pinch-videos-20261211-132648.log`). Done 13:28:40: each 1,050 frames, ffmpeg exit 0,
483,846,358 bytes, 30.8 to 34.7 s each. Every frame's code read right in all three
(`scripts/proto/check_pinch_video.py`: 1,050 of 1,050 each; the rig's `check_video.py` cannot
read these truth files, it expects eye-visibility columns). Looked at: `results/rig/videos/head-v3-pinch/sheet-event1.png`
(event 1 of the pinch video every 6 to 18 frames, plus touch and turned-head frames): the hand
rises, arrives open at the temple, closes, goes down-left and nearer the camera, comes back, opens;
in the touch video the open hand rests at the temple; in the turned video the pinch is at the
turned head's temple. Events (pinch): true grab frames 121, 301, 481, 661, 841; true release
frames 210, 390, 570, 750, 930
- **Label:** MEASURED and SEEN

**5.7** Smoke runs of the page on the rig's still-head video (not a judged video; to find pipeline
faults), logs in `results/proto/gesture-tryon/smoke-still/`, `smoke2-gpu/`, `smoke2-cpu/`
- **13:29, first smoke run (8 s):** worked, saved its log, 0 loop errors, face found in 78 of 78
  pictures. But the first picture through each tracker took about 2 s (face 2,025 ms, hand
  1,924 ms: the graphics chip's first-use set-up), so the first 4 s showed one frozen picture.
  In a judged run that would have hidden the start of event 1 (the hand arrives 3.6 s after the
  camera opens). Reading the frame code (test mode only) cost 3.3 ms median, up to 64 ms
- **Two fixes, before any judged run:** (1) both trackers are warmed up on a blank picture before
  the camera opens; (2) the frame code is copied out asynchronously while the trackers work
- **13:31, GPU, 15 s, screenshots every 333 ms as in the judged runs:** warm-up 3,639 ms before
  the camera; first picture worked at camera frame 6; 21.7 pictures a second (17 to 25 in each
  second); face 16.2 ms, hand 14.9 ms (no hand in the picture, so the palm finder runs every
  time), whole picture 34.3 ms median; code reading 0.1 ms; camera capture to drawn 50.8 ms median
- **13:32, CPU (MediaPipe on the processor), same:** 17.5 pictures a second, face 17.5 ms, hand
  25.8 ms, whole picture 44.6 ms median, capture to drawn 61.9 ms. So GPU stays the default
- **Label:** MEASURED

## 6. Judged runs, version 1 (13:34:27 to 13:42, batch `scripts/proto/lists/judged.txt`)

Visible window, log `logs/proto-tests-judged-20261211-133427.log`; every run VALID (page never
hidden or minimized); results in `results/proto/gesture-tryon/<run>/summary.json`, `frames.csv`,
`sheet.png`. Each run worked on one pass of the 35 s video (36 s recorded). Free memory before the
runs 2,725 to 2,842 MB.

**6.1 P1, the pinch video, head facing the camera (GPU, screenshots on): L1, L3, L4, L5, L6 PASS; L7 FAIL**
- Grabs 5 of 5, put back 5 of 5, no false grab. Each grab logged 1 or 2 frames after the true
  pinch reached half-closed; HELD in 100% of the worked pictures between grab and release of every
  event; let go 3 to 4 frames after the true opening (10 in event 5); back on the face 3 to 5
  frames after that
- In sync: in 297 held pictures the drawn grab point was 5.07 px from the true pinch point
  (median; 0.073 eye distances), 8.38 px at the 90th percentile, 45.95 px at most. The drawn grab
  point sits exactly on the pinch point the tracker found (0.0 px median); all of the distance is
  the hand tracker's own error against the truth (5.05 px median)
- Delay of the glasses behind the hand: fitted 0.0 frames (error curve 7.9 px at -1, 5.65 px at
  0, 8.4 px at +1 frame), with a constant offset of (2.6, -3.4) px between the tracker's pinch
  point and the rig's
- Picture delay: in 108 screenshots the page's picture was 1 frame (median) behind a plain video
  of the same camera, 2 at the 90th percentile, 0 to 5
- Speed: 21.2 worked pictures a second (lowest full second 15); whole picture 32.0 ms median,
  48.7 ms at the 90th percentile; face 16.1 ms, hand 13.5 ms, drawing 0.5 ms; 70.7% of camera
  frames worked on; camera capture to drawn 45.8 ms median, 68.9 ms at the 90th percentile.
  FAIL against "at least 25 pictures a second" (the whole-picture median 32.0 ms itself is under 33)
- **Label:** MEASURED; the sheet `P1-pinch/sheet.png` SEEN: glasses on the face; the white ring at
  the hinge when ready; the glasses in the fingers at the grab; off the face following the hand,
  turned with it and larger as the hand comes nearer the camera; back to the eyes; on the face
  again. In the held pictures the red ring (drawn grab point) sits on the green cross (true pinch)

**6.2 T1, touch only (hand resting at the hinge 1.5 s, 5 times): L3 PASS (0 grabs)**
- 0 grabs in 5 events: 3 with thumb and index apart, 2 with them already together. The ready ring
  (ARMED) showed in all 5 (only a ring, no grab). 20.9 pictures a second (L7 FAIL as in P1)
- **Label:** MEASURED

**6.3 R1, the pinch video with the head turned 15 degrees: L2 FAIL (0 of 5 grabs held), L3 FAIL
(1 false grab), L5 FAIL (0.75 frame), L4 PASS, L6 PASS, L7 FAIL**
- What happened (from `R1-turn/frames.csv`): near the face, in this view, the trackers read the
  still fully closed pinch as open: 0.47 to 0.57 in event 1 frames 122 to 132 (the page's "open"
  limit is 0.42). So 2 pictures after each grab the page let go, and the glasses slid back on
  the face (events 1, 4, 5: released 4 to 6 frames after the grab). Away from the face the same
  closed pinch read correctly (0.08 to 0.31). In events 2 and 3 the grab came 16 and 18 frames late
  (the closing was read as a cancel first) and was again let go while moving. At the true opening
  near the face, the half-open fingers were read as closed (0.14 to 0.22) in events 1 and 5 and
  made a short grab and let-go (one counted as a false grab, frame 211)
- Put back 3 of 5 (the other 2 had no grab to put back)
- **Label:** MEASURED
- **What it means (JUDGEMENT):** the gesture rules work when the pinch is read right; the weak
  part is reading a pinch next to the face when the view turns. The page trusted a single
  reading near the face right after the grab

**6.4 S4, the pinch video with Chrome's CPU slowdown 4x (GPU): L8 FAIL (12.4 pictures a second)**
- Grabs 5 of 5, put back 5 of 5, no false grab; in sync 5.3 px median, 10.7 px 90th percentile;
  fitted delay 0.25 frame; picture delay 2 frames median (1 to 21); whole picture 55.0 ms median
  (face 30.2, hand 20.2); lowest full second 4 pictures. Note: Chrome's slowdown does not slow the
  graphics chip, where the trackers run here
- **Label:** MEASURED

**6.5 N1, as P1 but no screenshots: 21.6 pictures a second, whole picture 31.1 ms median; grabs
5/5, put back 5/5, in sync 4.95 px median, delay 0.0 frame.** So the screenshots cost about 0.4
pictures a second; the speed limit fails without them too
- **Label:** MEASURED

**6.6 C1 and C4, MediaPipe on the processor instead of the graphics chip (comparison)**
- C1 (no slowdown): 18.1 pictures a second, whole picture 45.5 ms median (face 18.2, hand 26.2);
  grabs 5/5, put back 5/5, in sync 5.9 px median, delay 0.0 frame
- C4 (4x slowdown): 4.65 pictures a second, whole picture 186 ms median; grabs 5/5 but every
  put back came 10 to 13 frames after the true opening, so 0 of 5 within the 0.5 s limit; in sync
  9.0 px median but 60 px at the 90th percentile; fitted delay 5 frames
- **Label:** MEASURED
- **What it means (JUDGEMENT):** on a machine 4 times slower than this laptop, with the trackers on
  the processor, the gesture still works but is slow and loose: it would not feel real

**6.7 Version 1 against the limits:** L1 PASS, L2 FAIL, L3 FAIL (in the turned-head video; PASS in
touch and straight pinch), L4 PASS, L5 PASS straight / FAIL turned, L6 PASS, L7 FAIL, L8 FAIL
- **Label:** MEASURED

## 7. Version 2: two changes, and its limits (written 13:46, before any version 2 run)

**7.1 Change A (speed), `app.js`:** the next camera picture is asked for at the start of the work
on a picture, not at the end. In version 1 a picture that arrived during the 31 ms of work was
missed and the page waited for the one after (in P1, 70 of 330 gaps were 2 frames). And in test
mode the frame-code copy no longer holds the loop up (its result is filled into the log when it
arrives). Address option `early=0` brings back version 1's way
- **Label:** JUDGEMENT (reason from the P1 and smoke logs)

**7.2 Change B (turned head), `gesture.js` option `holdUntilAway`:** after a grab, an "open"
reading is not trusted until the glasses have been seen away from the face (outside 1.1 eye
distances) with the pinch read closed. Before that, open readings are ignored ("do nothing when
unsure"; the log shows `open-ignored`), and if the hand vanishes for 15 pictures the glasses go back
on the face. Address option `hold=0` brings back version 1's rule. Node tests: 13 of 13 pass, two
new cases for B (a misread open next to the face right after the grab; grab, open and hand gone)
- **What B costs (JUDGEMENT):** a shopper who grabs and then lets go without moving the glasses
  away has them follow the open hand until the hand leaves (then they are put down where the hand
  let them go) or vanishes (then they go back on the face)
- **Label:** MEASURED (tests); JUDGEMENT (rule)

**7.3 Which run judges what.** B was designed by looking at R1's log, so R1's video can no longer
judge it. A new video was made after B was written: `head-v3-pinch-turn-r`, the head turned 15
degrees the other way (the pinched temple turns away from the camera; at the far point the hand
is partly out of the picture: SEEN in `results/rig/videos/head-v3-pinch-turn-r/sheet-event1.png`;
1,050 of 1,050 codes right). Runs (`scripts/proto/lists/judged-v2.txt`): V2a-N1-speed (A only, no
screenshots), V2-N1 (A and B, no screenshots), V2-P1, V2-T1, V2-R1 (design case, not judging B),
V2-R2 (the new video), V2-S4 (4x slowdown)

**7.4 Limits for version 2: the same L1 to L8 as section 4, unchanged.** L2 is judged on V2-R2
(the new video), not on V2-R1. L7 for change A alone is judged on V2a-N1-speed
- **Label:** JUDGEMENT (written before the runs)

## 8. Version 2 results (batch 13:46:11 to about 13:53, log `logs/proto-tests-judged-v2-20261211-134611.log`; extra runs to 14:00)

All runs VALID. Version 2 = changes A and B both on (the page's defaults now).

**8.1 Change A alone (V2a-N1-speed, no screenshots): 23.6 pictures a second (v1's N1: 21.6),
whole picture 31.1 ms median, 78.9% of camera frames worked (v1: 72.2%); L7 still FAIL. With A and
B (V2-N1): 24.4 a second, 30.4 ms; L7 FAIL.** Grabs 5/5, put back 5/5, in sync 4.9 to 5.0 px median in both
- **Label:** MEASURED (one run each)

**8.2 V2-P1 (straight pinch, screenshots on): L1, L3, L4, L5, L6 PASS; L7 FAIL (23.4 pictures a second)**
- Grabs 5/5, each 1 frame after the true half-closed pinch; HELD 100% of the time between; let go
  3 frames after the true opening in every event; back on the face 4 to 5 frames after the let-go
  (7 to 8 frames, 233 to 267 ms, after the true opening)
- In sync: 364 held pictures, drawn grab point to true pinch point 5.08 px median (0.073 eye
  distances), 8.23 px at the 90th percentile, 54.0 px at most; fitted delay -0.125 frame (none);
  picture 1 frame behind a plain video (median), 3 at the 90th percentile; camera capture to
  drawn 45.7 ms median, 70.4 ms at the 90th percentile
- **Label:** MEASURED

**8.3 V2-T1 (touch only): L3 FAIL, 1 false grab.** In event 4 the hand arrives already pinched
and rests at the temple; during the small rub one single picture read 0.459 ("open", frame 686),
which armed the grab, and the next two read closed (0.266, 0.267): grab. The glasses then went
with the hand and were left lying away from the face (event 5 found them there). Version 1's T1
had no false grab; whether A made it likelier (more pictures near the face) or it was the luck of
which pictures were worked is not settled. Not caused by B (B acts only after a grab)
- **Label:** MEASURED; cause of the difference to v1 NOT SETTLED

**8.4 V2-R1 (turned 15 degrees, R1's video; design case for B, not judging): still 0 of 5 grabs
held, 2 of 5 put back.** B kept the glasses after misreads right after the grab, but grabs still
came late (18 to 52 frames) and the glasses were let go early on the way back or put down away
from the face. So B did not fix the case it was made for
- **Label:** MEASURED

**8.5 V2-R2 (the fresh video, head turned the other way; judges B): L2 FAIL, 3 of 5 grabs and 3
of 5 put back; L3, L4 (5.55 px median, 11.27 px 90th percentile), L5 (0.0 frame), L6 PASS; L7 FAIL (23.4 a second)**
- Events 1 to 3 perfect. Event 4: at the far point the hand is partly outside the picture's left
  edge (pinch point x 39 px); there the closed pinch read 0.536 and then 0.443 (open) two pictures
  in a row, so the page put the glasses down at the edge (frame 695); event 5 then found them lying
  there and failed too
- Looked at `V2-R2/sheet.png`: the glasses follow the turned head (the far arm goes back toward
  the ear); held glasses follow the hand; at the far point the held glasses are turned almost
  edge-on, arms pointing back at the face, although the test hand only rolls 15 degrees there. So
  following the hand's turn over-turns the glasses (JUDGEMENT: the hand-turn estimate, not the hand)
- **Label:** MEASURED and SEEN

**8.6 Is B to blame for R2's failure? No, by the numbers (extra runs after the batch, same video).**
B off at 13:57: 5/5 and 5/5. Then back to back at 13:58 to 14:00, no screenshots: B on 3/5, B off
5/5. In every run that failed, the same edge misread came in two pictures in a row (B on: 0.533
then 0.505); in the B-off runs it came in one picture (0.444) before the hand left the picture, so
the 2-picture "open" rule did not fire. B only acts before the glasses have been away, and here
they had been. So the difference is which pictures happened to be worked
- **Label:** MEASURED (readings); JUDGEMENT (the reading of cause)

**8.7 The machine got slower during the session.** The same settings gave face 16 ms, 23 pictures
a second up to about 13:52, and face 36 to 39 ms, 13 pictures a second from 13:57 (V2-R2-hold0,
the pair runs). With the 4x slowdown: v1 12.4 a second at 13:38; version 2 6.6 (13:53), version 2
with A off 7.0 (13:54), version 2 with A off and v1's frame-code wait 5.5 (13:56). So the 4x drop is
not explained by A or the code reading. At 13:56 nothing else used the processor (largest: Task
Manager, 0.84 s in 5 s); on mains power, 100% charged. Cause NOT FOUND (heat is a guess, not checked)
- **Label:** MEASURED; cause NOT FOUND

**8.8 V2-S4 (4x slowdown): L8 FAIL (6.6 pictures a second);** grabs 5/5, put back 4/5 (one put back
came 11 frames late); in sync 5.8 px median but 28.8 px at the 90th percentile; fitted delay 1.0
frame; picture 4 frames behind the plain video
- **Label:** MEASURED (in the slower machine state of 8.7)

**8.9 Version 2 against the limits:** L1 PASS (V2-P1, V2-N1, V2a-N1), L2 FAIL (V2-R2 3/5), L3 FAIL
(V2-T1 one false grab; 0 in V2-P1 and V2-R2), L4 PASS (every run without slowdown), L5 PASS
(straight and fresh turned video; FAIL in the design case R1), L6 PASS, L7 FAIL (best 24.4 a
second), L8 FAIL. Defaults kept as judged (A and B on): A gave more pictures a second at normal
speed; B showed neither a gain nor a loss on the fresh video
- **Label:** MEASURED (verdicts); JUDGEMENT (defaults)

## 9. The page as the owner will use it (normal mode, 14:01 to 14:08)

All runs above used test mode. The normal page (mirrored, scaled to the window, glasses drawn at
the screen's size, help and numbers shown) was opened with the rig pinch video as Chrome's camera
(`scripts/proto/live-mode-check.js`; no real camera, no real face). Screenshot looked at:
`results/proto/gesture-tryon/live-check/shot_2.png`

**9.1** It works: no loop error, and in one 14 s run it went through ready, closing, holding,
putting back (66 pictures ON_FACE, 10 ARMED, 68 HELD, 3 RETURNING). SEEN: mirrored picture, the
glasses sharp at window size, the numbers top left, the help top right
- **Label:** MEASURED and SEEN

**9.2** Speed from the page's own log over the last 8 s of a 16 s run (no screenshot during it):
25 pictures a second, 37.4 ms median (first of three runs that ended by 14:06:24); 19 a second,
50.3 ms median (a fourth run, ended 14:07:35). With the
glasses drawn at camera size (`sharp=0`) one run gave 15.8 a second, 32.2 ms median: these do not
line up, so they show the spread of this laptop in its slower state (8.7), not an effect of the
drawing size
- **Label:** MEASURED; no effect of `sharp=0` shown

**9.3** One of four normal-mode starts showed no picture at all within 16 s (the third of the
runs that ended by 14:06:24; the page log was empty). Not reproduced in the next run; cause NOT FOUND. The owner's
instructions say to reload if nothing shows within about 10 s
- **Label:** MEASURED; cause NOT FOUND

**9.4** Seen in the screenshot: the help panel covers the top right of the picture, where a
mirrored right hand appears. Changed (not in any judged run; test mode hides the help): key h hides
or shows it, and it hides by itself after the first grab
- **Label:** SEEN; the change is not tested with a person

## 10. What works, and what does not work yet

**10.1 Works on the rig (MEASURED):** with the head facing the camera, 5 of 5 take-offs and 5 of 5
put-backs in every run without slowdown (P1, N1, V2-P1, V2-N1, V2a-N1, C1); the held glasses'
grab point is drawn 5 px (median, 0.07 eye distances) from the true pinch point, 8 px at the 90th
percentile; no delay of the glasses behind the hand (fitted 0.0 frame): the glasses and the fingers
come from the same camera picture; the page's picture is 1 frame (median) behind a plain video of
the same camera; camera capture to drawn about 46 ms median, 70 ms at the 90th percentile. A hand
resting at the hinge did not take the glasses off in 9 of 10 touch events (one false grab in V2-T1)

**10.2 Does not work yet (MEASURED unless marked):**
- **Speed:** 21 to 24 pictures a second on this laptop at best (limit 25), 13 to 19 later in the
  session; 5.5 to 12 with Chrome's 4x slowdown (limit 15). Both trackers run on every picture:
  face 15 to 16 ms, hand 13 to 14 ms on the graphics chip. Not tried: running the hand tracker
  every other picture while no hand is near the face, running the trackers off the page's main
  thread (a worker), smaller pictures for the trackers
- **Pinch reading next to the face:** with the head turned 15 degrees, the hand tracker read a
  fully closed pinch as open next to the face (R1) and at the picture's edge (R2): 0 of 5 and 3 of 5
  take-offs worked. Change B (do not trust "open" until the glasses have been away) did not fix
  it. Not tried: ignoring readings while the hand touches the picture's edge; asking for 2 open
  pictures before arming as well as before letting go; a pinch measure from more points than the
  two fingertips
- **A single picture can arm a grab:** in V2-T1 one misread "open" picture let a resting,
  already-pinched hand take the glasses off
- **Hidden thumb:** a pinch the camera cannot see cannot be read (5.2): the first test hand pose,
  thumb behind the hand, read 0.45 closed
- **Held glasses over-turn** at the far point (SEEN in V2-R2's sheet): the hand-turn estimate
  turns them almost edge-on (JUDGEMENT on the cause)
- **Drawing (JUDGEMENT, from how it is built):** the hand is always drawn in front of the glasses
  (a finger behind the arm is not handled); the finger outline is made of spheres and tubes on 21
  points, so edges are approximate; no shadow of the frame on the face; no lens bending of the
  view; the arms are not hidden by ears or hair; one hand only; the frame size comes from an
  assumed 63 mm eye distance; glasses let go away from the face float where they were let go
- **Start:** about 27 MB to load; 3.6 to 4.5 s of tracker warm-up before the camera opens on this
  laptop; one start in four showed no picture (9.3)
- **Not tested at all:** a real person (the owner will try it), a real webcam, a phone, dim light,
  another browser, a cheap PC (only Chrome's slowdown)

## 11. How to run it (for the owner)

One command, in PowerShell (from any folder):

```
powershell -NoProfile -ExecutionPolicy Bypass -File "E:\hare krishna\stratup\try-ON\scripts\proto\start-gesture-tryon.ps1"
```

It starts the small server in its own window and opens the page. If the browser does not open,
open this address in Chrome:

```
http://127.0.0.1:8792/
```

Allow the camera. How to use it:
- Look at the camera; the glasses appear on your face
- Bring thumb and index, held apart, to the side of the frame near the hinge (beside your eye); a
  white ring shows it is ready. Keep thumb and index where the camera can see them
- Pinch (close thumb and index): the ring turns green and the glasses are in your fingers
- Pull: the glasses come off and follow your hand
- Bring them back to your eyes and open your fingers: they go back on
- Open your fingers away from the face: they stay there; pinch them again to pick them up
- Good light helps; face the camera (a turned head is the weak case, section 10). Key d shows the
  tracking points; key h hides the help. If no picture shows within about 10 s, reload the page
- Numbers top left: pictures a second, face, hand and whole-picture milliseconds, camera to drawn

Options in the address (after `index.html?`, joined with `&`): `hold=0` (version 1 let-go rule),
`early=0` (version 1 picture loop), `delegate=CPU` (trackers on the processor), `hd=1` (ask the
camera for 1280x720), `mirror=0`, `smooth=0`, `debug=1`. Example:
`http://127.0.0.1:8792/app/index.html?hd=1`

To stop: close the window titled "try-ON gesture prototype server (port 8792)". Nothing is sent
anywhere: the camera picture stays in the browser on this PC.

The rig tests: `scripts/rig/README.md`, section "Prototype: hand-gesture glasses".

## 12. Files

- Page: `scripts/proto/gesture-tryon/` (`index.html`, `app.js`, `gesture.js`, `glasses.js`,
  `check-frames.html`); server `scripts/proto/serve.js`; start `scripts/proto/start-gesture-tryon.ps1`
- Tests and tools: `scripts/proto/` (`run-rig-test.js`, `run-tests.ps1`, `lists/judged.txt`,
  `lists/judged-v2.txt`, `analyze_gesture_run.py`, `test-gesture.mjs`, `make_synthetic_run.py`,
  `check-frames.js`, `check_pinch_video.py`, `live-mode-check.js`, `probe-page.js`,
  `print-pinch-timeline.mjs`, `show_summary.py`, `show_log.py`, `show_check.py`, `find-mediapipe.ps1`)
- Rig videos: `scripts/rig/web/render-pinch.html`, `scripts/rig/web/pinch-scene.js`,
  `scripts/rig/make-pinch-videos.js`; videos in `results/rig/videos/head-v3-pinch/`,
  `head-v3-pinch-turn/`, `head-v3-pinch-turn-r/`, `head-v3-touch/` (484 MB each, kept for re-runs)
- Results: `results/proto/gesture-tryon/<run>/` (`run.json`, `page-log.json`, `summary.json`,
  `frames.csv`, `sheet.png`), `checks/` (still-frame checks), `live-check/`
- Downloads: `work/downloads/mediapipe-tasks-vision-1.3.0/`, `work/downloads/face-landmarker/`
  (recorded in `work/downloads/RECORD.md`)
- Logs: `logs/find-mediapipe-20261211-122329.txt`, `logs/proto-server.log`,
  `logs/proto-tests-judged-20261211-133427.log`, `logs/proto-tests-judged-v2-20261211-134611.log`,
  `logs/proto-run-<run>.log`, `logs/make-pinch-videos-*.log`
- Deleted after use (rule 18): the Chrome profiles of the runs (26 folders), the screenshots of
  every run except V2-P1 (`work/proto/V2-P1/shots/`, kept for a checker), the trial render folders
- At 14:09:38 I stopped the two servers I had started (the prototype server and the rig server,
  which I had restarted at 13:22 after it had been stopped); no test Chrome was running. The
  owner's start command starts the prototype server again. The finished batch windows are left
  open for him to close

FINISHED 14:09
