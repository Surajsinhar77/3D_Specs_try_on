# r5: hands-on test of every live glasses try-on product, with the rendered head as the camera

Started 2026-12-11 01:53 (clock). Agent r5.

The owner asked: "check all website test by yourself try by yourself, everything is free
available to test. check advantage and disadvantage ... we are going to learn from their
mistakes." This file is that test, product by product. Each section is added as soon as that
product is finished.

## How every product is tested

- Camera: never a real face. Chrome's fake camera plays a rendered 3D head (the Lee
  Perry-Smith scan: bald, eyes closed, bare shoulders) from `results/rig/videos/`
  (`scripts/rig/README.md`). Main video `head-v1-front`; for products that work, also
  `head-v1-dim`, `head-v1-side` (strong light from one side) and `head-v1-back` (bright
  window behind the head).
- The head's movement, the same in every video, 35 s, then it starts again: still 0-3 s,
  turn to 45 degrees each way 3-11 s, nod (chin up and down 25 degrees) 11-17 s, tilt
  (20 degrees) 17-23 s, near/far 23-29 s, fast shake 29-33 s, still 33-35 s. The video starts
  at its first frame when the page opens the camera.
- Chrome 159 on this laptop (i7-1355U, Intel graphics, no separate GPU), window 1280x860,
  driven by `scripts/rig/session.js` and `scripts/rig/survey/survey.js` (port 9335).
- "I agree" / "Accept" on try-on privacy notices is clicked (owner's word, 2026-12-11).
  Never: log in, make an account, type an email or personal details, pay, use the owner's
  face, or get past a bot check.
- Labels: TESTED = seen by me in a screenshot I opened (path given). NOT TESTED = not seen,
  with the reason. Times "from click to glasses" are ROUGH: they come from screenshot
  times. A screenshot usually takes a fraction of a second, but on a busy page it can take
  several seconds (the cause of the error corrected at 03:03), so finish times are used.
- Screenshots: `results/rig/survey/<product>/`.
- Times: each burst picture's time is when Chrome FINISHED it (`ms_after` in the folder's
  `burst-*.json`), counted from the click (or the navigation). Time to glasses is given as
  a range [last picture without glasses, first picture with glasses]. Still ROUGH: r6
  measures start-up properly. File names (`bNN_tNNNNNN`) carry the time the picture was
  ASKED for, which on a busy page can be seconds earlier; sheets made after 03:00 are
  labelled with the finish time, older sheets with the asked time.

**Correction 03:03.** Up to 02:58 my times used the moment a picture was asked for
(`ms_before`), not when Chrome finished it; on busy pages that is seconds too early. The
checker (v2) found it (GlassFace "4.8 s" was really about 8.0 s, Eye Fit "4.0 s" about 8.2 s,
LessLens "4.5 s" about 7.2 s, VirtualTry "5.8 s" about 7.6 s; GlamAR's "face model loading"
picture labelled 3.2 s was taken at 8.4 s). All times below were redone from the finish
times (`scripts/rig/survey/shot_times.py`). Also withdrawn after the checker: ShopAR "started
during the turn" (its first glasses came while the head still faced the camera);
VirtualTry "started with the head turned" (its first glasses picture shows a frontal head);
Fittingbox "waits for a near-frontal face" (not shown: the head faced the camera for the
first seconds with no glasses, so slow loading fits as well); Zenni "about 4 s without
glasses" (faint glasses show in b41 and b44: glasses missing in 3 of 5 pictures).

## Summary table (kept up to date)

Time to glasses: range in seconds after the click (or navigation), from finish times; ROUGH.

| Product | Opens | Live? | Accepts rendered head | Time to glasses | Main problems seen |
|---|---|---|---|---|---|
| Fittingbox | yes | yes | yes | 7.5-8.3 after "I agree" | slow start (cause not shown: loading or waiting for a frontal face); no glasses in 4 of 6 pictures of the fast shake; no shadow |
| Auglio | yes | yes | yes | 7.5-8.3 after "I Agree" (its consent was not up at 4.9 s, and was up in a picture taken about 24 s after the button) | slow to open; stock lens reflection; no shadow |
| Banuba | glasses demo not reachable | - | NOT TESTED | - | its "glasses demo" link opens a lipstick demo (photo upload) |
| Camweara | yes | yes | yes | 10.0-11.1 after "Try Live" | page stalls while loading; foggy lens sheen; no consent notice; no shadow |
| GlamAR | yes | yes | yes | 9.7-~18 after "Try on" (gap between bursts) | slow start; default 60 mm pupil distance; arms wrong with chin up; no shadow |
| KiXR | yes | yes | only after "Scan your Face" with the face close | 3.3-4.3 after "Scan your Face" (about 25 s of waiting for the face to come close before it) | nothing at normal distance; screen blacks out on turns and when far; no consent notice |
| DeepAR ShopAR | yes | yes | yes | 4.2-4.4 after opening the page | none in the loop; no shadow; stock lens reflection; no consent notice |
| Jeeliz | yes | yes | yes | 4.5-5.2 after the click | double image of the frame in fast moves; lenses flash white with chin up; no shadow |
| WebAR.rocks.face (free code) | yes | yes | yes | 9.0-9.8 after opening the page | a demo only (2 frames, no sizing); frame high with chin up |
| VirtualTry (Shopify app) | yes | yes | yes | 5.8-7.6 after "Try on" | arm tip over the ear; whitish lenses; no shadow |
| GlassOn (own demo store) | yes | live view opens | yes, but only seen on Owndays (row below) | never in its demo store (44 s) | **demo store NOT WORKING here**: no frame ever drawn (live or 360°), no error shown |
| GlassFace (Shopify app) | yes | yes | yes | 4.2-8.0 after "Try on" | pupil-distance estimate drifted 81.6 → 70.1 mm over about 30 s; no shadow |
| LessLens (Shopify app) | yes | yes | yes | 4.5-7.2 after the click | one picture took 5.7 s right after start (page frozen); no shadow |
| TryOnMe Glasses by AI (Shopify app) | yes | yes | yes, only after I lowered its camera limit | 2.3-2.7 after "Start Camera" (limit lowered) | **refuses cameras under 1280x720** with a wrong "allow permissions" message; flat 2D frame, no arms; frame too wide |
| YouCam (Perfect Corp) Shopify store | store yes, try-on no | - | NOT TESTED by me | - | its server (perfectcorp.com) is blocked from this PC; no try-on button. **r7 tested Perfect Corp on makeupar.com: works, 22/22 front, 23/23 back; strong whitish lens glare** (r7 section 2.2) |
| Eye Fit / TouchTry | yes, after a browser-check wait | yes | yes | 3.3-8.2 after "Try on" | one picture took 4.2 s (page frozen); white flash on frame with chin down |
| Acep TryLive | yes | yes | yes | 1.1-2.0 after "TRY ON" | its own tips say "don't turn your head"; arm end over the ear; no shadow |
| AI Frame, Stillsweb | - | not live / no demo | NOT TESTED | - | AI Frame is photo-based; Stillsweb has no demo link |
| Warby Parker | yes | yes | yes | 4.5-5.4 after "I'm ready" | camera and glasses run behind the consent box before it is ticked; 3 s countdown; arm short of the ear |
| Zenni (Fittingbox) | yes | yes | yes | consent at about 5.7 after "Try On", then 6.7-7.4 after "I agree" | glasses missing in 3 of 5 pictures of the fast shake |
| Clearly (Luxottica Virtual Mirror) | yes | yes | yes | notice at about 15 after the click, then 5.1-11.4 after "CONTINUE" | long legal notice; one picture took 5.7 s; whitish lenses; no shadow |
| Lenskart (website) | yes | **no: one photo** | yes (on the photo) | photo-dressed list by 1.7 after "TAKE PHOTO" | not live; must take glasses off; no consent notice |
| Vision Express India (GlamAR) | yes | yes | yes | 13.4-14.0 after "TRY-ON" | long loading |
| GlassesUSA (Perfect Corp inside) | yes | yes | yes | 5.1-6.0 after "I Agree & Consent" | heavy legal terms (arbitration, class-action waiver); softened camera picture; no shadow |
| EyeBuyDirect | yes | yes | yes | 10.7-11.7 after "Accept & Continue" | email pop-up first; asks state of residence (biometric laws); no shadow |
| Mister Spex (Fittingbox) | yes | yes | yes | 11.4-12.4 after the click | no glasses in 3 pictures of the fast shake; no consent screen |
| Zoff (Auglio inside) | yes | yes | yes | 39.1-39.4 after the click | about 39 s to glasses; slow shop page (13.8 s) |
| Owndays Singapore (GlassOn inside) | yes | yes | yes | 24.9-25.9 after the click | about 25 s of black loading window; first frame drawn off to one side |
| Specsavers (Fittingbox), back light only | yes | yes | yes | about 27 after "Let's go!" (guided face scan first) | after the scan, a broken double face and glasses on the nose/mouth for several seconds; drops later |
| SmartBuyGlasses | opens | - | NOT TESTED | - | try-on not opened (Fittingbox, seen on four sites) |

