## How the developer posts were chosen

- GitHub: the full issue lists of the free glasses try-on projects (Jeeliz glasses widget, 48
  issues; WebAR.rocks.face, 23; bensonruan/Virtual-Glasses-Try-on, 4; the first page, 25 of 236,
  of Jeeliz FaceFilter), and Google MediaPipe issues found by GitHub's own search for "face
  landmarker" with jitter, safari, ios web, memory, slow, gpu web, head pose, and for "face mesh
  glasses", "eyeglasses", "face beard", "face landmarker profile side", "face landmarks dark OR low
  light". 37 single issues were opened (counted by listing the saved copies); those quoted are named
  in the blocks. Lists saved as
  `work/pages/github.com/gh-*-issues-all*.txt` and `gh-mediapipe-q-*.txt`; single issues as
  `work/pages/github.com/gh-<project>-<number>.txt`. Read 2026-12-11 11:18 to 11:31.
- Forums: 14 three.js and Babylon.js forum threads found by web search (read through each forum's
  plain-text "/raw/" address, which their robots.txt allows); 15 bug pages in WebKit's public bug
  tracker (10 by r12b, 5 by its helper for official documents) for the iPhone camera and memory
  bugs.
- Most posts are from 2020 to 2026. Whether each problem is fixed in today's versions was checked
  only where the thread says so.

## What this means for our design (JUDGEMENT)

1. Build two tracking paths from the first day, graphics chip and main processor, with a live
   check that switches when tracking stops. Google's tracker silently stopped on the newest
   Snapdragon phones on the graphics path (5.f5), broke in iPhone browsers for about two months
   (5.f4), and
   phone graphics may compute with less precision (1.d1); Chrome can switch WebGPU off or drop its
   WebGL stand-in (5.d14, 5.d18); phones differ widely (5.p6). The same evidence says: own the core
   tracker in the end, because the free one's makers close issues for lack of time (3.f2, 6.f3,
   7.f2), its iPhone library sends usage data (5.f9), and a whole web AR platform can shut (5.f8).
2. Own the smoothing and the timing. The free trackers shake (1.f1, 1.f2, 1.p6), iPhone's library
   does no smoothing at all (1.f3), time-stamp mistakes break it (1.f5), and eye movement moves the
   head position (1.f6). Smooth only from the rigid parts of the head, give each picture a true
   time, and hold the camera picture back so that picture and glasses match (6.p5; Fittingbox does
   this, report 8.25).
3. Do not take the frame's size from the face tracker. It gives every face the same size (2.f4);
   developers could not get size right (2.f1, 2.f3); one camera cannot see true size (2.p1); the
   tracker's own error is about 2.6% of the eye distance (7.d1). Measure size another way (iris or
   a card, r4 section 3) and show the shopper how sure we are.
4. Hiding the arms needs a whole head with ears and a hair answer, not the face mesh. Google's
   face points stop at the front of the face, so arms show in side view (3.f2); the invisible head
   hides other things unless the drawing order is handled (3.f1); stand-in heads are generic (3.p1)
   and hair is unsolved (3.p2, 3.p5); arms can flip into view on turns (1.p3); the side view is
   where the tracker is weakest (1.d2). The side view must be a named test.
5. Lenses and frames need their own drawing rules: generic see-through settings lose the hinge or
   hide what is behind the lens (4.f1, 4.f2); thin parts and thin highlights flicker unless more
   pixels are drawn, which costs power (4.f3); a big lighting picture crashed iPhones (5.f10); true
   contact shadow and room light are heavy (4.p4, 4.p5). And the daily work in the free projects
   was adding frames (7.f3), with real frames hard to model (4.p7, 4.p8): the frame pipeline is a
   product in itself.
6. Keep the first download small and hide the warm-up. Google's tracker alone is about 15.5 MB
   (5.f1), like Fittingbox's 14.9 MB (report 8.24); the browser keeps a separate copy per shop
   (5.d15) and Safari deletes it after 7 days (5.d16); the first run is slow until the graphics
   programs are built (6.d2, 5.p5). Our own smaller model, loaded in parts, is the answer to test.
