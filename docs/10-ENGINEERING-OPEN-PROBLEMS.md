# Engineering open problems: what is not solved yet (simple points, with the numbers)

Written 2026-12-11, 17:40, at the owner's request: only the engineering and design problems that
are still open, in simple points, so the owner can give solutions. No law or rules here. Every
number was measured on this laptop (Intel i7-1355U, built-in graphics, Chrome) with our prototype or
our test rig, unless it says otherwise. Where a number comes from, it is in brackets: a statement of
the main report `docs/07-LIVE-3D-GLASSES-TRY-ON-RESEARCH-REPORT.md`, or a research file.

The owner's counter-points (2026-12-11, given shortly before 17:40). These are NOT decided
rules: they are his thoughts, to be checked first, and then the right approach chosen. How each
is being checked:
1. Split the work: download and set up everything that does not need the camera before the click,
   and do only the camera part at the click. MEASURED (section H): glasses about 0.45 s after the
   click instead of about 4.3 s
2. Spread the download out, dynamically, so the shop page never gets slow. MEASURED (section H3):
   the download can be gentle, but the warm-up froze the shop page 1.9 to 2.7 s, twice; desk check
   of the browser means in section G2
3. About 7.6 MB of data is not a concern. The owner's view; not measured
4. Battery can be managed. The owner's view; not measured
5. "It does not carry across shops" was unclear: explained in A4 below
6. A shopper who clicks quickly should see only a few milliseconds of difference, because the load
   is spread before they reach the button. MEASURED (section H2): a click 2 s after the page opened
   still waited about 2.6 s in B (0.54 s in C, without the hand model)
7. Nothing hard-coded: network, processor and memory use adapt to the device. Not checked yet
   (which device facts a web page can read, and how reliable they are)

## A. Start-up: how much must be downloaded and set up

**A1. How much must be downloaded (sizes of the files)** (r18 section 7.1)
- Needed for the first glasses (the face part), as stored / compressed with gzip:
  - Google's MediaPipe engine (WebAssembly file): 14.9 MB / 4.24 MB
  - Google's face model: 3.76 MB / 3.33 MB (it hardly compresses)
  - three.js (3D drawing library): 0.67 MB / 0.17 MB
  - MediaPipe's loader code: 0.49 MB / 0.13 MB
  - our own page code: 0.07 MB / 0.02 MB
  - total face part: 19.9 MB / 7.9 MB
- Hand part (only for hand interaction): Google's hand model 7.8 MB / 5.8 MB
- Everything: 27.7 MB / 13.7 MB
- Not counted yet: the 3D glasses models themselves (size per frame not measured in this R&D)
- Our own target was under 5 MB before the first glasses (report 10.1). Google's engine plus face
  model alone are 7.57 MB compressed, so the target is not reachable with Google's files as they
  are; a smaller engine or a smaller face model was not tried