Results in dim, side and back light: see the section "Other light" near the end.

## Product by product

### 1. Fittingbox (France), eyewear specialist: TESTED, works (front light)

Tested 01:54 to 01:58. Address: `https://vto-demo-native-frame-carousel.fittingbox.com/`
(the demo frame inside fittingbox.com's "Try Glasses On"; the try-on itself is a further
frame from `vto-advanced.fittingbox.com/?...apiKey=(removed)`). Live video.

What happened (burst of 45 screenshots 0.8 s apart after the click on "I agree",
`results/rig/survey/fittingbox/front/`; sheets `sheet-front-full.png`, `sheet-front-a.png`,
`sheet-front-b.png`, `sheet-zoom.png`, all opened):

- Privacy notice first ("We detect generic points on your face, and that's it!"), "I agree"
  clicked (`01_open.png` / `02_open2.png`).
- Camera picture with white corner marks (searching) by 1.9 s after the click (b02,
  finished 1.87 s).
- First glasses between 7.5 s and 8.3 s after the click (b09 without, finished 7.47 s; b10
  with, finished 8.34 s; ROUGH). In b10 the head is near the front. Why it took so long is
  not shown: the head faced the camera in the first seconds (video 0-3 s) with no glasses,
  so slow loading fits as well as waiting for a near-frontal face (corrected 03:03).
- Turn to 45 degrees (b11-b14): glasses stay on the eyes. The near arm runs along the side
  of the head and ends in front of the ear; it is not drawn over the background (`sheet-zoom`, b12).
- Nod (b15-b21): glasses stay on the eyes chin up and chin down; chin down the arm ends
  show over the ears (b21).