7. Treat iPhone and in-app browsers as their own platform: "playsinline" and "muted" (5.f2, 5.d1),
   the shop's frame must allow the camera (5.d8), apps' web views may refuse the camera or show
   black with no error, and shoppers do not find "Open in Safari" (5.f11, 5.d2, 5.d3, 5.d4),
   home-screen web apps lost the camera again and again (5.f7), Android apps' web views
   can be far out of date (5.f13), one tab has the
   camera at a time (5.d6), the camera can black out (5.d9, 5.d12), memory limits are unknown
   (5.d10, 5.d13), and the 3D drawing can be taken away at any time (4.d1, 5.f10). Detect each case
   and offer a way out (open in the browser, or a photo mode) instead of a black screen.
8. Ask for the camera only after the shopper presses a button (5.d17), and ask for a picture size
   the camera has, with a lower fallback; the report saw TryOnMe fail on its camera request
   (report 4.17), and Safari gives 640x480 unless asked (5.d7); the free libraries leave the
   picture size to the developer (5.f12).
9. Plan for heat and battery: tracking plus drawing keeps the graphics chip full (6.f2), phones
   slow down when hot (6.d4, 6.p4), iPhone Low Power Mode caps drawing at 30 a second (6.d1),
   Chrome's Energy Saver too (6.d3), and the model on the graphics chip fights the drawing (5.p4).
   Run the model on fewer pictures than are drawn, keep it off the page's main thread (which
   needed patches in Google's library, 6.f4, and special site headers for several cores, report
   11.6), and measure over minutes, not seconds.
10. Build our own test lab, because there is no shared test (7.f1, 2.p3, 7.p2) and phone bugs
    stay open when makers lack the phone (7.f2, 5.f5): a set of real phones including the newest
    Snapdragon and old iPhones, the browser's fake camera for automatic runs (7.d2), and our own
    numbers for shaking, size, side-view hiding and camera-to-screen delay (7.p1, 7.p3, 7.p5,
    6.p1; the project's rig already measures some of these, report 8.23 to 8.38).

## Not found / not checked

- Stack Overflow could not be read: its robots.txt answered HTTP 418 and its pages showed a
  "Human verification" check (11:21); the web search tool also refuses that site. So no Stack
  Overflow question is quoted here (row in `docs/research/skipped-and-why.md`).
- Developer posts about glasses wearers, beards, side views or low light in Google's tracker: not
  found by me. GitHub's search in MediaPipe's issues for "eyeglasses", "face beard" and "face
  landmarker profile side" gave one unrelated issue each; "face landmarks dark OR low light" gave
  17, mostly about hands and body, not opened. Papers on these are in 1.p9 to 1.p12.
- Thin frames flickering: only general three.js threads found (4.f3), no post about glasses
  frames by me. Lens colour on screens: not searched (no time).
- Reddit, Quora, X, Unity and native ARKit / ARCore forums, Snap's Camera Kit forum: not searched
  in this part.
- Jeeliz glasses widget #14 ("Video resolution/quality is lower than the camera capability") and
  the three.js thread "Safari/any web browser crash on iPhone when use WEBGL": not read (name
  lookup failed). Apple developer forum threads (699479, 669802, 92713, 741624) are built by
  script; their copies held about 200 letters and were deleted.
- MDN's getUserMedia page, the W3C camera specification, Apple's archived Safari limits page,
  Google's Face Landmarker guide and MediaPipe's face mesh documentation: not read (name lookup
  failures or robots.txt; details in the rows of 11:16 in `skipped-and-why.md`).
- A current number for the iPhone web page memory limit from Apple or WebKit: not found by me.
- Papers: a study of Google's face mesh across skin tones, low light or head-turn angle on real
  people; a jitter figure in millimetres; a whole camera-to-screen delay for a web glasses try-on;
  a live eyewear survey other than the MDPI 2026 review: not found by me. Several papers were read
  from abstracts only (named in their blocks).
- Whether the fixed bugs quoted here stay fixed on today's phones was not tested; nothing here was
  run on a phone.

The file is built from its parts in `work/r12b-parts/` (forums.md, official-docs.md, papers.md,
header.md, closing.md) by `scripts/build_r12b.py`, which numbers the blocks; the map from the
parts' working numbers to the final ones is `work/r12b-parts/id-map.txt`.

FINISHED 2026-12-11 11:32 (read from the clock)