**A2. How long the setup takes, with no download time at all (files on the same laptop)**
(r18 section 7.2 and 7.3; run V31-N1's summary)
- Loading the face model: about 0.3 s
- Warming up the models and loading the hand model: about 3.7 s
- Camera opened at about 4.3 s after the page started; the camera itself took about 0.13 s (fake
  camera; a real webcam was not measured)
- First glasses on the face: 4.6 to 6.0 s after the page started loading
- With the hand model loaded after the first glasses: first glasses at 3.05 s, but the live picture
  then froze for 2.9 s when the hand model started
- So most of the start time is setup (warming up and starting the models), not download

**A3. What must still happen after the shopper's click (cannot be done before the camera)**
- Start the camera (real webcam time not measured), find the face the first time, draw the first
  glasses. Fittingbox, which already downloads most of its files before the click, still needed 3.4
  to 4.9 s after the click (report 8.54); its camera picture appeared 0.8 to 2.4 s after the click
- Target: first glasses within about 1.5 s after the click (report 10.1)
- Being measured now (`docs/research/r19-test-background-preload.md`): the time from the click to the
  first glasses when everything is downloaded and warmed up before the click

**A4. The download is paid again for every shop website**
- Browsers keep a separate store for each website, so the same Google files are downloaded again on
  each shop's website, even by the same shopper (report 15.8). Safari also deletes them after 7 days
  without a visit (report 15.8)

**A5. Starting the hand model froze the picture**
- When the hand model was started after the first glasses, the live picture stopped for 2.9 s
  (r18 7.3). Starting it in its own thread at the same time was not tried

## B. Speed while running (every camera picture)

**B1. The time budget per picture is 33 ms (30 pictures a second); face and hand together nearly
use all of it**
- Face model about 16 ms, hand model about 13 to 14 ms, drawing under 1 ms per picture (report 8.53)
- Whole picture about 31 to 34 ms; from camera picture to drawn frame about 46 ms (median), 70 ms
  for 9 pictures in 10 (report 8.53)
- To feel "at the same time" it must stay under about 75 ms from movement to screen (one study,
  read second-hand; report 8.49)

**B2. The speed swings and the cause is not known**
- Version 3.1 gave 26.3 and 27.5 pictures a second in two runs, but 15.9 in another run of the same
  batch; version 2's unchanged page gave 8 to 28 pictures a second during the same session
  (report 14.15b). The processor was below its base speed in one reading; the cause was not found

## C. Hand interaction (the owner's idea: natural, not one fixed gesture)

**C1. Natural interaction is not built**
- The prototype knows only one pinch at the hinge (report 14.16). Not built: taking the glasses off
  with one or two hands at the arms or the front, pushing them up the nose with a finger, adjusting
  at the side. The open design problem: how to know which part of the frame the fingers touch, and
  how the frame should move in response

**C2. The hand tracker misreads a closed pinch next to the face**
- Its 3D finger points are the weak part next to the face: in version 2's design data, 183 of 716
  closed pinches were read as open; version 3 now combines three cues (r18)

**C3. At the edge of the picture the held glasses drift from the fingers**
- 29 px for 9 pictures in 10 (limit 25 px; eye distance about 70 px) (report 14.15b)

**C4. Pulling the glasses straight toward the camera: they come off late**
- They leave the face only 0.7 to 0.8 s into a 1 s pull (report 14.15b)

**C5. Held glasses turn too far with the hand**
- They turn almost edge-on at the far point of the pull (r18)

**C6. Drawing the fingers in front of the frame costs too much time**
- Google's cut-out model that includes hands takes 71 to 218 ms per picture on a Pixel 6, far over
  the 33 ms budget (report 14.5). None of the six products tested draws the fingers in front of the
  frame (report 14.13)

**C7. A hand covering the eyes and nose is where the face tracker is weakest**
- Google's face model is not made for faces less than half visible (report 14.4)

## D. Size and fit

**D1. Google's face tracker gives every face the same size**
- In its team's words, the size of every detected face is set to one standard face (report 15.1);
  true size has to come from somewhere else, such as the iris (about 11.7 mm across), which needs
  the camera's focal length, and a web page does not get it directly (report 10.6, 4b row 5)
- Owner's decision, 2026-12-12 (docs/11 D8): the iris way while we develop on this laptop; later a
  team mate builds a stand-alone size application as a separate project, and it is joined in

**D2. The frame size must stay the same every visit**
- Fittingbox's size changed about 10% between three sessions on the same test head (report 8.27).
  Keeping one personal face shape over the session and across visits (4D) is the idea; not tested
  (report 13.11)

**D3. No ear points**
- Google's face points do not name the ears (report 13.16), so the arms behind the ears need our
  own head shape

## E. Look

**E1. Nothing looks like a real photo, within the time budget**
- No shadow on the face and only stock or whitish lens reflections in the products tested (report
  2.9); a heavy lighting file made iPhones lose the drawing (report 15.5)

## F. Known faults in the free tools (from developers' reports, not tested by us)

**F1.** Google's face tracker stopped after a few pictures on the newest Snapdragon phones' graphics
path; Firefox took 18 to 30 s to start it (report 15.7)

**F2.** Inside some apps' built-in browsers the camera picture goes black with no error (report 15.7)

## G. Desk check of counter-points 2 and 7 (17:48; from web search results, pages not opened)

**G1. Counter-point 7 (adapt to the device): what a web page can read about the device**
- Number of processor cores (`navigator.hardwareConcurrency`): works in Chrome, Firefox and Safari;
  the browser may report fewer than the real number, to stop tracking or to match its worker limit
- Memory (`navigator.deviceMemory`): Chrome and Edge only (not Firefox, not Safari); a rough value
  (rounded to a power of two)
- Network speed (`navigator.connection`: type, downlink): support in Safari and Firefox not confirmed
  by this check
- What it means (JUDGEMENT): these facts are missing or rough on some browsers, so "dynamic" cannot
  rest on them alone; timing a short warm-up run and the first part of the download inside the page
  would give a real measure on every browser (not tried)
- Sources: https://developer.mozilla.org/docs/Web/API/Navigator/deviceMemory ;
  https://caniuse.com/mdn-api_navigator_devicememory ; https://caniuse.com/hardwareconcurrency

**G2. Counter-point 2 (download gently so the shop page stays fast): what browsers offer**
- Low network priority for a download (`fetchpriority="low"`): Chrome and Edge 102+, Firefox 132+,
  Safari 17.2+ (web.dev); the browser treats it as a hint
- Running work only when the page is idle (`requestIdleCallback`): part of the Background Tasks API
  (MDN); support table not read
- Background-priority tasks (`scheduler.postTask` with priority "background"): Chrome and Edge 94+,
  Firefox 142+, not Safari (caniuse)
- What it means (JUDGEMENT): the network part can be made gentle; the heavy part is the setup
  (warming up the models, about 3.7 s of work in A2), which uses the processor and graphics chip
  and is not controlled by these network hints. How much it slows the shop page is what r19 measures
- Sources: https://web.dev/articles/fetch-priority ;
  https://developer.mozilla.org/en-US/docs/Web/API/Background_Tasks_API ;
  https://caniuse.com/mdn-api_scheduler_posttask

## I. Result of the warm-up-without-freeze test, finished 23:45 (from r20; re-read by the lead in its result files on 2026-12-12, two ranges widened below)

From `docs/research/r20-test-warmup-without-freeze.md` (results `results/proto/warmup/`; 69 judged
runs, all valid; limits written at 22:47 before any run). Same laptop, Chrome, files from its own
disk, rendered head, one scripted pointer path (not real shoppers).

**I1. No stop of the shop page over the 200 ms limit when the AI is prepared on the processor (CPU) instead of the graphics
chip**
- On the page itself (Bc): longest block 76 to 97 ms, page animation stopped at most 85 ms; glasses
  460 ms after a click 30 s after load, 501 ms after a click at 2 s; 28 to 29.5 pictures a second
- In a worker thread with a fix (Wck): no long tasks on the page, animation stopped at most 33 ms;
  glasses 473 ms; 24 to 29.6 pictures a second
- Preparing only when the pointer nears "Try on", on the processor (Ic): glasses 567 ms (30 s click)
  and 635 ms (2 s click); blocks 77 to 102 ms
- The old way (B, graphics chip): the page froze 2.1 to 2.4 s

**I2. What it costs**
- The hand tracker is slower on the processor: 23 to 32 ms per picture against 16 to 19 ms on the
  graphics chip; camera picture to drawn frame 27 to 44 ms against 22 to 30 ms (r20 wrote 24 to 29
  and 29 to 40 ms; the result file gives these wider ranges, lead 2026-12-12). No way passed every
  limit the test set itself (its 115% limit on that time failed), but all stay far under the
  about 75 ms felt as "at the same time" (8.49)

**I3. What did not help**
- A worker alone with the graphics chip: the page's thread was free, but the screen still stopped
  467 to 567 ms (the shared graphics process busy, the test's reading, not proven)
- Starting only on the pointer nearing "Try on", with the graphics chip: too little warning
  (about 0.5 s), so the click waited 1.6 to 2.0 s
- Smaller files: Google publishes no smaller runtime; a re-packed face bundle without the unused
  expressions model is 2.80 MB but still warms up 1.7 s on the graphics chip; the face detector
  alone (0.23 MB) places the eyes worse and cannot turn the glasses with the head

## H. Result of the background-preload test (counter-points 1, 2 and 6), finished 18:10

From `docs/research/r19-test-background-preload.md` (results `results/proto/preload/`). This
laptop, files from its own disk (no internet time), rendered head on a fake camera, 3 runs each,
limits written before the judged runs. A = today (nothing loaded before the click); B = the owner's
idea (everything downloaded and warmed up before the click, camera only after it); C = B without
the hand model.

**H1. It works for start speed: glasses about 0.45 s after the click instead of about 4.3 s**
- Click 30 s after the page opened: A 4,286 ms (median), B 458 ms, C 456 ms
- After the click in B: camera playing at 141 ms, first face 310 ms, first glasses 458 ms
- Faster than Fittingbox's 3.4 to 4.9 s after its click (report 8.54)
- The click-to-glasses medians were read by the lead in `summary-preload-judged.json` (18:10)

**H2. A quick click is only partly helped**
- Click 2 s after the page opened: A 4,490 ms, B 2,576 ms (the click landed during the warm-up),
  C 539 ms (its face-only preparation takes about 2 s, so it had just finished)

**H3. What breaks: the shop page freezes while the models warm up (the open problem now)**
- In B the shop page stopped for 1.9 to 2.7 s, twice (the two warm-ups); a click on the shop page
  during that time waited about 0.8 to 1.0 s (median), up to 2.5 s. In C one stop of 1.7 s. In A no
  stop over 17.5 ms
- Lowering the download's priority or waiting for idle moments does not help, because each warm-up
  is one block of work of 1.7 to 2.7 s
- Not tried: warming up in a separate thread (worker), starting the preparation only on a sign of
  interest, smaller model files
- These freeze numbers were re-read by the lead in `summary-preload-judged.json` on 2026-12-12:
  longest block 1,933 to 2,677 ms, test clicks waited up to 1,771 to 2,549 ms (click at 30 s)

**H4. Other costs measured**
- Downloaded before the click: A 0.82 MB (the shop page only), B 28.57 MB, C 20.75 MB (files not
  compressed by the test server; about 13.7 MB compressed, r18)
- Extra memory held before the click: B about 311 MB, C about 150 MB more than A
- After the click, B did not slow the try-on: 27.6 against 28.1 pictures a second
- No camera request before the click in any of the 18 runs; no drawing failures
- In C the live picture froze 1.9 to 2.5 s right after the first glasses, while the hand model set up