- Tilt (b22-b27): the frame tilts with the head. In b24 the frame looks set a little high on
  one side (my judgement from one picture; measuring is r6's work).
- Near/far (b30-b36): the frame grows and shrinks with the face; stays on the eyes.
- Fast shake, 2 shakes a second (b38-b43, finished 30.6 s to 34.6 s): **glasses missing in
  4 of 6 pictures**: none in b38; back in b39 (green box); b40-b42 the search box again with
  no glasses; back in b43 (`sheet-shake.png`, opened at a larger size to look for faint
  glasses: none).
- Seen in every picture: lenses look clear with only a faint sheen; no shadow of the frame
  on the face; the frame colour does not change with the room.

Advantages seen: steady on the eyes through turn, nod, tilt and near/far; arms do not
cover the background or the ear front; accepts a bald, eyes-closed rendered head.
Disadvantages seen: 7.5-8.3 s from "I agree" to glasses; drops the glasses on a fast head
shake (4 of 6 pictures over about 4 s); no shadow on the face.

Other lights (dim, side, back): see the section "Fittingbox in other light" further down
(added when run).

### 2. Auglio (Slovakia), eyewear-first specialist: TESTED, works (front light)

Tested 01:58 to 02:03. Address: `https://auglio.com/en/demo-store/eyewear`. Live video,
inside a large window over the shop page.

Steps: cookie banner ("Allow all" clicked: it had no decline button); the round "Virtual
Try On" button at the lower left clicked; for at least 5 s nothing visible happened
(`open/`, 8 shots to 4.9 s, `sheet-open.png`); a consent window was up in my next picture,
`03_now.png`, taken at 02:00:42, about 24 s after the click (about 02:00:18); when between
4.9 s and 24 s it appeared is not known (corrected 03:59 from "before 19 s"). It ("By clicking 'I Agree', you grant AUGLIO permission to access your device's
camera ...", `03_now.png`); "I Agree" clicked with a 45-shot burst (`front/`).

What happened (`sheet-front-full.png`, `sheet-front-a.png`, `sheet-zoom.png`, opened):

- Camera picture by 2.5 s after "I Agree" (b03, finished 2.52 s); a loading circle on the
  face until glasses appear between 7.5 s and 8.3 s (b09 without, finished 7.46 s; b10
  with, finished 8.25 s; ROUGH). The screenshots slowed between b04 and b05 (page busy).
- In b10, its first picture with glasses, the head is clearly turned: it does not need a
  frontal face to start (seen in the picture; corrected 03:03: I no longer give an angle).
- Turn, nod, tilt, near/far: glasses stay on the eyes in every picture of the loop. Chin
  up (b18) the arms point down beside the cheeks; chin down (b22) the arms run up over the
  sides of the head, not over the background.
- Fast shake (b38-b44): glasses stay on. In b41 the frame looks a little to one side of
  the nose (lag, my judgement from one picture).
- Lenses: tinted (sunglasses), with a fixed reflection of a street-like scene that is not
  this room (b29, b34, b43). No shadow of the frame on the face.
- The frame offered first is a pair of sunglasses; three buttons "FULL 3D", "SEMI 3D",
  "SEMI 3D+" and a side menu "Live view / Take a picture / Pupillary distance" are shown.

Advantages seen: starts at a large head turn; never lost the face in the loop, including
the fast shake; lenses drawn with tint and reflection.
Disadvantages seen: slow to open (more than 4.9 s, and up to about 24 s, before the
consent window; then 7.5-8.3 s to glasses); the lens reflection is a stock picture, not the room;
no shadow on the face; some lag in the shake (one picture).

### 3. Banuba (TINT), developer kit + widget: NOT TESTED for glasses (no glasses demo reachable)

Tried 02:02 to 02:04. `https://demo.tintvto.com` (named by r2) opens a lipstick product page
(`01_open.png`, opened). Both "Try On" buttons open "Upload The Photo" (photo upload,
`sheet-open.png`, `sheet-live.png`, opened). Its page code (`/demo.js`) lists only makeup
products (eyebrow pencil, lipstick). Second method: Banuba's own glasses page
`banuba.com/glasses-virtual-try-on`, button "Try AR Glasses in Your Browser" / "TRY ONLINE":
it links to the same `demo.tintvto.com` (read from the page, `02_glasses_page.png`). I did not
guess other product codes. So Banuba's glasses try-on could not be reached from its own
links today. Learned: Banuba's "glasses demo" link leads to a makeup demo; a shop owner
looking for a glasses demo would hit the same dead end.

### 4. Camweara (Bengaluru), cross-category platform: TESTED, works (front light)

Tested 02:04 to 02:08. Address: `https://camweara.com/camweara-demos/`, card "Eyewear
Try-On", button "Try Live" (cookie banner: "Reject" clicked). Live video in a window over
the page; four frames to pick from; buttons for share, photo and 3D view.

What happened (`open/` 12 shots after the click, `sheet-open.png`; `front/` 45 shots over
one loop, `sheet-front.png`; `sheet-zoom.png`; one full picture `front/b03_t002413.jpg`;
all opened):

- **No consent step**: the camera opened straight from "Try Live"; picture by 1.8 s (b02,
  finished 1.84 s).
- Glasses between 10.0 s and 11.1 s after the click (b08 without, finished 9.95 s; b09 with,
  finished 11.07 s; `sheet-b08-b10.png`, opened; ROUGH). Screenshots in that time came 2 to
  4 s apart instead of 0.8 s, so the page was busy (loading).
- In b09, the first picture with glasses, the head is turned (seen), so it does not need a
  frontal face to start.
- Whole loop (front light): glasses on the eyes in all 45 pictures: turn (b21-b30), nod
  (b31-b38), tilt (b39-b44, b00), near/far (b02-b08) and the fast shake (b09-b14).
- Turn: the near arm runs along the side of the head to the ear (b23, b28), not over the
  background. Chin down (b36): the arm ends show above the ears.
- Lenses: a whitish sheen over the eyes (b41); no shadow of the frame on the face.
- Seen in the full picture: a tortoiseshell frame with visible texture and rivets.

Advantages seen: no consent screen (fastest path to camera of those so far); never lost the
face in the loop, shake included; starts at a turned head.
Disadvantages seen: 10.0-11.1 s to glasses with the page stalling while loading; the lens
sheen makes the eyes look foggy; no shadow. No consent screen also means the shopper is not
told what happens to the camera picture (an observation, not a legal judgement).

### 5. GlamAR (Fynd, India), cross-category platform: TESTED, works (front light)

Tested 02:07 to 02:10. Address: `https://www.glamar.io/demo-store/eyewear`, first product
"Silver Rimless", "Try on". Live video in a window over the shop page.

What happened (`open/` 12 shots after the click, `sheet-open.png`; `front/` 45 shots,
`sheet-front-full.png`, `sheet-front.png`, `sheet-zoom.png`; full picture
`front/b04_t003208.jpg`; all opened):

- No privacy consent step; only the site's cookie banner (left open).
- Loading screens shown in words (finish times): "Loading SDK configuration" at 1.8 s;
  then no new picture until 8.4 s (page busy); "Loading face tracking model (1 of 1)" at
  8.4 s and 8.9 s; "Preparing your experience" at 9.7 s (corrected 03:03: the "3.2 s"
  picture was finished at 8.4 s).
- Glasses between 9.7 s (open/b10, without) and about 18 s after the click (front/b00, with,
  clock 02:07:30 against the click at about 02:07:12; my two bursts left a gap; ROUGH).
- On screen: "Default PD: 60mm (Medium). Measure yours for a precise fit." and a "Measure
  now" button. So by default the frame size comes from a fixed 60 mm pupil distance, not
  from the face.
- Whole loop: glasses on the eyes in all 45 pictures, including the fast shake (b27-b31).
- Rimless frame drawn with see-through lenses that carry a light grey sheen; the eyes stay
  visible through them (b21).
- Chin up (b06): the frame sits up at the eyebrows and both arms hang straight down beside
  the face; one arm is drawn over the background (my judgement: looks wrong). Turn (b00,
  b40): the near arm runs back to the front of the ear; the far lens reaches past the cheek
  outline (b40). Shake (b28): the frame looks a little behind the head's turn (judgement).
- No shadow of the frame on the face.

Advantages seen: tells the shopper what it is loading; never lost the face in the loop;
good-looking see-through rimless lenses.
Disadvantages seen: slow start (page busy from 1.8 s to 8.4 s while loading; glasses
after 9.7 s);
size from a default 60 mm pupil distance unless the shopper measures; arms look wrong when
the chin is up; no shadow.

### 6. KiXR (Bengaluru), started in eyewear, now cross-category: TESTED, works only after a "face scan" with the face close

Tested 02:08 to 02:13. Address: `https://www.kiksarvr.com/eyewearVTO/index.html`. Live
video; the camera opens on page load, with no click and no consent step.

What happened (`front/` 56 shots from the navigation, `sheet-start.png`, `sheet-rest.png`;
`after-scan/` 50 shots, `sheet-after-scan.png`, `sheet-zoom.png`, full picture
`after-scan/b06_t004810.jpg`; all opened):

- Camera picture by 2.6 s after navigation (b03, finished 2.63 s), with a red dashed face
  outline and the words
  "Please come closer to the camera". At the video's normal distance (eyes 70 px apart in a
  640x480 picture) the head never filled the outline, and **no glasses came in 44 s**.
  The whole view goes dark with "LOST FOCUS? Fit your face between the lines" whenever the
  head turns or moves away (b09, b37, b53).
- Only when the head came near (video's near/far part) did the outline turn green and a
  "Scan your Face" button show, for about 2 s. I clicked it as soon as it showed (22.6 s after
  I started waiting, by the helper's clock). A face mesh is drawn on the face, then a panel
  "Your Face Analysis": "Fitment Size: Large", "Face shape: Oval", "What suits you: Square,
  Rectangular, Round, Aviator/Pilot".
- Glasses (aviator sunglasses) between 3.3 s and 4.3 s after "Scan your Face"
  (after-scan/b04 without, finished 3.34 s; b05 with, finished 4.33 s; ROUGH). Total from
  page open to glasses in this test: about 25 s of waiting plus about 4 s, because the head
  had to come close first.
- After that, front light: glasses through the fast shake (b05-b09), nod (b28-b34), tilt
  (b35-b41), near (b43-b44). **Lost** ("LOST FOCUS?", screen dark) once in the turn (b20)
  and when the head was far (b47-b48, eyes about 50 px apart).
- Tilt (b40): the frame looks tilted more than the head, one lens low on the cheek
  (judgement from one picture). Shake (b06): the frame looks a little behind the head.
- Lenses: blue-green gradient tint with reflections. No shadow on the face.

Advantages seen: a face analysis step (size class, face shape, suggested shapes) that the
others do not show; stays on through the fast shake once started.
Disadvantages seen: the shopper must come close and press "Scan your Face" before any
glasses show; at a normal sitting distance nothing happens; the screen blacks out on a
turn or when farther away; no consent notice before the camera starts.

### 7. DeepAR / ShopAR (London, owned by Zalando), developer kit + 3D platform: TESTED, works (front light)

Tested 02:12 to 02:15. Address (from r2 1.3):
`https://www.shopar.ai/collection/glasses?product=64ef6a1267b04264b123ff80&mode=ar`
(frame "Jimmy Choo Megs - Black"). Live video, full window; the camera opens on page load
because of `mode=ar` in the address; no consent step; a row of about 20 frames to pick.

What happened (`front/` 56 shots from the navigation, `sheet-start.png`, `sheet-rest.png`,
`sheet-zoom.png`, opened):

- White page with a loading bar (b04, finished 4.19 s); **camera picture and glasses
  together between 4.2 s and 4.4 s after the navigation** (b05, finished 4.44 s; ROUGH):
  the fastest of all, and it counts from opening the page, not from a click.
- In b05 the head still faces the camera (video's still part); the turn starts after.
  (Corrected 03:03: I had written "started during the turn"; that was wrong.)
- Whole loop, front light: glasses on in all 51 pictures after 4.2 s: turn, nod, tilt,
  near/far and the fast shake (b41-b46).
- The 3D frame is detailed: glitter in the acetate, a metal arm with a logo (b52); the
  arm runs back to the front of the ear (b12, b52). Chin up (b18) the arms point down
  beside the cheeks; chin down (b21) they rise over the ears.
- Lenses: grey tint with a soft reflection of a bright room (a stock picture, not this
  room). No shadow of the frame on the face.

Advantages seen: fastest start (about 4 s from opening the page); never lost the face;
the most detailed frame of those tested so far (my judgement).
Disadvantages seen: no shadow on the face; lens reflection is not the real room; no
consent notice before the camera starts; the camera opens on page load (in a real browser
Chrome would first ask the shopper; my test Chrome allows the camera without asking, for
every product).

### 8. Jeeliz (France, WebAR.rocks), eyewear specialist: TESTED, works (front light)

Tested 02:14 to 02:18. Address: `https://jeeliz.com/`, button "TRY OUR LIVE DEMO NOW"
(the only demo link on the home page; the others go to its Shopify app). Live video in a
window over the page; no consent step.

What happened (`front/` 56 shots after the click, `sheet-start.png`, `sheet-rest.png`,
`sheet-zoom.png`, opened):

- "LOADING..." still in b02 (finished 4.54 s; the page was busy, that picture took 2.9 s);
  camera picture and glasses together in b03 (finished 5.19 s): glasses between 4.5 s and
  5.2 s after the click (ROUGH).
- In b03 the head is turned (seen), so no frontal face needed.
- Whole loop: glasses on in every picture after 4.5 s: turn, nod, tilt, near/far, shake.
- Turn (b13): the near arm fades out toward the ear instead of being cut at the ear (a soft
  way to hide the arm behind the ear).
- Fast shake (b38, b40) and turn (b13): **a ghost copy of the frame** is drawn beside the
  frame, as if two positions were blended. It looks like a double image.
- Chin up (b16-b17): both lenses turn bright white-green, like a mirror catching a light;
  it looks wrong on this head (my judgement).
- Lenses: dark green tint. No clear shadow of the frame on the face.

Advantages seen: fast start (4.5-5.2 s from the click); never lost the face; the arm fades
behind the ear instead of a hard cut.
Disadvantages seen: double image of the frame in fast moves; lenses flash white when the
chin is up; no consent notice; no shadow.

### 9. WebAR.rocks.face glasses demo (free MIT code by Jeeliz's makers): TESTED, works (front light)

Tested 02:16 to 02:20. Address `https://webar.rocks/demos/face/demos/VTOGlasses/` (link
found in the project's GitHub README; webar.rocks's home page itself links only to GitHub).
Live video in a tall phone-shaped box; buttons "Glasses 1 / Glasses 2 / No glasses / Pause /
Resume / Resize / Capture". Camera on page load; no consent step.

What happened (`front/` 56 shots from the navigation, `sheet-start.png`, `sheet-rest.png`,
`sheet-zoom.png`, full picture `front/b33_t026405.jpg`, opened):

- Grey page; the screenshots stall at the start (page busy); camera picture between 5.7 s
  and 8.3 s (b07 grey, finished 5.68 s; b08 camera, finished 8.27 s); glasses between 9.0 s
  and 9.8 s after the navigation (b11 without, finished 9.03 s; b12 with, finished 9.83 s;
  ROUGH).
- Whole loop after that: glasses on in every picture checked (every second one of 44):
  turn, nod, tilt, near/far, shake.
- Chin up (b20): the frame sits up on the brow, above the eyes (my judgement). Turn (b42):
  the near arm fades out toward the ear, as in Jeeliz.
- Lenses: bright purple with a white highlight; no shadow.

Advantages seen: free code (MIT) that tracks the rendered head through the whole loop;
the same arm-fade as Jeeliz.
Disadvantages seen: 9.0-9.8 s to glasses; a demo, not a product (two frames, no sizing,
no catalogue); frame high with the chin up.

### 10. VirtualTry ("Virtual Try Glasses" on the Shopify App Store): TESTED, works (front light)

Tested 02:19 to 02:23. Address `https://www.virtualtry.shop/en/glasses_demo/` (the
listing's "View demo store" link, read from r1's saved copy of the listing), button "Try on".
Live video in a large dark window; three frames; a side panel with the frame's real
measures ("146.5 mm Frame width, 54 mm Lens width, 40 mm Lens height, 18 mm Bridge, 145 mm
Temple") and "Add to bag". No consent step.

What happened (`front/` 56 shots after the click, `sheet-all.png`, `sheet-face.png`,
`sheet-zoom.png`, full picture `front/b09_t008539.jpg`, opened):

- Camera picture with "Centre your face in the oval" by 5.8 s (b05, finished 5.83 s; b04
  at 3.38 s still dark); glasses between 5.8 s and 7.6 s after the click (b05 without, b06
  with, finished 7.59 s; ROUGH). In b06 the head faces the camera. (Corrected 03:03: I had
  written "started with the head turned"; b06 does not show that.)
- Whole loop: glasses on in all 51 pictures from b06: turn, nod, tilt, near/far, shake.
- Turn (b10, b51): the near arm runs back to the ear; in b51 its tip lies over the front of
  the ear (judgement). Chin up (b16) arms hang down over the cheeks; chin down (b20) they
  rise steeply beside the forehead.
- Metal browline frame with nose pads visible; lenses with a whitish sheen; no shadow.

Advantages seen: fairly fast (5.8-7.6 s); never lost the face; shows the frame's real sizes in mm
next to the try-on.
Disadvantages seen: arm tips can lie over the ear; whitish lenses; no shadow; no consent
notice.

### 11. GlassOn (Vietnam), eyewear specialist: TESTED, NOT WORKING here (no frame ever drawn)

Tested 02:20 to 02:27. The demo store from its Shopify listing,
`glasson-preview.myshopify.com`, is password-protected (`01_open.png`). I opened the live
listing `apps.shopify.com/glasson` and followed its own "View demo store" button inside the
page (it carries a one-time store pass, not written anywhere), which opened the store.
Button "Try on our frames".

What happened (`front/`, `live/`, `front2/`, `frame2/` bursts; sheets `sheet-all.png`,
`sheet-live.png`, `sheet-front2.png`, `sheet-frame2.png`; `03_consent_scrolled.png`; full
pictures `front/b55_t044010.jpg`, `front2/b55_t044016.jpg`; all opened):

- The widget opens first in "360°" mode ("3D view of the frame. No camera is used"): the
  view stayed **blank white for 44 s**.
- "Live": a consent notice (camera processed "only in your browser"; "an estimate of your
  face width may be kept in this browser"). "I Agree" stays grey until the notice is
  scrolled to the end; then it can be clicked.
- After "I Agree": camera picture at 0.8 s, but **no glasses in 44 s**, through the whole
  head loop, and no message.
- Second method: closed it and opened another frame (GDM1004B-3A): "Loading model..." then
  blank in the 360° view again, 22 s.
- The page did load its parts (read from the page's resource list): a TensorFlow.js face
  model, an iris model, a glasses-removal model and a head shape used to hide the arms.
  No glasses 3D file showed in that list.
- So the frame never drew on this PC in Chrome, with or without a face. Whether its face
  tracker accepts the rendered head is NOT known. That it loads an iris model suggests it
  may look for open eyes (the head's eyes are closed): NOT VERIFIED.

What it shows anyway: GlassOn ships a glasses-removal model and a head-shaped hider in the
browser, which none of the other demos showed. Disadvantage seen: on this PC the frame
never appeared at all, with no error shown to the shopper. **Added 03:30:** GlassOn's
engine does work with the rendered head on Owndays' site (section 28); the failure here is
its own demo store's frames.

### 12. GlassFace Try-On (Lingquay, Shopify app, listed 2 Dec 2026): TESTED, works (front light)

Tested 02:25 to 02:30. Demo store reached through the live listing's "View demo store"
button (store pass not written anywhere); the store's home page is Shopify's sample data,
the glasses are under "Catalog" (`/collections/all`); product "NOA glass", button "Try on".
Live video in a window; no consent step.

What happened (`front/` 56 shots after the click, `sheet-all.png`, `sheet-face.png`,
`sheet-bottom.png`, full picture `front/b11_t009058.jpg`, opened):

- Dark loading screen in b02-b05 (b05 finished 4.16 s); camera and glasses together in b06,
  finished 8.02 s (that picture took 3.2 s: page busy). Glasses between 4.2 s and 8.0 s
  after the click (ROUGH; corrected 03:03 from "4.8 s").
- Whole loop: glasses on in all 50 pictures from b06: turn, nod, tilt, near/far, shake.
- On screen: "Drag the glasses up or down · Swipe up to wear them on your head"; below,
  "Measuring your face" with a progress bar, "PD ... mm · Know your PD?", "Make size exact",
  and "Sizes are estimates for choosing a frame, not for a prescription."
- **The pupil-distance number moved while the head moved** (finish times): 81.6 mm at
  8.0 s (b06), 77.2 at 11.5 s (b14) and 17.9 s (b22), 76.7 at 24.3 s (b30), 70.1 at 30.7 s
  (b38), then 70.1 mm with "Frame width 153 mm · 53-21" at 37.2 s (b46). A drift of 11.5 mm
  over about 23 s. The head's true size is not known
  (`scripts/rig/README.md`), so I cannot say which number is right; the eyes are closed,
  so it is not measuring irises.
- Chunky black frame; lenses with a light sheen; no shadow.

Advantages seen: never lost the face once started (glasses 4.2-8.0 s); tells the shopper the size is an
estimate and offers to make it exact; lets the shopper slide the glasses on the nose.
Disadvantages seen: the size estimate wanders by about 11 mm before it settles; no shadow;
no consent notice. The demo store's home page is Shopify sample data, so a shop owner has to
find the glasses under "Catalog".

### 13. LessLens: Glasses Try-On (LessLens Inc., Shopify app): TESTED, works (front light)

Tested 02:28 to 02:32. Demo store through the live listing's "View demo store" button
(`lesslens-nettest.myshopify.com/products/test-frame`, product "Browline Classic", $99),
button "Try on virtually". The live view replaces the product picture on the page; buttons
for a ruler (size) and a photo. No consent step.

What happened (`front/` 56 shots after the click, `sheet-all.png`, `sheet-face.png`,
`sheet-zoom.png`, full picture `front/b22_t017602.jpg`, opened):

- Camera picture by 1.0 s (b01, finished 1.01 s); glasses between 4.5 s and 7.2 s after the
  click (b04 without, finished 4.46 s; b05 with, finished 7.23 s; ROUGH; corrected 03:03
  from "4.5 s"). Then **the page froze**: the next picture (b06) was asked at 7.2 s and
  finished only at 13.0 s.
- Whole loop: glasses on in all 51 pictures from b05: turn, nod, tilt, near/far, shake.
- Turn (b38, b50): the near arm runs back to the front of the ear. Lenses dark with a
  reflection; gold bridge detail visible. No shadow.

Advantages seen: camera in about 1 s, glasses in 4.5-7.2 s; never lost the face; the try-on
sits in the product picture's place, not in a pop-up.
Disadvantages seen: a freeze of about 6 s just after start (one picture took 5.7 s); no shadow;
no consent notice.

### 14. TryOnMe Glasses by AI (Akeans LLC, Shopify app): TESTED, **refuses a 640x480 camera**; with the limit lowered by me it works as a flat 2D picture

Tested 02:31 to 02:37. Demo store through the live listing's "View demo store" button
(`akeans-tryonmeglasses.myshopify.com`); the store is password-protected and its own title
says "(Password: demo)", so I entered that published demo password (not an account, not
personal data). Product "Full Rim Eye Glass", "Try On Virtually".

What happened (`front/`, `front2/`, `start/`, `relaxed/` bursts; `sheet-all.png`,
`sheet-front2.png`, `sheet-start.png`, `sheet-relaxed.png`, `sheet-zoom.png`; full pictures
`front/b55_t044001.jpg`, `front2/b55_t044014.jpg`; all opened):

- Consent window ("Local Processing Only", "No Server Upload", "No Biometric Data", an
  optional "AI Assistant" that uses the microphone); a tick box must be ticked before
  "Continue" works. Ticked, then "Continue".
- Then a black window with **"Cannot access camera. Please allow permissions."**, also
  after "Start Camera". Camera permission was in fact given: a plain camera request from
  the same page worked (640x480).
- Cause, recorded from the page: it asks the camera for at least 1280x720 and at least 24
  frames a second (`width min 1280`, `height min 720`, `frameRate min 24`); my test camera
  gives 640x480, so Chrome answers "OverconstrainedError: width". **The message the shopper
  sees ("allow permissions") is wrong**: the real cause is the camera's resolution. A
  shopper with a camera under 1280x720 is shut out and told the wrong reason.
- Second method (a change on my side, inside the test page only): I removed the minimums
  from its camera request. Then: glasses between 2.3 s and 2.7 s after "Start Camera"
  (relaxed/b00 without, finished 2.30 s; b01 with, finished 2.67 s); glasses on in
  every picture of the loop.
- What it draws: a **flat 2D picture of the frame**, no arms in any view. When the head
  turns (b08, b40) the picture does not turn; it slides sideways and hangs over the
  background. The frame is **wider than the face** (b31, b52: it reaches past both cheeks;
  my judgement, no measurement).
- Thin gold frame; no lenses visible as glass; no shadow.

Advantages seen: clear privacy notice; once the camera opens, fast (2.3-2.7 s) and it keeps
the face.
Disadvantages seen: shuts out cameras below 1280x720 with a misleading "permissions"
message; a flat 2D frame with no arms that does not turn with the head; frame too wide.

### 15. YouCam (Perfect Corp, Taiwan), cross-category platform, Shopify demo store: NOT TESTED (its server is blocked from this PC)

Tried 02:29 to 02:31. Perfect Corp's own site fails from this PC (r2). Second method: its
Shopify listing `apps.shopify.com/youcam-makeup-official`, "View demo store" →
`youcam-demo-store.myshopify.com`, menu "Virtual Glasses" → `smb-test01.myshopify.com`,
product "Bailey" (`03_product.png`, opened): **no try-on button** on the page. The page's
resource list shows its plug-in calling `demo2.perfectcorp.com/smb-api/authorize.action`
with status 0 (failed), the same blocked site. So the try-on never loads here. Not known
whether it would work from another network.

**See r7 (added 03:35):** agent r7 found Perfect Corp's glasses demo on its second domain,
`https://www.makeupar.com/business/showcase/online-service/eye-wear`, and it works with the
rendered head: glasses in 22 of 22 front-light and 23 of 23 back-light shots, a strong
whitish lens glare, "PD 65" shown before a frame is picked
(`docs/research/r7-snapchat-and-big-platforms.md`, section 2.2). Perfect Corp's engine also
works inside GlassesUSA (section 24).

### 16. Eye Fit / TouchTry (Shopify app "Eye Fit"): TESTED, works (front light)

Tested 02:36 to 02:40. Address `https://touchtry.com/eyewear/` (the listing's demo link,
from r1's saved copy). First a "Checking your browser before accessing touchtry.com. Please
wait for up to 5 seconds" page: an automatic wait, nothing to solve; I waited 8 s and the
page came (`01_open.png`, `02_after_wait.png`). Button "Try on" opens
`touchtry.com/eyewearAR/eyewear/ar_view.php`, a bare page with developer buttons "Load GLB /
Mesh / Occluder / Settings". No consent step.

What happened (`front/` 56 shots after the click, `sheet-all.png`, `sheet-face.png`, full
picture `front/b19_t015207.jpg`, opened):

- Loading circle in b04 (finished 3.33 s); camera and glasses with "Initializing AR
  system..." in b05, which was asked at 4.0 s but finished at 8.23 s (page busy). Glasses
  between 3.3 s and 8.2 s after the click (ROUGH; corrected 03:03 from "4.0 s").
- Whole loop: glasses on in all 51 pictures from b05: turn, nod, tilt, near/far, shake.
- Chin down (b22-b23): the frame's edges turn bright white for a moment (a rendering
  glitch, seen at sheet size). Lenses grey-tinted; no shadow.

Advantages seen: never lost the face once started; an "Occluder" option (hiding
the arms behind the head) is offered.
Disadvantages seen: a bot-check wait page before the demo; 3.3-8.2 s to glasses with the
page frozen for about 4 s; white
flash on the frame with the chin down; the demo page looks like a developer tool, not a shop.

### 17. Acep TryLive (France), eyewear specialist for opticians: TESTED, works (front light)

Tested 02:38 to 02:42. `https://www.aceptrylive.com/online-demo/` holds an iframe
`https://demo-eyewear.trylive.com/`, which I opened directly. Its start page gives "4 tips":
"Start in a well lit environment, without backlight", "**Face the camera directly (don't
turn your head to the side)**", "Make sure your head is uncovered and you are not wearing
glasses", "**Wave your hand in front of the camera if the fitting is incorrect**". Button
"TRY ON". No consent step.

What happened (`front/` 56 shots after the click, `sheet-all.png`, `sheet-face.png`, full
picture `front/b07_t005612.jpg`, opened):

- Camera and glasses together between **1.1 s and 2.0 s** after "TRY ON" (b01 loading,
  finished 1.09 s; b02 with glasses, finished 1.98 s; ROUGH): the fastest from a click.
- Whole loop: glasses on in all 54 pictures from 1.6 s: turn, nod, tilt, near/far, shake.
- Turn (b07, b11-b12): the near arm runs to the ear and its end lies over the ear
  (judgement). Thin round frame; lenses with a whitish sheen; no shadow.
- Catalogue by gender, type and brand (BOSS, Burberry, Carrera, Christian Dior, ...).

Advantages seen: fastest start after the click; never lost the face in this loop.
Disadvantages seen: its own tips tell the shopper not to turn the head and to wave a hand
to reset a wrong fit (an admitted weakness); arm end over the ear; no shadow.

### 18. Other Shopify apps: AI Frame, Stillsweb, Jeeliz's Shopify store

- AI Frame (`aiframe.app`, opened 02:40, `aiframe/01_open.png`): its home page says
  "Product sizing & product visualisation for Shopify" with "Your photo"; r1 recorded it
  as generated images, not live. NOT TESTED as a live try-on: it is not one.
- Stillsweb Eyewear VirtualTryOn (India): r1's saved listing has no demo store link
  (`demo_links.py` found none). NOT TESTED: no demo to open.
- Jeeliz's Shopify demo store (`jeelizdemo1.myshopify.com`): not opened; Jeeliz's own live
  demo was tested (section 8). Left out for time, same maker.

## Retailers' own try-on pages

### 19. Warby Parker (USA), retailer, in-house: TESTED, works (front light)

Tested 02:40 to 02:45. `https://www.warbyparker.com/eyeglasses` (the site opened normally in
Chrome; r2's script had been refused), first product "Alden", button "Try on" on the tile.

What happened (`front/` and `front2/` bursts, `sheet-all.png`, `sheet-front2.png`,
`sheet-zoom.png`, full picture `front/b55_t044009.jpg`, all opened):

- A window "Ready to look at your camera?" with a tick box: "you agree to let Warby Parker
  use face-scanning tools (e.g., Virtual Try-On) that leverage your camera's 2D measurement
  technology to capture facial data points ... to place frames on your face to scale and in
  realistic position, and to determine your face shape and size. We do not store this
  data." and a button "I'm ready".
- **Seen: behind that window the camera was already running and glasses were already
  drawn on the face, before the box was ticked** (`front/b55_t044009.jpg`, dimmed but
  visible). Camera on by 4.2 s after "Try on" (front/b05, finished 4.22 s).
- After the tick and "I'm ready": a countdown "Look at your camera in... 3, 2, 1", a blue
  flash "Look at your camera" (a capture, I take it for the size measurement), then
  glasses between **4.5 s and 5.4 s** after "I'm ready" (front2/b05 blue flash, finished
  4.49 s; b06 with glasses, finished 5.39 s; ROUGH).
- Whole loop: glasses on in all 49 pictures from b06: turn, nod, tilt, near/far, shake.
- Turn (b18): the near arm **stops short of the ear**, ending in the air in front of it.
- Size: the frame looks narrower than this face at every distance (b43): my judgement; the
  head's true size is not known.
- Lenses with a whitish sheen; no shadow.

Advantages seen: a size step (countdown and capture) before the try-on; never lost the face.
Disadvantages seen: tracking and drawing run before the shopper ticks the consent box (as
seen); a 3 s countdown adds wait; arm ends short of the ear on a turn; no shadow.

### 20. Zenni Optical (USA), retailer, runs Fittingbox: TESTED, works (front light)

Tested 02:43 to 02:48. `zennioptical.com/b/eyeglasses` gave "Oops! We were unable to find a
match"; from the home page I opened product "Rectangle Glasses #4443112" ($31.95). The
first click on "Try On" did nothing because the cookie banner was over the page; after
"Accept All Cookies" (it had "Cookies Settings" but no plain reject), "Try On" opened a
window from `vto-advanced.fittingbox.com` (the same Fittingbox notice "We detect generic
points on your face"), then "I agree".

What happened (`front/`, `front2/`, `front3/` bursts; `sheet-all.png`, `sheet-front2.png`,
`sheet-front3.png`; full picture `front/b55_t044002.jpg`; all opened):

- Fittingbox's consent by 5.7 s after "Try On" (front2/b07, finished 5.74 s). After "I
  agree": camera with a loading mark by 2.6 s (front3/b03), green face box without glasses
  at 6.7 s (b08), glasses at 7.4 s (b09): glasses between 6.7 s and 7.4 s (ROUGH).
- Turn, nod, tilt, near/far: glasses on. **Fast shake**: glasses missing in 3 of 5 pictures
  from 32.2 s to 35.3 s (b40, b42, b43 without; faint glasses in b41 and b44, as the checker
  found; back fully at b45, 36.2 s). (Corrected 03:03 from "about 4 s without glasses".)
- A frame list beside the camera; "Upload photo" offered.

Learned: the same engine behaves the same inside a big retailer: about 13 s from "Try On"
to glasses (about 5.7 s to the consent, 6.7-7.4 s after it, plus the shopper's own reading
time), and the fast-shake drop-out.

### 21. Clearly (Canada; EssilorLuxottica's own "Virtual Mirror"): TESTED, works (front light)

Tested 02:46 to 02:52. `clearly.ca/eyeglasses` showed no product tiles (`02_list.png`);
cookie banner "REJECT ALL" clicked; "Men's glasses" (`/en-ca/men-glasses`, 962 results),
first tile "Ray-Ban Meta (Gen 2) Blayzer Optics", link "Try them on".

What happened (`front/` and `front2/` bursts, `sheet-all.png`, `sheet-front2.png`,
`sheet-face.png`; full pictures `front/b55_t044013.jpg`, `front2/b20_t016028.jpg`; opened):

- After "Try them on": grey overlay from 2.4 s, a white loading box 8.8 s to 13.6 s, then
  by 15.3 s (front/b19, finished 15.33 s) "Welcome to Virtual Mirror" with a long notice: "We need your consent to
  proceed and process your potential biometric data ... processed in real-time on your
  device. When certain features are selected, such as taking a photo or video or uploading
  your photo, the potential biometric data will be stored for a brief period of time not to
  exceed one week", and Luxottica's full privacy policy (it names oakley.com, ray-ban.com,
  sunglasshut.com, lenscrafters.com, targetoptical.com, glasses.com and others). "CONTINUE"
  clicked.
- After "CONTINUE": camera with a loading circle on the nose by 2.1 s (b02, finished
  2.11 s); glasses between 5.1 s and 11.4 s (b06 without, finished 5.12 s; b07 with, asked
  at 5.6 s but finished at 11.35 s: the page froze for 5.7 s; ROUGH). So about 20 to 27 s in
  all from "Try them on" to glasses, counting the notice.
- Three modes: LIVE / UPLOAD / VIDEO. Price and "SELECT LENSES" under the camera.
- Whole loop after that: glasses on in all pictures: turn, nod, tilt, near/far, shake
  (b38-b42). The Ray-Ban Meta frame shows its logo and camera dots.
- Lenses with a whitish haze over the eyes; no shadow.

Advantages seen: never lost the face; live, upload and video modes in one place; the
detailed frame model.
Disadvantages seen: slow (about 20-27 s from the click to glasses, counting the notice); a
long legal notice before the camera; the notice says photos/videos may be kept up to a week;
a stall after start; no shadow. Glasses.com loads the same script (r2) and was not opened
again.

### 22. Lenskart (India), retailer's own (website): TESTED, works, **photo mode, not live**

Tested 02:50 to 02:55. `https://www.lenskart.com/eyeglasses.html` (2,681 items). The first
click on "3D Try-on" did nothing: the cookie window covered the page (`front/b55_t044007.jpg`);
"Accept Only Necessary" clicked; then "3D Try-on SETUP NOW".

What happened (`front/`, `front2/`, `photo/` bursts; `sheet-all.png`, `sheet-front2.png`,
`sheet-photo.png`; full pictures `front2/b02_t001602.jpg`, `photo/b28_t022411.jpg`; opened):

- "SETUP 3D TRY ON": the camera is live at once (no consent notice), the background is
  blurred, a box shows the face, the words "FACE A LIGHT SOURCE, ALIGN YOUR FACE, TAKE OFF
  YOUR GLASSES, AND TUCK YOUR HAIR BEHIND YOUR EARS", and a "TAKE PHOTO" button. The live
  view only frames the face; no glasses are drawn on it (44 s watched).
- After "TAKE PHOTO": "processing", and by 1.7 s (b02, finished 1.73 s) the product list shows **the one still
  photo** (mirrored) in every tile with that tile's frame drawn on it; "3D Try-on ACTIVE".
  More tiles fill in over the next seconds.
- On the photo the frames sit on the eyes; see-through lenses; no shadow. Because it is
  one photo, nothing follows the head: no turn, nod or tilt can be tried.

Advantages seen: very fast once the photo is taken (whole catalogue page dressed in about
2 s); the shopper sees many frames side by side.
Disadvantages seen: not live (one frontal photo); must take glasses off (its own words); no
consent notice before the camera opens. This matches the owner's own test (`docs/02`).

### 23. Vision Express India, retailer, runs GlamAR: TESTED, works (front light)

Tested 02:53 to 02:56. `visionexpress.in` → "Eyeglasses for men" → product "Black Square
Frame for Men" (`/product/black-square-frame-for-men-17520568`), button "TRY-ON".

What happened (`front/` 56 shots after the click, `sheet-all.png`, opened):

- Black 0 to 1.6 s; GlamAR's loading screen 2.4 s to 8.8 s; camera with "Loading Model"
  9.6 s to 12.0 s (asked times); **glasses between 13.4 s and 14.0 s** (b16 without,
  finished 13.39 s; b17 with, finished 13.96 s; ROUGH). No consent step seen.
- Whole loop after that: glasses on in all pictures: turn, nod, tilt, near/far, shake.

Learned: inside Vision Express the shopper waits 13.4-14.0 s from "TRY-ON" to glasses.
(GlamAR's own demo is known only as 9.7 s to about 18 s, so no comparison is made;
corrected 03:59.)

### 24. GlassesUSA (USA), retailer; **its try-on is Perfect Corp's** (its own consent says so): TESTED, works (front light)

Tested 02:55 to 03:00. `https://www.glassesusa.com/eyeglasses` (load event after 13.5 s),
first tile "Amelia E. Nettle", "Live Try On".

What happened (`front/` and `front2/` bursts, `sheet-all.png`, `sheet-front2.png`,
`sheet-face.png`; full pictures `front/b55_t044011.jpg`, `front2/b16_t012811.jpg`; opened):

- By 1.8 s (front/b02, finished 1.83 s) a window "Consent and agreement for use of virtual try-on tool": "GlassesUSA's
  VTO Tool is owned and operated by Perfect Corp. ("Perfect"), a third-party"; using it
  means agreeing to GlassesUSA's and Perfect's terms "including the Arbitration Agreement
  and Class Action Waiver", and consenting to "collection, capture, processing, possession,
  and disclosure of any facial image data, which may potentially be considered of a
  biometric nature". (r2 had "builder not shown"; this page names Perfect Corp.) "I Agree &
  Consent" clicked (owner's approval covers terms).
- Camera (dark) by 4.4 s (front2/b04, finished 4.37 s); glasses between 5.1 s and 6.0 s
  (b06 without, finished 5.08 s; b07 with, finished 5.96 s; ROUGH).
- Whole loop: glasses on in all 49 pictures from b07: turn, nod, tilt, near/far, shake.
- The camera picture looks softened, with less skin detail than in other products
  (`front2/b16_t012811.jpg`; my judgement). Lenses with a whitish sheen; no shadow.
- "Record your face to get the best sense of how the frames will fit you"; zoom buttons;
  photo and video buttons.

Learned: Perfect Corp's engine worked here through glassesusa.com even though
perfectcorp.com itself is blocked from this PC (section 15). Its legal wording is the
heaviest seen (arbitration, class-action waiver, biometric disclosure).

### 25. EyeBuyDirect (USA), retailer: TESTED, works (front light)

Tested 02:57 to 03:08. `https://www.eyebuydirect.com/eyeglasses`, first tile's "Try-on".
(Times from here on are finish times; sheets labelled with them.)

What happened (`front/` and `front2/` bursts, `sheet-all.png`, `sheet-front2.png`,
`sheet-face.png`; full pictures `front/b55_t044001.jpg`, `02_after_popup.png`,
`front2/b13_t010680.jpg`; opened):

- First a sales pop-up "Want Up to 45% Off? Sign up now" asking for an email: closed with
  its X, no email typed. Its fine print says the email is used by "Luxottica Group S.p.A".
- Behind it: "Welcome to Virtual Try-On! ... Any information gathered will be stored on your
  device and will not be shared nor stored by EyeBuyDirect", the question "**Are you a
  resident of either Illinois or Washington?**" (No/Yes; left at "No", true for this test),
  and links to a Privacy Policy, a "BIPA Policy" and Terms. "Accept & Continue" clicked.
- Dark loading until 6.9 s; camera at 7.6 s; "Loading frames" 8.2 s to 10.7 s; glasses
  between 10.7 s and 11.7 s after "Accept & Continue" (b13 without, b14 with; ROUGH).
- Whole loop after that: glasses on in all pictures: turn, nod, tilt, near/far, shake.
- Panel: frame "Ashby", frame colour, size "L", "Lens Tint: Clear", a "FRAME FIT" button;
  photo, upload and video buttons. Lenses with a light sheen; no shadow.

Advantages seen: lens tint choice in the try-on; never lost the face; photo, upload and
video modes.
Disadvantages seen: slow (10.7-11.7 s after accepting, plus an email pop-up and a notice
before); asks the shopper's state of residence because of biometric laws (Illinois BIPA,
Washington); no shadow. Who built it: not shown on the pages I saw.

### 26. Mister Spex (Germany), retailer, runs Fittingbox: TESTED, works (front light)

Tested 03:06 to 03:11. `misterspex.de/brillen` → product `/p/pg/6832100` ("aboxofsweets x
Mister Spex cherry blossom"), button "Virtuell anprobieren". The first click was blocked by
the cookie banner; "Nur Notwendige" (only necessary) clicked, then the button again.

What happened (`front/`, `front2/` bursts; `sheet-all.png`, `sheet-banner.png`,
`sheet-front2.png`, `sheet-face.png`; full picture `front2/b08_t006600.jpg`; opened):

- A window with "FITTINGBOX" written on the camera view (confirms r2's code finding). **No
  privacy consent screen** appeared (unlike Fittingbox's own demo and Zenni).
- Black loading 1.8 s to 5.8 s; camera with the white search box at 6.6 s; glasses between
  11.4 s and 12.4 s after the click (b14 without, b15 with; ROUGH).
- Turn, nod, tilt, near/far: glasses on. **Fast shake**: no glasses in b40, b41, b42 (32.2 s
  to 33.9 s, search box back), glasses again in b43: the same drop-out as Fittingbox's demo
  and Zenni.
- Lens tint choices in the window: "Transparent", sunglass tints "Grau / Braun / Grün",
  "Selbsttönende Gläser" (self-tinting). Lenses with a whitish glare; no shadow.

Learned: a third site on Fittingbox shows the same two things: about 12 s to glasses on
this PC and losing the face on a fast shake.

### 27. Zoff (Japan), retailer, "EASee - Zoff Virtual Fitting" (Auglio inside, per r2's code finding): TESTED, works but slow (front light)

Tested 03:09 to 03:26 (stopped 03:11-03:22 by the account's usage limit, not by the page).
`https://www.zoff.co.jp/shop/` (load event after 13.8 s), section "VIRTUAL FITTING": "LIVE
camera ... real time ... from various angles" (my reading of the Japanese), banner "EASee
Zoff Virtual Fitting" clicked.

What happened (`front/` 56 shots after the click, `sheet-all.png`; `loop/` 45 shots,
`sheet-loop.png`; full pictures `02_vf.png`, `front/b49_t039443.jpg`; opened):

- A full-window try-on opened (page blank 5.3 s, black with a loading circle 6.3-6.7 s);
  camera picture by 7.9 s, with a loading circle on the face; **no glasses for about 31 s**;
  glasses between 39.1 s and 39.4 s after the click (b48 without, b49 with; ROUGH). No
  consent screen seen.
- Window: modes "ライブ / ビデオ / 写真" (live / video / photo), "レンズ選択" (lens choice),
  frame tabs (glasses, sunglasses, suggested frames), "PD計測" (PD measurement), price
  ¥12,200 and a save-photo button.
- Loop after glasses came (second burst): glasses on in all 45 pictures: tilt, near/far,
  shake, turn, nod. Thin metal frame; arms run back to the ears; lenses with a light
  sheen; no shadow.

Advantages seen: once running, never lost the face; live, video and photo modes; PD and
lens choice inside the try-on.
Disadvantages seen: **about 39 s from the click to glasses on this PC** (the slowest of the
working live products); the shop page itself took 13.8 s to load.

### 28. Owndays (Singapore site; majority owned by Lenskart): TESTED, works, live; **the window is GlassOn's**

Tested 03:25 to 03:30. `owndays.com/sg/en/products?category=eyeglasses` gave an "Error
Page"; `owndays.com/sg/en/eyewear/eyeglasses.html` worked; the small "Try on" icon on the
first tile clicked.

What happened (`front/` 40 shots, `sheet-all.png`, `sheet-start.png`; `later/` 20 shots,
`sheet-later.png`; full picture `later/b00_t000248.jpg`; opened):

- A black window with the "GO" logo (GlassOn's logo, as on GlassOn's own store) for about
  24 s; the window's edge carries the word "GlassOn" (`later/b00_t000248.jpg`). So this
  Owndays page uses GlassOn, not the Lenskart script r2 found in Owndays' code on
  2026-12-11 00:01 (r2 read a different page; both may exist). No consent screen seen.
- Camera and glasses together between 24.9 s and 25.9 s after the click (b29 logo, b30 with
  glasses; ROUGH). In b30 the frame sits off to one side of the face; in b31 (26.1 s) it is
  on the eyes.
- Live: the frame follows the turn, nod, tilt and near/far (`sheet-later.png`). A clear
  round frame with metal arms and nose pads, see-through lenses; no shadow.

Learned: (1) unlike Lenskart's own website (photo only), its Owndays site has a live
try-on; (2) GlassOn's engine does accept the rendered head: what failed in section 11 was
GlassOn's own demo store, not its tracking; (3) about 25 s of black loading window before
anything shows.

### 29. Specsavers (UK), retailer, runs Fittingbox (per r2): TESTED in **back light only**, works with a broken start

Tested 04:14 to 04:19, in the Chrome that was running the back-light video (so this is a
back-light test, not front light). `specsavers.co.uk/glasses` opened normally in Chrome
(r2's script had been refused) → "Men's glasses" → "Huntley Plus" → "Virtual Try-on". The
first click was blocked by the cookie window (those pictures were deleted, not kept);
"Reject all cookies", then "Virtual Try-on" again.

What happened (`back/` and `back2/` bursts, `sheet-back.png`, `sheet-welcome.png`,
`sheet-back2.png`, `sheet-prompt.png`, `sheet-later.png`; opened):

- "Welcome to Virtual Try-on. Hit Let's go! and allow access to your camera ... **you don't
  even need to take any current glasses off, Virtual Try-on does that for you.** It's like
  magic." and "How we use your data". "Let's go!" clicked.
- Loading screens ("We're just loading your next... face framers / mood lifters") to 3.3 s;
  camera at 5.0 s; a **guided face scan**: "Please position your face within the target"
  with arrows asking the head to turn (12.9 s to 19.4 s), then "Perfect! Don't move." (25.7 s).
- **At 25.7 s and 28.9 s the picture is broken**: the face shows as a smeared double copy
  (two pairs of eyes), and the glasses are drawn low, over the nose and mouth
  (`sheet-prompt.png`, b32 and b36). My judgement: the face copy taken during the scan was
  laid back on the video in the wrong place (it looks like the glasses-removal layer).
- From 33.7 s the face looks normal and the glasses sit on the eyes (b42, b54); in between,
  pictures with the search box and no glasses at 30.5-32.1 s and 35.4-37.0 s.

Learned: Specsavers adds a scan step and glasses removal on top of Fittingbox; in back
light that step produced a visibly broken face and misplaced glasses for several seconds,
and about 27 s passed from "Let's go!" to glasses on the eyes.

### 30. SmartBuyGlasses: opened, NOT TESTED

`smartbuyglasses.com` opened normally in Chrome at 04:14 (r2's script had been refused). Its
try-on was not opened: it runs Fittingbox (r2), already seen on four sites; left out for
usage and time.

## Other light: dim, side light, back light

First pass 03:31 to 03:54 (`scripts/rig/survey/lights.ps1`, visible window, log
`logs/survey-lights.log`): eight products, each with the dim, side and back videos, 56
pictures 0.8 s apart after the start click (or the navigation), in a fresh Chrome per video
(window 1280x860). Sheets: `results/rig/survey/lights/<product>.png`, one row per light,
every 4th picture (14 per light), cropped to the face, labelled with finish times; all
opened. "On" below means glasses on the face in every sampled picture after the first one
with glasses. Only every 4th picture was looked at, so a drop shorter than about 3 s could
be missed.

| Product | Dim | Side light | Back light |
|---|---|---|---|
| DeepAR ShopAR | on from 9.8 s (6.6 s still loading) | on from 6.5 s | on from 7.5 s |
| Jeeliz | on from 6.6 s | on from 3.7 s; lenses brighten on the lit side | on from 3.4 s |
| Acep TryLive | on from 3.3 s | on from 3.3 s | on from 3.3 s; in b12 (9.8 s, turn) the frame sits off the eyes onto the cheek |
| VirtualTry | "Finding your face" at 3.4 s; on from 12.2 s | "Centre your face in the oval" at 11.5 s; on from 14.7 s | on from 5.1 s |
| GlamAR | **"For the best experience, make sure you're in good lighting conditions"** at 10.1 s and 13.0 s; on from 16.2 s | on from 9.9 s | "Loading face tracking" to 12.9 s; on from 17.6 s |
| WebAR.rocks.face | on from 6.6 s | on from 6.6 s | on from 3.5 s |
| Camweara | NOT TESTED in this pass: the click on "Try Live" landed off screen (y=1549), the try-on never opened | same | same |
| Auglio | NOT TESTED in this pass: the click hit the consent's text, not its "I Agree" button | same | same |

What this says (judgement): none of these six lost the rendered head in dim, side or back
light in the sampled pictures; the light mostly changed the START time (VirtualTry 12-15 s in
dim and side light against 6-8 s in front light; GlamAR 16-18 s and a low-light warning).
These start times are ROUGH and include page loading on a fresh profile.

Second pass 03:57 to 04:07 (`scripts/rig/survey/lights2.ps1`, log
`logs/survey-lights2.log`) for Auglio and Camweara; Fittingbox (its button was again not
found by the script) and Perfect Corp (its try-on did not open from the script) were then
run by hand, 04:08 to 04:14. The failed first-pass pictures of Auglio and Camweara, and the
failed scripted Perfect Corp bursts, were moved to `pass1-failed/` in each folder
(`scripts/rig/survey/split_pass1.py`). Same sheets and same meaning of "on":

| Product | Dim | Side light | Back light |
|---|---|---|---|
| Fittingbox | search box to 6.8 s; on from 9.9 s; **no glasses 32.1 s to 38.5 s** (3 sampled pictures, search box: the fast shake and after); back at 41.8 s | on from 9.8 s; no glasses at 32.3 s (one sampled picture); back at 35.4 s | glasses already at 4.6 s; none at 6.6 s; on 9.8 s to 32.3 s; **no glasses from 35.4 s to the end of the run (41.8 s)**: after the shake it did not come back in 6 s |
| Auglio | on from 9.1 s | on from 6.5 s | on from 6.5 s; in b44 (35.4 s) the frame sits off to one side of the face |
| Camweara | loading circle to 15.9 s; on from 18.8 s | on from 13.1 s | loading to 15.4 s; on from 18.2 s |
| Perfect Corp (makeupar.com, frame "Howell") | on from 5.0 s; strong whitish glare on the lenses | on from 5.1 s | (r7: 23 of 23) |

Sheets: `lights/fittingbox.png`, `lights/auglio.png`, `lights/camweara.png`,
`perfectcorp/sheet-dim.png`, `perfectcorp/sheet-side.png`; all opened.

What the lights showed overall (judgement, from sampled pictures only): each of the ten
products run in other light held the rendered head in dim, side and back light once it had
started; light changed mostly the start time. The one engine that kept DROPPING the face
was Fittingbox, on the fast shake, in every light, and in back light it had not recovered
6 s later. Low light made GlamAR warn the shopper. Not run in other light: Warby Parker,
the retailers on vendor engines, GlassFace, LessLens, Eye Fit, TryOnMe, KiXR (left out for
usage and time).

## What this work did NOT test

- Not reachable or not live: Banuba (its glasses demo link opens lipstick); YouCam's Shopify
  store (perfectcorp.com blocked here; r7 tested Perfect Corp on makeupar.com); Stillsweb (no
  demo); AI Frame (photo-based).
- Opened or known but not tried, for usage and time: SmartBuyGlasses (Fittingbox), Glasses.com
  (same Luxottica script as Clearly), Jeeliz's Shopify store (same maker as the Jeeliz demo).
- Not tried at all: phone apps (Warby Parker, Lenskart, GlassesUSA, Rounz, Topology, Amazon's
  try-on, which r2 found is app-only); no phone emulation was needed for any web page I
  tested, so none was used. Sites that fail SSL from this PC (Ray-Ban, Sunglass Hut, Ace &
  Tate, JINS, Titan Eye+, Visage, ModiFace, metadome) were not retried (r2 recorded them).
  Firms with no public demo (Kivisense, mirrAR, Ditar, Snap) were not tried.
- Not measured: lag, placement error in pixels, frame rate, CPU load. Times here are ROUGH
  screenshot times; r6 measures properly.
- Other light not run for the products listed just above.
- The rendered head has closed eyes and no hair: products that need open eyes (iris) or
  that handle hair over the arms were not fairly tested on those points.

## Learned for a product better than Fittingbox (my judgement, from what I saw)

1. **Start-up is the weakest point everywhere.** From the shopper's click to glasses on the
   face on this laptop: 1-2 s (TryLive) and about 4-5 s (ShopAR, Jeeliz), but 7.5-14 s for
   Fittingbox and its retailers, about 20-27 s for Clearly and Specsavers, 25 s for Owndays
   and 39 s for Zoff, often with consent windows, "loading model" screens and page freezes
   of 4-6 s. Fittingbox's claim "under 400 milliseconds" was NOT TESTED here: r5 timed only
   rough start-up from screenshots, not the delay of each frame; see r6. (Corrected by the
   lead after checker v2; it said "was not seen on this PC", which read as tested and failed.)
2. **Fittingbox drops the face on fast head movement**, on its own demo, on Zenni, Mister Spex
   and Specsavers, in every light, and in back light it had not come back after 6 s. Several
   smaller products (Auglio, ShopAR, Jeeliz, GlassFace, LessLens, VirtualTry, Camweara) held
   the same shake. Fast re-finding of the face is a measurable place to beat it.
3. **Nobody looks like a photo.** No product drew any shadow of the frame on the face; lens
   reflections are a stock picture or a whitish glare (Perfect Corp, Camweara, Clearly,
   GlassesUSA); arms stop short of the ear (Warby Parker) or lie over it (VirtualTry,
   TryLive); with the chin up or down several draw arms wrongly; Jeeliz shows a double image
   in fast moves; TryOnMe is a flat 2D picture. Light-matched lenses and contact shadow are
   open ground.
4. **Size is guessed, not measured.** A default 60 mm pupil distance (GlamAR), "PD 65" before
   any measuring (Perfect Corp, per r7), GlassFace's estimate wandering from 81.6 to 70.1 mm,
   frames that look too narrow (Warby Parker) or too wide (TryOnMe). All of them gave sizes
   for a head whose real size is unknown and whose eyes are closed.
5. **Many failures are not in the tracker but around it**, and they are silent or
   misleading: TryOnMe refuses cameras under 1280x720 and says "allow permissions"; GlassOn's
   demo store never draws a frame and shows no error; Banuba's glasses link opens a lipstick
   demo; Perfect Corp's own domain is blocked on this network; KiXR does nothing until the
   face comes close; Warby Parker tracks behind its consent box before it is ticked; the
   legal steps differ wildly (none at Camweara, ShopAR, Jeeliz; arbitration and class-action
   waiver at GlassesUSA; state-of-residence question at EyeBuyDirect; up to a week of photo
   storage at Clearly). A better product must work on low-resolution cameras and filtered
   networks, say clearly what went wrong, and get consent right, the same way on every site.

Also seen: Lenskart's own website is photo-only, while Owndays (majority owned by Lenskart)
runs a live try-on from GlassOn.

FINISHED 04:20

