# r18: prototype version 3, taking the virtual glasses off and putting them on by hand

Started 2026-12-11, 14:18 (clock). Prototype engineer r18.

The owner's goal: "real and fast is matter, how fast everything synchronize and how real it feel".

Versions 1 and 2 were built by r17 (`docs/research/r17-prototype-hand-gesture-glasses.md`).
Version 2 failed 4 of its 8 limits written before the runs (count corrected after the checker's
reading, passed on by the lead at 14:32): L2 (the head turned 15 degrees), L3 (one false take-off
in the touch-only video), L7 (speed on this laptop) and L8 (speed with Chrome's 4x slowdown, 4.65
to 12.36 pictures a second in every slowed run). This file is version 3: fix L2, L3 and L7, keep
what passes, and measure the load size. L8 is no longer judged (section 1.3).

**Answer in short (written at the end, 15:34):** on rendered test videos only, and for ONE
hard-coded pinch (not the owner's natural handling of glasses).
- **Version 3** (6.8): L1 PASS, L3 PASS (0 take-offs in a new touch-only video; version 2 had one),
  L6 PASS; L2 FAIL (a new 20-degree video with the pull toward the camera: 1 of 5; the other new
  20-degree video, hand at the picture's edge, 5 of 5), L4 FAIL (sync at the picture's edge, 90th
  percentile 29 px), L5 FAIL (in the toward-the-camera video), L7 FAIL by about 1 ms (25.7 to 26.1
  pictures a second, whole picture 33.6 to 34.1 ms, limit 33). The misread pinch next to the face is
  fixed by reading it from three cues (the tracker's 3D points were the weak part)
- **Version 3.1** (6b.5; the hand's size in the picture also counts as a pull): L1, L2, L3, L6, L7
  PASS on its runs; L4 FAIL (the edge video again, 29 px), L5 FAIL (2.4 frames in the straight
  toward-the-camera video, where the glasses leave the face only about 0.7 s into the pull). Its L7
  pass is the machine's state, not the code: this laptop ran the same page at 8 to 28 pictures a
  second today
- **Speed ideas:** only the gate helped (+0.9 and +1.4 pictures a second); the hand tracker in its
  own thread, a smaller hand picture and the processor did not. Glasses, fingers and picture still
  come from the same camera picture; the glasses now move with the fingers 0 to 4 frames after a pull
  starts (version 3 without change C: 8 to 9)
- **Load:** 27.7 MB before the first glasses as served; 19.9 MB with the hand model loaded later
  (first glasses 3.0 s instead of 4.6 to 6.0 s, but the picture then froze 2.9 s); 7.9 MB after
  gzip. The 5 MB target is out of reach with MediaPipe's runtime (4.24 MB after gzip) and its face
  model (3.33 MB)
- **Not checked:** a real person, a real webcam, the normal page's behaviour (both normal-mode tries
  were INVALID: window minimized)

A wording note for every "capture to drawn" number here and in r17: the page's clock stops right
after its drawing call, so it is the time from the camera picture's capture to the end of the
page's drawing; the screen's own delay is not in it.

**What this prototype is, and what it is not (the owner's correction, 2026-12-11 14:40, passed on
by the lead, his words):** "this is not hardcode only do it should be normal hand gesture how human
interacting with eye spec or glasses they touch same like that". What is built and tested here is
ONE hard-coded gesture: a pinch of thumb and index at the frame's hinge, pull, bring back, open.
The natural ways people handle glasses are NOT built and NOT tested: taking them off with one or
two hands at the arms or at the front, pushing them up the nose with one finger, adjusting them at
the side, putting them back on with both hands. So nothing here shows "the owner's idea working";
it shows how one narrow version of it behaves on rendered test videos.

No tables in this file (the owner's wish). Labels: MEASURED (a number from a script), SEEN (a
picture I opened), JUDGEMENT (my reading).

## 1. Steps, as they happen

**1.1** 14:18: read the r17 write-up whole, `memory/nexa-4-mistakes-not-to-repeat.md`,
`memory/already-on-this-pc.md`, `memory/no-tables-in-documents.md`. `CLAUDE.md` is loaded.
Then the code: `scripts/proto/gesture-tryon/` (`app.js`, `gesture.js`, `glasses.js`,
`index.html`), `scripts/proto/` (`serve.js`, `run-rig-test.js`, `run-tests.ps1`,
`analyze_gesture_run.py`, `test-gesture.mjs`, `show_summary.py`, `start-gesture-tryon.ps1`,
`lists/judged-v2.txt`), the rig's `cdp.js`, `web/pinch-scene.js`, `web/render-pinch.html`,
`make-pinch-videos.js`, `hand/cpu_now.ps1`, and `scripts/rig/README.md` whole

**1.2** 14:19: nothing of the earlier agents still runs (no node, no test Chrome); free memory
2,627 MB; the processor 41% busy at that moment (Windows' own figure, one reading)
- **Label:** MEASURED

**1.3** 14:20, the owner's decision, passed on by the lead (his words): "it is not require this
type of things we are not making application -> Never tried on a phone or a cheap PC, and never in
dim light." So limit L8 (Chrome's 4x slowdown, at least 15 pictures a second) is REMOVED by the
owner's decision, not because of any result. No phone, cheap-PC or dim-light work is done here. The
4x numbers r17 measured stay on record in r17's file and are not judged

**1.4** Can MediaPipe run in a Web Worker (needed for idea "the two trackers do not block the same
picture")? Read in `vision_bundle.mjs`: it loads its WASM loader with `importScripts` when that
exists (a classic worker), else with a script tag (the page); with the graphics chip it draws on
an `OffscreenCanvas`, which Chrome has in workers. So a classic worker that loads the bundle with
`import()` should work. (Tried afterwards, 3.1: it works)
- **Label:** JUDGEMENT (from reading the code)

## 2. Pass limits for version 3 (written 14:22, before any run of version 3)

**2.1 The limits are r17's L1 to L7, unchanged** (r17 write-up section 4.0). L8 is removed by the
owner's decision (1.3).
- **L1 grabs:** `head-v3-pinch`: 5 of 5 grabs worked and 5 of 5 put back
- **L2 turned head:** at least 4 of 5 grabs and 4 of 5 put back, judged on NEW turned-head videos
  made after the version 3 changes are written (2.3)
- **L3 false grabs:** 0 grabs in the touch-only events (judged on a NEW touch-only video, 2.3);
  and 0 false grabs in every pinch video
- **L4 in sync:** distance drawn grab point to true pinch point while HELD: median 12 px or less
  and 90th percentile 25 px or less
- **L5 delay:** the fitted delay of the glasses behind the hand between -0.5 and +0.5 frame
- **L6 picture delay:** median 2 frames or less later than the plain video of the same camera
- **L7 speed:** at least 25 worked pictures a second, whole picture median 33 ms or less, on this
  laptop with no slowdown, on `head-v3-pinch` (with and without screenshots)
- **Label:** JUDGEMENT (r17's limits, copied without change)

**2.2 Definitions:** as r17 section 3.3, with one addition, needed because of change 3 of the
brief (the glasses leave the face only when the closed pinch moves away). Version 3 gets a state
GRIP: the pinch is closed on the hinge and the glasses still sit on the face, as a real frame does
until it is pulled. For "grab worked" (HELD in at least 90% of the pictures between 10 frames after
the true grab and the true release) GRIP counts as held, because the fingers hold the frame there.
The event "grab" is logged when the glasses leave the face (HELD starts); a "false grab" is such a
grab outside an event's span, and in a touch-only video every grab is false. GRIP entries in the
touch videos are counted and reported as well, but a GRIP does not take the glasses off. "In sync"
(L4, L5) is measured on HELD pictures only, as before
- **Label:** JUDGEMENT (written before the runs)

**2.3 Which video judges what.** The pinch-reading and take-off changes will be designed by looking
at logs of the four old videos (`head-v3-pinch`, `head-v3-pinch-turn`, `head-v3-pinch-turn-r`,
`head-v3-touch`), so those become design cases. New videos are rendered only after the changes are
written, with the rig's renderer and the free WebXR hand: two turned-head pinch videos at another
angle (20 degrees, one each way) and other hand paths, and a new touch-only video (head turned,
another resting place and way of leaving). L2 and L3 are judged on those. L1 stays on
`head-v3-pinch` as written; since that video is also design data, a fresh straight pinch video
with another hand path is run as well, and its result is reported beside L1
- **Label:** JUDGEMENT (written before the runs)

**2.4 The machine's load:** every run records the processor load of the whole machine each second
(from Node's `os.cpus()`), and before each run the 5 programs that used the most processor time in
3 s (the owner's own programs may be running). A speed result under a busy machine says so. A run
whose page was ever hidden or whose window was minimized is INVALID and is repeated (r15's guard,
kept in `run-rig-test.js`)
- **Label:** JUDGEMENT (method)

**2.5 Written 14:22 to 14:25 (code, no run yet).** Each speed idea is one address option of the
page, off by default, so that each can be measured alone against the version 2 page:
`handworker=1` (new file `gesture-tryon/hand-worker.js`: the hand tracker in its own thread,
started before the face tracker on the same camera picture; the page waits for both results before
it draws), `gate=1` (hand tracker on every other picture while the glasses are on the face and no
hand was seen in the last 3 looks), `handin=W` (the hand tracker gets the picture scaled to W pixels
wide), `fdel=` / `hdel=` (GPU or CPU per tracker), `lazyhand=1` (the hand model is loaded after the
first glasses are drawn), `lmlog=1` (log the 21 hand points of every picture). The page now also
records the time the first glasses were drawn and the bytes it loaded before that (the browser's
Resource Timing, page and hand thread). `run-rig-test.js` records the machine's load,
`run-tests.ps1` the top 5 programs before each run, `analyze_gesture_run.py` prints both and counts
GRIP as held (2.2); the new script `machine-state.ps1` reads the processor clock, power, the graphics
chip's users and the processor's users (read only)

## 3. Smoke runs (14:25 to 14:33; short, 10 or 20 s, not judged)

**3.1 The hand thread works** (14:25, `smk3-worker`): the hand tracker started in its worker, the
glasses came off and went back on in the first event, 0 loop errors
- **Label:** MEASURED

**3.2 But the whole machine is now about 2 to 3 times slower than in r17's best runs.** The version
2 page as it was (`smk5-base`, 14:28, 10 s): 8.1 pictures a second, face 53.7 ms, hand 47.9 ms,
whole picture 100.3 ms (median). r17 had 21 to 24 a second with face 16 ms and hand 13.5 ms at
13:34 to 13:52, and saw the slowdown begin at 13:57 (r17 section 8.7). A 20 s run at 14:32
(`smk8-base-diag`): 11.8 a second, face 42.6 ms, hand 30.9 ms, whole picture 76.1 ms
- **Evidence (machine state, `machine-state.ps1`):** 14:29:32, between runs: processor at 152% of
  its base clock, on mains power, 100% charged; the graphics chip's 3D users: Windows' desktop
  (dwm) 12.4%, AnyDesk 9.6%, VS Code 8.8%; most processor time in 3 s: Task Manager, VS Code,
  AnyDesk (each under 0.6 s). 14:32:41, in the middle of `smk8`: processor at 88.3% of its base
  clock, Chrome 22.6% of the graphics chip. 14:33:35, idle: 89.5% of base clock, 55% of the
  maximum frequency; Windows' power plan "Balanced"; thermal zone 60.9 C. Machine busy (all cores)
  before the smoke runs 10 to 22%, during them 30 to 56% (median of each run)
- **Label:** MEASURED; the cause of the slowdown is NOT FOUND. That the processor ran below its base
  clock during a run is one reading, which points at a power or heat limit but does not prove it.
  AnyDesk and VS Code are the owner's programs; nothing of his was closed or changed

**3.3 What the smoke runs showed about the ideas (10 s each, back to back, the slow state):**
- Both trackers on the graphics chip, hand in its own thread (`smk3`, 14:25): 10.7 a second, face
  69.7 ms, hand 67 ms in its thread, whole picture 76.6 ms. Each tracker got much slower (they
  fight over the one graphics chip), but the whole picture was still shorter than one after the
  other (`smk5` 100.3 ms)
- Face on the graphics chip, hand on the processor in its thread (`smk4`, 14:27): 6.6 a second,
  whole picture 112.6 ms (hand 110 ms in its thread). Worse
- Both on the processor, one after the other (`smk6`, 14:30): 7.7 a second, 132.6 ms; both on the
  processor, hand in its thread (`smk7`, 14:31): 9.2 a second, 87.3 ms
- **Label:** MEASURED (one 10 s run each, in a drifting machine state: a guide for what to measure
  properly, not a result)

## 4. Design data and the version 3 rules (14:34 to 14:44; NOT judged)

**4.1 Design runs** (batch 14:34:07 to 14:38:45, visible window, log
`logs/proto-tests-v3-design-20261211-143407.log`, all VALID): the version 2 page with `lmlog=1` on
the four old videos, runs `D-pinch`, `D-turn`, `D-turnr`, `D-touch`. Version 2's own outcome in
them, for the record: straight pinch 5/5 grabs and 5/5 put back; turned 0/5 grabs (put back 5/5);
turned the other way 0/5 and 0/5; touch-only 1 false grab (event 4, the hand that arrives pinched,
as in r17's V2-T1)
- **The machine was fast again here:** 27.9, 28.2 and 27.2 pictures a second in the three pinch
  runs (face 13.7 to 15.3 ms, hand 11.9 to 13.8 ms, whole picture 26.6 to 30.3 ms median) and 22.7
  in the touch run, with the unchanged version 2 page. Machine busy (all cores) 19 to 24% median
  during the runs. Ten minutes earlier the same page gave 8.1 (3.2). So on this laptop the speed of
  the same page swings by more than 3 times within minutes; every speed comparison below is made
  back to back
- **Label:** MEASURED

**4.2 How the trackers' hand points read a closed and an open pinch** (`scripts/proto/pinch_cues.py`
on the three pinch design runs; 1,737 pictures with a hand found and a clear truth: closed =
truth closedness 0.9 or more, open = 0.1 or less; "near" = the true pinch point within 1.1 eye
distances of the true hinge)
- **Next to the face, version 2's measure is the weak part:** the 3D tip distance over the palm
  length read 183 of 716 truly closed pictures as open (above 0.42). The other 3D measures were as
  bad (best single cut: 182 to 199 wrong of 1,167). The 2D measure (the smallest of three
  thumb-index point pairs in the picture, over the hand's 2D size) was best: 28 wrong of 1,167
  near the face, 1 of 426 away from it. The index finger's bend (3D angles): 10 wrong of 1,167
  near the face but 21 of 426 away
- So the brief's idea "judge the pinch by distance relative to hand size in 3D (not 2D)" was
  tried and the data says the opposite here: next to the face the tracker's 3D points are what
  goes wrong, the 2D picture points do not
- **Three-way readings** (`scripts/proto/pinch_combo.py`): a vote of three cues, 2D distance (closed
  below 0.33, open above 0.45), 3D distance over 6 hand bones (closed below 0.40, open above 0.50),
  index bend (closed above 55 degrees, open below 45), 2 of 3 decide, else "unsure". Next to the
  face: 0 of 716 closed pictures read open (92 unsure); 10 of 451 open pictures read closed (all
  while the hand was arriving or leaving). Away: no wrong reading. In the touch design run: 0 of 92
  closed read open, 5 of 134 open read closed (arriving, leaving)
- **Label:** MEASURED (on design data). JUDGEMENT: the rig hand has one pose family (its open hand
  keeps a quarter of the closing angles), so the index bend cue may be weaker on real hands; that is
  why it only votes

**4.3 The version 3 rules** (`gesture-tryon/pinch.js` new, `gesture-tryon/gesture.js` option
`v3`, the page's default now; `?v3=0` gives version 2's rules). Frozen at 14:44 (clock), file
fingerprints SHA-256 `D78D2ADB8C26EF33...` (gesture.js) and `70D9B582C55F265E...` (pinch.js)
- **Reading per picture:** the vote of 4.2; a hand within 12 px of the picture's edge or partly
  outside it reads "unsure". An unsure picture changes nothing (the pinch state and the counts of
  closed / open pictures in a row stay as they were)
- **Take-off (false take-off, idea 3 of the brief):** the hand must come from outside the grab zone
  (seen farther than 0.8 eye distances from every grab point, or newly appeared), then read open 2
  pictures in a row inside the zone (ARMED), then closed 2 in a row there: GRIP. In GRIP the glasses
  stay on the face, as a real frame does until it is pulled (ring green, help text "pull to take
  the glasses off"). Only when the pinch point has moved 0.3 eye distances (about 21 px) from where
  it closed, with the pinch still closed (or unsure), do the glasses leave with the hand (HELD,
  event "grab", the 150 ms slide into the fingers as before). GRIP ends without a take-off after 3
  open pictures in a row or 5 looks without the hand
- **Held:** as version 2 (let go after 2 open pictures in a row; "open" not trusted before the
  glasses have been away from the face); unsure pictures do not count; a hand last seen within 40
  px of the picture's edge has gone out of view, so the held glasses wait up to 60 looks (about
  2 s) for it, instead of 15
- **Two rules changed after the design replay (4.4), before the freeze:** (1) at first a GRIP that
  was cancelled needed a new approach from outside; in `D-turn` event 3 a 2-picture false GRIP
  while the open hand was still arriving then blocked the real pinch that followed, so now a
  cancelled GRIP keeps the approach, and only a take-off uses it up. (2) the out-of-view wait: in
  `D-turnr` event 2 the hand left the picture at the far point for 17 looks, the glasses were put
  down at the edge (FREE), and events 3 to 5 then found them lying there
- **Label:** JUDGEMENT (rules); MEASURED (the cases that led to the changes)

**4.4 Checks of the rules before any judged run**
- **Node tests** (`node scripts\proto\test-gesture.mjs`): 22 of 22 pass, 12 for version 2 (kept)
  and 10 new for version 3 (a normal grip-pull-put-on; touch with a misread closing during a rub;
  arriving pinched with one open misread; a KNOWN LIMIT case: arriving pinched with TWO open
  misreads in a row and leaving pinched does take the glasses off; unsure readings at the edge
  while held; grip then open without a pull, then a new pinch and pull; grip and hand lost; a pull
  read unsure next to the face; the hand out of the picture for 30 looks while held). Three
  failures on the way were faults of my test, not of the rules: two expected picture numbers I had
  worked out wrong (corrected to the first picture 21 px from the grip point) and one index range;
  one was a real fault, fixed: the arming memory of 20 pictures outlived a GRIP, so a re-grip came
  without a new open reading (now cleared at each GRIP)
- **Replay of the design runs' hand tracks through the rules in Node** (`replay-gesture.mjs`,
  `replay-design.ps1`; face grab points from the truth, so an approximation): version 2's rules
  gave 5/5 grabs straight, 0/5 turned, 1/5 turned the other way, 1 false grab in the touch run
  (close to the real runs in 4.1, which supports the replay); version 3's rules gave 5/5 grabs and
  5/5 put back in all three pinch runs and 0 grabs in the touch run
- **Label:** MEASURED. These are the videos the rules were designed on, so they judge nothing; the
  judging is on the new videos (2.3)

**4.5 The new judging videos** (rendered after the rules were frozen; batch started 14:44:22 in a
visible window, log `logs/make-pinch-videos-20261211-144422.log`; settings written between clock readings 14:33:35 and 14:37:40 in
`scripts/rig/web/pinch-scene.js` `MOTION_SET`, before any version 3 run, and not changed since):
- `head-v4-pinch-turn20`: head turned 20 degrees (the pinched right temple toward the camera), the
  pull mostly toward the camera (direction outward -0.25, down -0.15, toward the camera 0.95), 15 cm,
  the hand turning -20 degrees
- `head-v4-pinch-turn-r20`: head turned 20 degrees the other way, the pull outward and toward the
  camera and a little up (-0.6, +0.05, 0.8), 16 cm, the hand turning +25 degrees
- `head-v4-pinch-p2`: head facing the camera, the pull more downward (-0.35, -0.6, 0.72), 18 cm,
  hand turning 10 degrees (the fresh straight video beside L1)
- `head-v4-touch`: touch only, head turned 12 degrees, the hand comes from the side and below
  (-3.0, -4.5, 1.2 head units from the hinge) and rests 5 mm higher and 10 mm further back than the
  hinge, along the arm, with a rub 1.5 times larger; events 1 to 3 fingers apart, 4 and 5 arriving
  pinched
- Same timing as the r17 videos (events at 3, 9, 15, 21, 27 s), same head, room, light and noise
- **Checked:** `head-v4-pinch-turn20`: 1,050 of 1,050 frame codes read right
  (`check_pinch_video.py`); its sheet of event 1 (`results/rig/videos/head-v4-pinch-turn20/sheet-event1.png`)
  looked at: the head turned, the hand rising from below to the outer corner of the right eye,
  closing, coming toward the camera (larger), back, opening, leaving
- `head-v4-pinch-turn-r20` and `head-v4-pinch-p2`: 1,050 of 1,050 codes right each. Sheets of
  event 1 looked at: in `turn-r20` the head is turned the other way and at the far point (frames 150
  to 180) the hand and forearm are at the picture's left edge, the pinch close to the edge (a hard
  case: the reading there is "unsure" by the rule); in `p2` the hand is pulled down to the bottom
  left and comes back
- **Label:** MEASURED (codes) and SEEN (sheets); the touch video is checked in 5.1

**4.5b A second rule slip of mine:** at 14:46:48 to 14:48:13 I ran a foreground wait on the render
batch while the background waiter on the same batch was still armed (two waiters on one job; NEXA
rule). It ended by itself at 14:48:13 and changed nothing

**4.6 One rule slip of mine:** between clock readings 14:41:18 and 14:44:01 I read
the machine load of the four design runs with a `python -c` holding two statements joined by `;`,
which the brief forbids. It changed no result. From here on, files only
- **Label:** MEASURED (what happened)

## 5. Speed: one change at a time (method written between clock readings 14:48:40 and 14:48:53, before the speed runs)

**5.0 How each speed idea is judged.** List `scripts/proto/lists/v3-speed.txt`: on `head-v3-pinch`,
no screenshots, the version 3 rules on in every run; five settings, each adding ONE change to the
one before: (1) nothing (all trackers on the page, one after the other, both on the graphics chip),
(2) + hand tracker in its own thread, (3) + gate (hand tracker every other picture while the
glasses are on the face and no hand was seen in 3 looks), (4) + hand tracker input 320 px wide,
(5) setting 3 with both trackers on the processor instead. The block of five runs twice (a, b), so
that each pair is close in time. A change is KEPT when it gives more worked pictures a second than
the setting before it in BOTH blocks and does not break the grabs or the sync of that run;
otherwise it is dropped. The version 3 page's defaults are then set to the kept changes, and the
judged runs (section 6) use those defaults
- **Label:** JUDGEMENT (method, before the runs)

**5.0b** Speed batch started 14:49:33 in a visible window (log
`logs/proto-tests-v3-speed-20261211-144933.log`), one waiter on it. Free memory before it 2,755 MB.
The fourth new video (`head-v4-touch`) rendered at 14:49:20; its sheet of event 1 looked at: the
head turned a little, the hand comes from the lower left and rests open across the outer corner of
the right eye, rubs, and leaves down (SEEN). Its frame codes are checked after the speed batch (a
480 MB read would disturb the speed runs)

**5.1 Speed block a (runs from 14:49:38; numbers from each run's `summary.json`, `speed_rows.py`)**
- `SP-a1-base` (version 3 rules, trackers one after the other on the page, both on the graphics
  chip): 25.69 pictures a second, whole picture 33.4 ms median; face 16.9 ms, hand 15.0 ms; 5/5
  grabs, 5/5 put back, 0 false; machine busy 17% before, 19% during. (The version 3 rules on the
  r17 straight video in a real Chrome run: 5/5 and 5/5)
- `SP-a2-worker` (+ hand tracker in its own thread): 24.03 a second, whole picture 31.3 ms; face
  28.5 ms and hand 28.9 ms in its thread: both on the one graphics chip at the same time, each
  nearly twice as slow; fewer pictures a second than a1
- `SP-a3-worker-gate` (+ gate): 27.23 a second, whole picture 26.0 ms; the hand tracker ran on 82%
  of the pictures; 5/5, 5/5, 0 false
- `SP-a4-worker-gate-in320` (+ hand tracker input 320 px wide): 27.22 a second, whole picture 27.6
  ms: no gain over a3; 5/5, 5/5, in sync 5.55 px median
- `SP-a5-worker-gate-cpu` (setting a3 with both trackers on the processor): 23.51 a second, whole
  picture 26.7 ms; face 17.4 ms on the page, hand 26.7 ms in its thread; fewer pictures than a3
- **Label:** MEASURED (one run each so far; block b repeats them)

**5.2 Speed block b (runs from 14:55:30)**
- `SP-b1-base`: 26.61 a second, whole picture 31.4 ms median (face 15.6, hand 14.4); 5/5, 5/5, 0
  false; machine busy 11% before, 14% during. So in this machine state the page WITHOUT any speed
  change already meets L7's numbers (at least 25 a second, 33 ms or less) in this run; in a1, six
  minutes earlier (14:49:38), it missed by 0.4 ms (33.4 ms)
- `SP-b2-worker`: 25.75 a second (b1: 26.61), whole picture 29.1 ms; face 26.9 ms and hand 26.9 ms
  in its thread. **The hand thread is DROPPED:** fewer pictures a second than the setting before it
  in both blocks (24.03 against 25.69, 25.75 against 26.61). Why (JUDGEMENT from the numbers): both
  trackers use the one graphics chip; side by side each takes almost twice as long, so nothing is
  won; the processor version (a5, smk4, smk7) was slower still
- `SP-b3-worker-gate`: 26.74 a second, whole picture 26.8 ms, hand tracker on 82% of pictures; more
  than b2 (as a3 was more than a2), but no more than b1 without either change
- `SP-b4-worker-gate-in320`: 27.14 a second, whole picture 27.2 ms; more than b3 here, but not in
  block a (27.22 against 27.23). **The smaller hand input is DROPPED** by the rule of 5.0 (it must
  win in both blocks)
- `SP-b5-worker-gate-cpu`: 22.67 a second (a5: 23.51), whole picture 27.6 ms; fewer than b3 in both
  blocks: **both trackers on the processor is DROPPED**. Graphics chip vs processor per tracker was
  also tried in the smoke runs (3.3: face on the graphics chip with the hand on the processor in
  its thread, 6.6 a second, the worst); not run again in full
- Every run of both blocks: 5/5 grabs, 5/5 put back, 0 false grabs, in sync 5.2 to 5.9 px median;
  machine busy 3.5 to 17% before and 14 to 27% during the runs (median); all VALID
- **Label:** MEASURED
- **What the start of a pull costs (seen in these runs' event numbers, straight video, design
  data):** with the version 3 rules the glasses left the face 16 to 17 frames after the true pinch
  closed (SP-a3), that is 8 to 9 frames (0.27 to 0.30 s) after the hand began to pull; until then
  the fingers moved away from the hinge and the glasses stayed on the face. This is the price of
  "pull 0.3 eye distances before the take-off". The sync limits (L4, L5) do not see it, because
  they start 5 frames after the take-off
- **Measured directly** (`scripts/proto/pull_start.py`: frames from the true pull start to the
  first picture whose drawn glasses moved 3 px): version 3 rules, straight video, median 8 (SP-a1),
  9 (SP-a3), 9 (SP-b1) frames, single events 8 to 11; version 2 rules (D-pinch): median 0 (the
  glasses were already in the fingers before the pull)
- **Label:** MEASURED

**5.2b A second speed list, because the hand thread was dropped.** The list of 5.0 measured the
gate and the smaller hand input on top of the hand thread. With the thread dropped, both are
measured again without it (`lists/v3-speed2.txt`, written 14:52, before any of its runs): base,
+ gate, + hand input 320 px, the block twice, same rule as 5.0. Started 15:01:29 (visible window,
log `logs/proto-tests-v3-speed2-20261211-150129.log`), with change C (5.3) in every setting
- `SQ-a1-base`: 26.56 a second, whole picture 31.8 ms (face 15.65, hand 14.3)
- `SQ-a2-gate`: 27.42 a second, whole picture 31.6 ms, hand tracker on 82% of pictures
- `SQ-a3-gate-in320`: 26.86 a second, whole picture 32.5 ms; the hand tracker was not faster on the
  smaller picture (14.8 ms; the scaling itself costs time); fewer pictures than a2: the smaller hand
  input is dropped here too (machine busy 22% before this run, 26% during)
- `SQ-b1-base`: 25.11 a second, whole picture 34.4 ms (machine busy 22% before, 33% during: the
  busiest of these runs)
- `SQ-b2-gate`: 26.54 a second, whole picture 32.7 ms. **The gate is KEPT:** more pictures a second
  than the setting before it in both blocks (27.42 against 26.56, 26.54 against 25.11), grabs and
  sync unchanged (5/5, 5/5, 0 false, 5.3 px). It is now the page's default (`gate=0` switches it off)
- `SQ-b3-gate-in320`: 26.69 a second, whole picture 32.4 ms (b2: 26.54); in block a it lost
  (26.86 against 27.42), so the smaller hand input stays dropped
- **Change C on the straight design video, all six runs of this list:** 5/5 grabs, 5/5 put back,
  0 false grabs, in sync 5.3 to 5.7 px median
- **Label:** MEASURED

**5.4 Speed, in short:** of the five ideas of the brief, ONE helped by a clear margin in both
blocks: the gate (hand tracker every other picture while the glasses are on the face and no hand is
near), +0.9 and +1.4 pictures a second. The hand tracker in its own thread, the smaller hand input,
both trackers on the processor, and the face on the graphics chip with the hand on the processor
did not. "Glasses, fingers and picture from the same camera picture" is kept in every setting. The
honest bigger finding: on this laptop the unchanged page ran at 8 to 28 pictures a second today
depending on the machine's state (3.2, 4.1), far more than any of these changes moves it
- **Label:** MEASURED (numbers); JUDGEMENT (the reading)

**5.5** The new touch video's frame codes, checked 15:08 after the speed runs: 1,050 of 1,050 right
(`check_pinch_video.py`). Judged batch started 15:08:42 (visible window, log
`logs/proto-tests-v3-judged-20261211-150842.log`), one waiter on its last result file; free memory
2,676 MB, no test Chrome left running before it
- **Label:** MEASURED

**5.3 Change C (written 14:58, after seeing 5.2, before the judged runs):** in GRIP the glasses
move with the closed fingers from the first pixel (they are held), but count as taken off only
after the pull of 0.3 eye distances; if the GRIP is cancelled they go back on the face. Address
option `followgrip=0` switches it off. Designed from the straight design video's runs, so judged
on the new videos only. Applied in `app.js` between clock readings 15:00:18 and 15:00:35, after the
last speed run of 5.0's list had loaded its page; the second speed list (5.2b, started 15:01:29)
runs with it in all its settings
- **Label:** JUDGEMENT (design)
- **First look, on the straight design video** (`SQ-a1-base`, 15:01:35, with change C):
  frames from the pull start to the glasses moving 3 px: 0, 0, 0, 0, 2 (median 0; before C: median
  8 to 9). 5/5 grabs, 5/5 put back, 0 false, in sync 5.47 px median
- **Label:** MEASURED (design video; the new videos judge it in section 6)

**5.0d The batch log lost lines** (found 14:52:55): from 14:50:48 the speed batch's own log
(`logs/proto-tests-v3-speed-20261211-144933.log`) got no new lines, while the runs went on (each
run's own log `logs/proto-run-SP-*.log` and its result folder are complete). At that time my waiter
was reading that log every 10 s, I stopped it, and I watched the same log with `tail -f`. Most
likely a reader of mine held the file when the batch wanted to add a line (cause not proven). I
stopped the watcher between clock readings 14:52:47 and 14:52:55 and wait from then on for the last run's result file
(`wait-for-file.ps1`), which reads no log. The numbers of every run are taken from its own
`summary.json`, not from the batch log
- **Label:** MEASURED (what happened); cause NOT PROVEN

**5.0c A third rule slip of mine:** between clock readings 14:50:15 and 14:50:29, a shell command
of mine held an empty heredoc (`cat >> /dev/null <<'X'`, left over from a draft); it wrote nothing
and changed nothing, but heredocs are forbidden by the brief

## 6. Judged runs of version 3 (list written between clock readings 14:49:37 and 14:50:08, before the runs)

List `scripts/proto/lists/v3-judged.txt`, run with the page's version 3 defaults (rules v3 plus the
speed changes kept in section 5): `V3-P1` (`head-v3-pinch`, screenshots: L1, L3 to L7), `V3-N1` (the
same without screenshots: L7), `V3-J20` and `V3-J20r` (the NEW turned videos: L2, L3 to L6),
`V3-T4` (the NEW touch-only video: L3), `V3-P2` (the NEW straight video, beside L1), the design
cases `V3-dT1`, `V3-dR1`, `V3-dR2` (r17's touch and turned videos: reported, judge nothing), and
`V3-N1-lazy` (the hand model loaded after the first glasses: load size and time)

**6.0a The page's defaults in the judged runs** (set 15:07:38): version 3 rules (frozen 14:44),
change C (glasses move with the fingers in GRIP), the gate ON; hand tracker on the page (no own
thread), full-size picture for it, both trackers on the graphics chip, hand model loaded before
the camera opens (except in `V3-N1-lazy`)

**6.0 How the runs add up to a verdict (written 15:02, before the judged runs):** L2 passes only if
BOTH new turned videos give at least 4 of 5 grabs and 4 of 5 put-backs. L3 passes only if V3-T4 has
0 grabs AND none of the judged pinch runs (V3-P1, V3-N1, V3-J20, V3-J20r, V3-P2) has a false grab.
L4 and L5 must hold in every judged pinch run; L6 in every judged run with screenshots. L7 must
hold in both V3-P1 and V3-N1. The design-case runs are reported and judge nothing. Every run must be
VALID; an INVALID run is repeated

**6.1 V3-P1, the r17 straight pinch video, screenshots on (run 15:08:48 to 15:09:34): L1, L3,
L4, L5, L6 PASS; L7 FAIL by 1.1 ms**
- Grabs 5/5 (GRIP or HELD 100% of the time between grab and release in every event), put back 5/5,
  0 false grabs. The glasses left the face (event "grab") 16 to 17 frames after the true pinch
  closed; with change C they began to move with the fingers 0, 0, 4, 4 and 2 frames after the pull
  began (median 2; `pull_start.py`)
- In sync: 305 held pictures, drawn grab point to true pinch point 5.45 px median (0.078 eye
  distances), 7.98 px at the 90th percentile, 20.14 px at most; fitted delay -0.125 frame
- Picture delay against a plain video of the same camera: 1 frame median (0 to 3), 108 screenshots
- Speed: 26.13 pictures a second (at least 25: yes) but whole picture 34.1 ms median (33 or less:
  no), so L7 FAILS; face 18.8 ms, hand 15.1 ms, hand tracker on 81% of pictures; from the camera
  picture's capture to the end of the page's drawing 49.6 ms median. Machine busy 21.7% before the
  run and 33.4% during it (median; busier than every speed run of section 5, which had 14 to 33%)
- First glasses 5.6 s after the page began to load, 27,750,202 bytes loaded before them (no
  compression; all files, the hand model included)
- **Sheet looked at** (`V3-P1/sheet.png`, events 1 and 3): glasses on the face; the hand arrives;
  at the close the ring is green (GRIP) and the glasses stay on the face; early in the pull they
  have moved a little with the fingers (f134, still GRIP); then in the fingers (HELD), turned with
  the hand and larger as it comes nearer; at the far point (f162) the glasses are turned strongly,
  as r17 saw; back to the eyes, open, on the face. In held pictures the red ring (drawn grab point)
  sits on the green cross (true pinch point)
- **Label:** MEASURED and SEEN

**6.2 V3-N1, the same without screenshots (15:10:00 to 15:10:45): L1, L3, L4, L5 PASS; L7 FAIL by
0.6 ms**
- 25.71 pictures a second, whole picture 33.6 ms median (p90 47.1); face 18.4, hand 14.9 ms; machine
  busy 17.1% before and 32.9% during. 5/5, 5/5, 0 false; in sync 5.37 / 8.2 px; glasses moving with
  the fingers 3, 4, 4, 4, 0 frames after the pull began (median 4)
- A slip of mine in this run: at 15:10:30 I read the machine state (`machine-state.ps1`, 0.67 s
  of processor time in PowerShell over 3 s) while V3-N1 was recording; it can have cost this run a
  little speed. It also showed: processor at 161% of its base clock, Chrome 53.7% of the graphics
  chip, and only 861 MB of free memory during the run (the batch checks for 1.5 GB only before each
  run, with Chrome closed)
- **Label:** MEASURED

**6.3 V3-J20, NEW video, head turned 20 degrees, pull mostly toward the camera (15:11:10 to
15:11:56): L2 FAIL (1 of 5 grabs, 0 of 5 put back), L4 FAIL, L5 FAIL; L3 PASS (0 false), L6 PASS;
L7 FAIL (25.22 a second, 35.0 ms; machine busy 24.5% before, 44% during)**
- What happened in event 1 (`show_timeline.py V3-J20 1`): the pinch was read right (open while
  waiting, closed from 2 frames after the true close: GRIP at frame 122). But the pull goes mostly
  toward the camera: in the picture the pinch point stayed within 0.06 to 0.32 eye distances of the
  hinge for the whole pull (it only grew larger), so the "pull 0.3 eye distances" rule, which
  measures the move in the picture, did not see a pull. The glasses stayed in GRIP on the face for
  the whole way out and only left at frame 170, on the way back. At the true opening, close to the
  face, the open readings were ignored (version 2's rule B: "open" is not trusted before the
  glasses have been away from the face, and in the picture they never were), so the glasses stayed
  on the open hand, went with it as it left, and were put down where the hand was lost (FREE, on
  the cheek). Events 2 to 5 then found the glasses lying there and could not take them from the face
- In sync over the 51 held pictures: 19.12 px median, 30.2 px at the 90th percentile; fitted delay
  2.6 frames (the held glasses trailing the open hand as it left)
- **My own definition flatters this run:** by 2.2, GRIP counts as held, so event 1 counts as "grab
  worked", although the glasses stayed on the face for 32 pictures while the hand was pulled away
  (`pull_start.py` now counts GRIP pictures in the truth phases away, pause and back: V3-J20 event 1
  32; V3-P1 6 to 8 per event, the first quarter second of the pull). The verdict L2 FAIL stands
  either way
- **Sheet looked at** (`V3-J20/sheet.png`): the hand grows large in front of the turned face while
  the glasses stay on the face (GRIP); held on the way back; from event 3 on, the glasses lie small
  and turned on the cheek near the mouth while the hand pinches at the temple again
- **Label:** MEASURED and SEEN. **JUDGEMENT on the cause:** two of my rules assume a pull moves the
  hand across the picture: the take-off distance and rule B's "away from the face" are both
  measured in 2D. A pull toward the camera changes the hand's size, not its place. Not fixed in
  version 3 (this video now judges version 3; a fix would need another new video)

**6.4 V3-J20r, NEW video, head turned 20 degrees the other way, pull outward to the picture's
edge (15:12:21 to 15:13:07): L2 PASS here (5 of 5 grabs, 5 of 5 put back), L3 PASS, L5 PASS, L6
PASS, L7 PASS in this run (27.75 a second, 31.2 ms; machine busy 22% before, 20% during); L4 FAIL
(median 3.77 px but 90th percentile 29.21 px, limit 25)**
- The far point is at the picture's left edge, where version 2 dropped the glasses (r17 V2-R2);
  here they were held through it in all 5 events (the "unsure at the edge" and "wait for a hand
  that left through the edge" rules). The glasses began to move with the fingers 2 to 4 frames
  after the pull began (median 3); left the face 15 frames after the true close; put back 1 to 2
  frames after the true opening
- The 90th percentile of the sync distance is large because at the edge the glasses wait where
  the hand was last read while the true pinch point moves on (JUDGEMENT from the sheet and the rule)
- **Sheet looked at** (`V3-J20r/sheet.png`): at the far point (f156, f167, f517, f526) the glasses
  are held at the left edge but turned almost edge-on, only the arms showing, sticking out to the
  right: the held glasses over-turn with the hand's estimated turn (seen by r17 too, not worked on)
- **Label:** MEASURED and SEEN

**6.5 V3-T4, NEW touch-only video (15:13:32 to 15:14:17): L3 PASS (0 grabs in 5 touch events, and 0
GRIPs); L6 PASS; L7 FAIL (22.13 a second, 34.65 ms; machine busy 20.7% before, 37.7% during)**
- Events 1 to 3 (fingers apart, resting with a rub): the ready ring showed (ARMED), never a GRIP.
  Events 4 and 5 (arriving pinched): never even armed
- **Sheet looked at** (`V3-T4/sheet.png`): the open hand rests across the outer eye with the white
  ready ring; the glasses never move; the pinched hand rests and leaves, the glasses stay
- **Label:** MEASURED and SEEN

**6.6 V3-P2, NEW straight video, pull down and out (15:14:44 to 15:15:29): every limit it can judge
PASSES: grabs 5/5 and put back 5/5 (beside L1), L3, L4 (5.16 px median, 14.09 px 90th
percentile), L5 (0.0 frame), L6 (1 frame), and L7's numbers in this run (27.06 a second, 27.5 ms;
machine busy 13% before, 29% during)**
- The glasses moved with the fingers 0, 0, 0, 3, 3 frames after the pull began (median 0)
- **Sheet looked at** (`V3-P2/sheet.png`): GRIP at the close with the glasses on the face; held
  and turned with the hand at the lower left; back, settle, RETURNING onto the face; the red ring on
  the green cross in held pictures
- **Label:** MEASURED and SEEN

**6.7 Design cases (r17's videos; the rules were designed on them, so they judge nothing)**
- `V3-dT1` (r17's touch-only video, where version 2 took the glasses off once): 0 grabs and 0 GRIPs
  in 5 events (25.45 a second)
- `V3-dR1` (r17's video, head turned 15 degrees toward the camera, where version 2 got 0 of 5):
  5/5 grabs, 5/5 put back, 0 false; in sync 7.28 px median, 16.19 px 90th percentile (23.94 a
  second; machine busy 27% before, 36% during)
- `V3-dR2` (r17's video turned 15 degrees the other way, version 2: 3 of 5): 5/5, 5/5, 0 false; in
  sync 5.81 / 17.85 px (23.7 a second; busy 10% before, 35% during)
- **Label:** MEASURED

**6.8 Version 3 against the limits (by the rules of 6.0)**
- **L1 PASS:** V3-P1 5/5 and 5/5 (also V3-N1 5/5 and the fresh straight video V3-P2 5/5)
- **L2 FAIL:** V3-J20 1 of 5 grabs and 0 of 5 put back (pull toward the camera); V3-J20r 5/5 and 5/5
- **L3 PASS:** V3-T4 0 grabs (and 0 GRIPs); 0 false grabs in V3-P1, V3-N1, V3-J20, V3-J20r, V3-P2
- **L4 FAIL:** V3-J20 (19.12 / 30.2 px) and V3-J20r (3.77 / 29.21 px); passed in V3-P1 (5.45 /
  7.98), V3-N1 (5.37 / 8.2), V3-P2 (5.16 / 14.09)
- **L5 FAIL:** V3-J20 (2.6 frames); passed in V3-P1, V3-N1, V3-J20r, V3-P2 (-0.125 to 0.0)
- **L6 PASS:** 1 frame median in every run with screenshots
- **L7 FAIL:** V3-P1 26.13 a second but 34.1 ms, V3-N1 25.71 a second but 33.6 ms (limit 33 ms);
  the machine was 33% busy during both (more than in any speed run of section 5). In this batch
  V3-J20r (31.2 ms) and V3-P2 (27.5 ms) met the numbers
- **L8:** removed by the owner (1.3)
- Against version 2: L2 was 3/5 on one turned video, now 5/5 on the edge case but 1/5 on the pull
  toward the camera; L3 is fixed on the new touch video; L7 failed by more (21 to 24 a second)
- **Label:** MEASURED

## 6b. Version 3.1: a pull toward the camera (plan written 15:16, before its code and its runs)

**6b.0 Why:** V3-J20 failed L2 because the take-off distance and rule B's "away from the face" are
measured in the picture only (6.3). Version 3.1 adds the hand's size in the picture (perimeter of
the palm triangle wrist, index knuckle, little-finger knuckle; 2D): a GRIP becomes a take-off when
the pinch point moved 0.3 eye distances in the picture OR the hand's size changed by a factor of
e^0.2 (22%) or more since the GRIP; and held glasses count as away from the face (for rule B and
for putting them back) when the size differs from the GRIP size by that much. The 0.2 is chosen on
design data (`scripts/proto/hand_size_noise.py`, design runs D-*): a resting hand's size changed by
up to 0.142 (ln of the ratio) in the touch run, a still pinch by up to 0.059, and the far point of a
pull by 0.31 to 0.51. Option `depth=0` switches 3.1 off. Node tests v3.1-1 (pull toward the camera)
and v3.1-2 (a resting hand whose size wobbles 12%) were written before the code
- **Label:** JUDGEMENT (design); MEASURED (the design numbers)

**6b.1 Which runs judge 3.1** (list `scripts/proto/lists/v31-judged.txt`, same limits L1 to L7):
two NEW videos rendered after the 3.1 code, pulls mostly toward the camera at other head angles
(`head-v5-pinch-turn10z`: head turned 10 degrees, pull straight toward the camera and a little
down, 14 cm; `head-v5-pinch-turn-r12z`: turned 12 degrees the other way, toward the camera, a little
out and up, 15 cm) for L2 (both must pass); `head-v4-pinch-turn-r20` and `head-v4-touch` again (they
judged version 3 and were not used to design 3.1); `head-v3-pinch` with and without screenshots
(L1, L7). V3-J20's video is now a design case for 3.1 and judges nothing
- **Label:** JUDGEMENT (written before the runs)

**6b.2 The 3.1 code** (written 15:19:38 to 15:20:03, after the version 3 judged batch's last run
had loaded its page): `gesture.js` (settings `depthPull`, `moveZ` 0.2; the GRIP size; the take-off
and "near the face" tests use it), `app.js` (passes the 2D palm size; `?depth=0` switches 3.1 off).
Node tests: 24 of 24 pass (the v3.1-1 test first failed because it ended before the 130 ms slide
back onto the face was over; 6 pictures without a hand were added to the test). Replay of the
design runs with 3.1: 5/5 and 5/5 in the three pinch runs, 0 grabs in the touch run (these replays
replaced the version 3 replay files `RP-v3-*`; the version 3 replay numbers are in 4.4). Frozen at
15:20:28 (clock): SHA-256 `A5C69FFA038D5D14...` (gesture.js), `70D9B582C55F265E...` (pinch.js,
unchanged), `E649A61DEBB38AB7...` (app.js)
- **Label:** MEASURED

**6b.3 The 3.1 judging videos** (render started 15:20:53 after the freeze, visible window, log
`logs/make-pinch-videos-20261211-152053.log`): `head-v5-pinch-turn10z`: 1,050 of 1,050 codes
right; its event-1 sheet looked at: head turned about 10 degrees, the hand pinches at the temple
and comes toward the camera (growing) while staying at nearly the same place in the picture, then
goes back and leaves (SEEN). `head-v5-pinch-turn-r12z`: 1,050 of 1,050 codes right; sheet looked
at: head turned the other way, the hand pulls out to the picture's left edge and somewhat toward
the camera (more sideways in the picture than I meant when I chose the direction), back, leaves
- 3.1 judged batch started 15:23:38 (visible window, log `logs/proto-tests-v31-judged-20261211-152338.log`),
  one waiter on its last result file; the rig server stopped again at 15:23:34; free memory 2,562 MB
- **Label:** MEASURED and SEEN

**6b.4 Version 3.1 judged runs**
- `V31-J10z` (NEW, head turned 10 degrees, pull straight toward the camera; 15:23:45 to 15:24:30):
  **L2 PASS (4 of 5 grabs, 4 of 5 put back)**, L3 PASS (0 false), L4 PASS (5.97 / 12.28 px), L6
  PASS (1 frame), L7's numbers met in this run (28.18 a second, 30.8 ms; busy 11% before, 21%
  during); **L5 FAIL** (fitted delay 2.4 frames). The take-off came 29 to 32 frames after the true
  close, about 0.7 s into the 1 s pull: the glasses stayed on the face (GRIP) for 21 to 23 pictures
  per event while the hand came toward the camera, and only then jumped into the fingers. Event 1
  failed: right after the take-off the tracker lost the large near hand for 15 looks, and the
  glasses were put down (FREE)
- **Sheet looked at** (`V31-J10z/sheet.png`): GRIP with the glasses on the face while the hand grows
  in front (f135, f498); then held and drawn larger with the near hand (f157, f168, f515, f525);
  in event 1 the put-down glasses lie FREE almost where they sat, a little off the eyes (f187 to f225)
- `V31-Jr12z` (NEW, head turned 12 degrees the other way, pull out and toward the camera; 15:24:56
  to 15:25:41): **L2 PASS (5 of 5, 5 of 5)**, L3 PASS, L4 PASS (5.59 / 6.74 px), L5 PASS (-0.125
  frame), L6 PASS (2 frames, at the limit); **L7 FAIL: 15.87 a second, 59.2 ms** (face 34.5 ms,
  hand 25.7 ms: the machine's slow state again; busy 12% before, 34% during). The take-off came 17
  to 18 frames after the true close (this pull also moves across the picture); glasses moving with
  the fingers 0 to 5 frames after the pull began; GRIP during the pull 2 to 5 pictures per event
- **Sheet looked at** (`V31-Jr12z/sheet.png`): held glasses drawn large and turned over the forehead
  while the hand is near the camera at the upper left (f151 to f179, f514 to f538), then back onto
  the eyes; the red ring on the green cross
- `V31-J20r` (the edge video again, 15:26:07 to 15:26:53): as with version 3: L2 PASS 5/5 and 5/5,
  L3, L5, L6 PASS, L7's numbers met (27.08 a second, 32.1 ms), **L4 FAIL again** (3.75 / 29.25 px)
- `V31-T4` (the new touch video again, 15:27:19 to 15:28:04): **L3 PASS** (0 grabs, 0 GRIPs in 5
  events), L6 PASS, L7's numbers met (26.78 a second, 31.7 ms)
- `V31-P1` (r17's straight video, screenshots, 15:28:29 to 15:29:14): **L1, L3, L4, L5, L6 and L7
  all PASS in this run**: 5/5, 5/5, 0 false; in sync 5.4 / 8.35 px; fitted delay -0.125 frame;
  picture 1 frame behind; 26.26 a second, whole picture 32.5 ms (busy 12% before, 33% during);
  glasses moving with the fingers 0 to 4 frames after the pull began. Sheet looked at
  (`V31-P1/sheet.png`): in GRIP early in the pull (f136, f489) the glasses have already moved a
  little with the fingers; then held and turned with the hand; back onto the eyes
- **JUDGEMENT:** 3.1 turns the pull toward the camera from "never taken off" into "taken off late".
  A 22% size change is reached late in such a pull; it is that large because a resting hand's size
  wobbled up to 15% in the design data. It counts as passing L2 here, but it does not look like the
  real thing for most of the pull
- **Label:** MEASURED

**6b.5 Version 3.1 against the limits (rules of 6.0, with the 3.1 runs)**
- **L1 PASS:** V31-P1 5/5 and 5/5
- **L2 PASS:** V31-J10z 4/5 and 4/5, V31-Jr12z 5/5 and 5/5 (both new videos); V31-J20r 5/5 too.
  With the reservation of 6b.4: in a pull straight toward the camera the glasses leave the face late
- **L3 PASS:** V31-T4 0 grabs (0 GRIPs); 0 false grabs in every 3.1 pinch run
- **L4 FAIL:** V31-J20r 3.75 / 29.25 px (the picture's edge); passed in the other pinch runs
- **L5 FAIL:** V31-J10z 2.4 frames (the late take-off and the slide into the fingers); passed in
  the others
- **L6 PASS:** 1 or 2 frames median in every run with screenshots
- **L7 PASS by the rule** (V31-P1 26.26 a second, 32.5 ms; V31-N1 27.54 a second, 31.2 ms, busy 18%
  before and 25% during). JUDGEMENT: this is the machine, not 3.1: the speed code is the same as in
  version 3, which missed by about 1 ms twenty minutes earlier, and V31-Jr12z in this same batch ran
  at 15.87 a second
- **Label:** MEASURED

## 7. Load size (the project target: under 5 MB before the first glasses)

**7.1 The files, as stored and after gzip** (`scripts/proto/load_sizes.py`, run between clock readings 14:44:29 and 14:45:45; gzip level
9 stands for a server that compresses; brotli NOT measured, Python's brotli package is not on this
PC and was not installed for this)
- **Needed for the first glasses (face part):** the MediaPipe WASM 14,936,533 bytes (gzip
  4,243,416), the face model 3,758,596 (gzip 3,331,700), three.js 670,681 (gzip 166,230), the
  MediaPipe loader and bundle 492,765 (gzip 126,122), the page's own files 68,270 (gzip 22,979).
  In all 19,926,845 bytes as stored, 7,890,447 after gzip
- **Hand part:** the hand model 7,819,105 (gzip 5,813,795) and the worker file 2,896
- **All:** 27,748,846 bytes as stored, 13,705,460 after gzip
- **Against the 5 MB target:** not reachable with MediaPipe's runtime and these models. The WASM
  runtime alone is 4.24 MB after gzip and the face model 3.33 MB: together 7.57 MB before a single
  line of the page. Models stored as float16 weights hardly compress (the face model only to 89%)
- **Label:** MEASURED (sizes); JUDGEMENT (what it means). What would be needed to reach 5 MB (a
  smaller runtime with only the operations used, a smaller face model) is not tried here

**7.2 Measured in the page (Resource Timing; the prototype's server does not compress):** with the
hand model loaded before the camera opens (the default), 27,750,202 bytes came before the first
glasses were drawn (V3-P1, V3-N1; every file of the page), and the first glasses showed 4.6 to 6.0 s
after the page began to load (SQ runs 4.56 to 4.62 s, V3-P1 5.62 s, V3-N1 6.02 s), on this laptop
from its own disk, so with no network time at all
- **Label:** MEASURED

**7.3 The hand model loaded only after the first glasses (`V3-N1-lazy`, 15:19:30 to 15:20:13):**
the first glasses showed at 3.05 s (against 4.6 to 6.0 s) after 19,930,797 bytes (against
27,750,202); the hand tracker was ready at 6.23 s. BUT the hand tracker's start on the page froze
the live picture: 0 pictures in the 2nd and 3rd second, one gap of 87 camera frames (2.9 s) between
two worked pictures. All 5 take-offs and put-backs still worked (the first hand arrives later).
So loading the face part first halves the wait for the first glasses here, and it is NOT made the
default, because the frozen picture right after the start is worse. Starting the hand tracker in
its own thread together with the late loading was NOT tried (the thread itself works, smoke run of section 3.1, but was dropped
for speed, 5.2). Uncompressed 19.9 MB is still 4 times the 5 MB target; with gzip it would be about
7.9 MB (7.1)
- **Label:** MEASURED (numbers); JUDGEMENT (the default)

## 8. The page as the owner will use it (normal mode)

Method (as r17 section 9): `scripts/proto/live-mode-check.js` opens the normal page (mirrored,
scaled to the window, help shown) with a rig video as Chrome's camera, no real camera and no real
face; r18 added the same visibility and window check as the test runner (a hidden page or a
minimized window makes the check INVALID)

**8.1 Both tries INVALID (15:31 and 15:32, video `head-v4-pinch-p2`, 16 s each):** each time the
check found the page hidden and the window minimized, and the page drew only 9 pictures. Who or
what minimized the window is not known (the owner may have, as he minimizes new windows himself;
the 36 batch runs of this session, whose windows are the same kind, were all VALID). Not tried a third
time (rule 25); so the normal mode's behaviour and speed are NOT checked by me in version 3
- **SEEN** in the screenshot of the second try (`results/proto/gesture-tryon/live-check/shot_default.png`):
  the page started in normal mode, mirrored, glasses on the face, the help with the new step "Pull:
  the glasses come off with your hand", the numbers line showing "gate"; 0 loop errors in the page
- **Label:** MEASURED (INVALID) and SEEN

## 9. Known weak points that no run here can clear (JUDGEMENT unless marked)

- **One hard-coded gesture.** The owner's idea is people handling glasses the normal way (top of
  this file). Only a pinch at the hinge is built
- **Only rendered videos.** One rendered head (eyes closed, no hair), one untextured rendered hand
  whose open pose is always the same family, front light only. No real person, no real webcam was
  used here; the owner can try it with his own camera (section 10)
- **The 2D pinch cue is blind to depth:** a hand turned so that thumb and index line up with the
  camera's view could read "closed" while apart. It is one of three votes, and a take-off also needs
  an open approach and a pull, but this is not tested
- **A known chain of misreads still takes the glasses off** (Node test v3-4, MEASURED): a hand that
  arrives already pinched, is read open in 2 pictures in a row at the hinge, then closed, then
  leaves pinched
- **Held glasses can over-turn** with the hand's estimated turn (r17 saw them almost edge-on at the
  far point; SEEN again here in V3-P1 and V3-J20r); not worked on here
- **A pull toward the camera** was missed by version 3 (V3-J20, MEASURED); version 3.1 reads it from
  the hand's size in the picture (6b); its result is in 6b.4
- **"Pull before take-off" costs realism at the start of a pull:** without change C the glasses
  waited 8 to 9 frames (0.27 to 0.30 s) while the fingers moved away (MEASURED, 5.2); with C they
  move with the fingers from the first pixel in the picture, but a pull toward the camera does not
  make them larger until the take-off
- **At the picture's edge** the held glasses wait where the hand was last read, so the sync distance
  grows there (V3-J20r, 90th percentile 29 px, MEASURED)
- **Loading the hand model late froze the picture 2.9 s** on this laptop (7.3, MEASURED)
- **The version 3 rules were several changes judged together** (three-cue reading, unsure at the
  edge, approach-grip-pull, out-of-view wait), frozen before the judged runs; their separate effects
  were not measured one by one (only the speed ideas were)
- **Drawing (from r17, unchanged):** the hand always in front of the glasses, finger outline from
  spheres and tubes, no shadow of the frame on the face, no lens bending, arms not hidden by ears or
  hair, one hand only, frame size from an assumed 63 mm eye distance
- **Speed depends on this laptop's state,** which swung more than 3 times within minutes today
  (3.2, 4.1; again in V31-Jr12z: 15.87 a second, between runs at 25 to 28); a speed limit passed or
  failed in one run says little about the next ten minutes

## 10. How to run it (for the owner)

The start command is unchanged from r17. One command, in PowerShell (from any folder):

```
powershell -NoProfile -ExecutionPolicy Bypass -File "E:\hare krishna\stratup\try-ON\scripts\proto\start-gesture-tryon.ps1"
```

If the browser does not open, open `http://127.0.0.1:8792/` in Chrome and allow the camera. What
changed for the user in version 3: after the pinch at the hinge (ring turns green, "Holding the
frame") the glasses move a little with the fingers but count as taken off only when the hand PULLS
them (0.3 eye distances across the picture, or about 22% nearer or farther from the camera); then
they come off with the hand.
Address options added (after `index.html?`, joined with `&`): `v3=0` (version 2's rules),
`depth=0` (version 3 without 3.1), `followgrip=0` (no change C), `handworker=1`, `gate=0`, `handin=320`, `fdel=CPU`, `hdel=CPU`, `lazyhand=1`; r17's
options still work. To stop: close the window titled "try-ON gesture prototype server (port 8792)"

## 11. Files

- Page (changed): `scripts/proto/gesture-tryon/app.js`, `gesture.js`, `index.html`; new:
  `pinch.js`, `hand-worker.js`
- Rig (changed, new motions only): `scripts/rig/web/pinch-scene.js`, `scripts/rig/web/render-pinch.html`
- Test tools (changed): `scripts/proto/run-rig-test.js`, `run-tests.ps1`, `analyze_gesture_run.py`,
  `test-gesture.mjs`, `show_summary.py`, `show_log.py`, `live-mode-check.js`; new:
  `machine-state.ps1`, `wait-for-log.ps1`, `wait-for-file.ps1`, `pinch_cues.py`, `pinch_combo.py`,
  `replay-gesture.mjs`, `replay-design.ps1`, `show_timeline.py`, `speed_rows.py`, `load_sizes.py`,
  `pull_start.py`, `hand_size_noise.py`; lists `lists/v3-design.txt`, `v3-speed.txt`,
  `v3-speed2.txt`, `v3-judged.txt`, `v31-judged.txt`
- New rig videos: `results/rig/videos/head-v4-pinch-turn20/`, `head-v4-pinch-turn-r20/`,
  `head-v4-pinch-p2/`, `head-v4-touch/`, `head-v5-pinch-turn10z/`, `head-v5-pinch-turn-r12z/`
  (484 MB each, kept for re-runs)
- Results: `results/proto/gesture-tryon/<run>/` for the smoke runs (`smk3` to `smk8`), the design
  runs (`D-*`), their replays (`RP-*`, now with the 3.1 rules), the speed runs (`SP-*`, `SQ-*`) and
  the judged runs (`V3-*`, `V31-*`); `results/proto/gesture-tryon/design/cues-*.csv`
- Logs: `logs/proto-tests-v3-design-20261211-143407.log`, `logs/proto-tests-v3-speed-20261211-144933.log`
  (lost lines, 5.0d), `logs/proto-tests-v3-speed2-20261211-150129.log`,
  `logs/proto-tests-v3-judged-20261211-150842.log`, `logs/proto-tests-v31-judged-20261211-152338.log`,
  `logs/make-pinch-videos-20261211-144422.log`, `logs/make-pinch-videos-20261211-152053.log`,
  `logs/proto-run-<run>.log`
- Deleted after use (rule 18): the Chrome profiles of all my runs and renders, and the screenshots
  of every run except `work/proto/V3-J20/shots/` (the failed L2 run, kept for a checker)
- At 15:33:40 I stopped the prototype server I had started at 14:25 (and its window); the rig server
  I had started twice was stopped at 15:03:20 and 15:23:34; no node process and no test Chrome was
  left running. The finished batch and render windows are left open for the owner to close. All 36
  batch runs of this session (design, speed, judged) were VALID (`run.json`); the owner's start command starts the server again
- `memory/already-on-this-pc.md`: the six new rig videos added

FINISHED 15:34
