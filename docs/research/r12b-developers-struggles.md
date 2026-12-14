# r12b: What developers ran into while building try-on and face tracking

Researcher r12b. Started 2026-12-11 10:57 (read from the clock). Deadline 12:00.

The owner's request (2026-12-11, 10:53): "i just want to identify the real pain while the
development of this because till now in this world very few people make this then definitely
there are some challenges where people making time to fix, so this thing i need to beforehand
understand when i am going to design the system".

What this file covers: what developers wrote in public places while building glasses try-on
and face tracking: GitHub issues of open-source projects, Stack Overflow and developer forums,
the official browser and platform documents that set hard limits, and the "challenges" or
"limitations" sections of research papers. The vendors' own changelogs, help pages, blogs and
patents are covered by researcher r12a, not here.

Labels:
- POST: a developer's post or issue (one person's report; not checked by us)
- COMPANY: an official document of the maker of the browser, phone system or library
- PAPER: a research paper or survey
- JUDGEMENT: my own reading of the evidence

Words used:
- face mesh / face landmarks: the points (468 or 478) that a face-tracking model puts on the face
  in each camera picture
- jitter: small shaking of the drawn glasses when the head is still, because the points move a
  little from picture to picture
- occluder: an invisible 3D head drawn only into the depth buffer, so that the parts of the
  glasses arms behind the head and ears are hidden
- WebGL / WebGPU: the two ways a web page draws 3D with the graphics chip (WebGPU is the newer)
- getUserMedia: the browser call a web page uses to open the camera
- in-app browser: the web window inside an app such as Instagram or Facebook

How it was done: three readers worked at once (r12b and two helpers it started). Each page was
opened with `scripts/fetch_page.py` (it obeys each site's robots.txt and keeps a copy under
`work/pages/<site>/`); the PDF model card with `scripts/fetch_pdf_text.py`. The blocks are
sorted by kind of struggle; inside each kind, developer posts come first, then official
documents, then papers. Read on 2026-12-11 between 10:59 and the finish time at the end.

The project's own earlier findings that this adds to are in
`docs/07-LIVE-3D-GLASSES-TRY-ON-RESEARCH-REPORT.md` (statements 4.10, 4.17, 8.x, 11.5 to 11.7)
and `docs/research/r4-how-to-build-technical-options.md`. Where a block repeats one of them,
it says so.

## In short: the struggles that keep coming back (JUDGEMENT, from the blocks named)

1. Google's free face tracker, which most web try-ons can use, broke on particular phones and
   browsers, sometimes for months: on the newest Snapdragon phones on the graphics path (5.6,
   open since March 2025), in iPhone browsers for about two months in 2023 (5.5), 10 to 30 times
   slower to start in Firefox (5.7).
2. Shaking against lag: each developer writes their own smoothing (1.1, 1.2); Google's iPhone
   library does none (1.3); moving only the eyes moves the head position (1.5); papers say the
   same (1.14).
3. True size: the tracker gives every face the same size (2.3), and developers ask how to scale
   the glasses without getting an answer (2.1, 2.4).
4. Arms behind the ears: the face points stop at the front of the face, so arms show in side view,
   and Google had no example (3.2); the invisible head hides other things (3.1).
5. Lenses and see-through frames draw wrongly with the standard settings (4.1, 4.2); thin
   parts flicker unless more pixels are drawn (4.3); a heavy lighting picture crashed iPhones
   (5.12).
6. The iPhone camera in web pages: "playsinline" and "muted" (5.3), inside other apps (5.9),
   in home-screen web apps (5.8), inside a shop's frame (5.21): black or refused, often with no
   error.
7. Download and warm-up: about 15.5 MB before the first face is tracked (5.2), downloaded again
   for every shop (5.28), deleted by Safari after 7 days (5.29), slow first run (6.6).
8. Heat and battery: the graphics chip at 100% (6.1), phones slowing when hot (6.8, 6.12),
   iPhone Low Power Mode at 30 pictures a second (6.5).
9. Testing: there is no shared test (7.1, 2.7); bugs on phones the makers do not have stay open
   or are closed unfixed (7.2).
10. In the free glasses projects the most frequent issues are adding frames and fitting the code
    into a website, more than tracking (7.3).

The design consequences are at the end, in "What this means for our design".

## 1. Face tracking (jitter, fast moves, large turns, low light, glasses wearers, hair)

**1.1** Called on every camera picture, the free face/body models shake (jitter), and the calls
can pile up and slow everything; developers end up writing their own smoothing
- **Evidence:** A three.js forum regular, on his own past glasses/watch try-on: "it was easy to
  flood the inference with requests, and have them back up and slow down the inference ... Part of
  getting it to run smooth for me also required filtering the inference data... I was getting lots
  of jitter when calling it at high rates, so I ended up having to do a kind of running average
  filter on the data to reduce noise.. I think I started out using a kalman filter, but then ended
  up going with a simpler running average." (inference = one run of the model on one picture;
  Kalman filter and running average = two ways to smooth numbers over time; a running average adds
  delay when the head moves, JUDGEMENT)
- **Source:** https://discourse.threejs.org/t/can-threejs-mediapipe-be-any-faster/90680 (read as
  https://discourse.threejs.org/raw/90680, 2026-12-11 11:19; saved
  `work/pages/discourse.threejs.org/threejs-forum-90680-raw.txt`; post #7, 2026-03-31)
- **Label:** POST

**1.2** The free trackers shake, and smoothing is left to each developer, who must trade shaking
against lag
- **Evidence:** Jeeliz FaceFilter issue #290 (2022-12-28), "Too much jittering when using fact
  filter": "I have check three js base demos and all of it is jittering too much", asking for a
  "one euro filter" (a smoothing method that smooths more when the head is still). The maintainer
  (2023-01-17): "There is a slight stabilization for the pose inside the lib ... but you can
  implement your own if it is not enough". WebAR.rocks.face #11 (2021-02-22), the maintainer:
  "changing the stabilizer will help for jittering or balance responsiveness/jittering". Google's
  MediaPipe #4130 (2023-02-27, face mesh in Python): "Though I am not making much movement but the
  face mesh as well as point cloud is getting jittered(shaking)". Google's collaborator: "Jittering
  behaviour is expected and we already have this issue (#825) reported earlier and sill is in open
  status", and "smoothing technique has not been implemented in face mesh example, You may need to
  define that explicitly" (2023-03-02)
- **Source:** https://github.com/jeeliz/jeelizFaceFilter/issues/290 (saved
  `work/pages/github.com/gh-jeeliz-facefilter-290.txt`);
  https://github.com/WebAR-rocks/WebAR.rocks.face/issues/11 (`gh-webarrocks-face-11.txt`);
  https://github.com/google-ai-edge/mediapipe/issues/4130 (`gh-mediapipe-4130.txt`, 11:31)
- **Label:** POST

**1.3** On iPhone and iPad, Google's own app library for face points gives no smoothing between
pictures at all: its "VIDEO" mode returns exactly what single-photo mode returns
- **Evidence:** MediaPipe issue #6393, "iOS Mediapipe Facial Landmarker has no actual VIDEO mode"
  (opened 2026-11-02): "Running the Facial Landmarker task in VIDEO mode on a given video yields
  the same landmarks as running the task in IMAGE mode for that same video (only on iPad)."
  Another developer (2026-11-04): "On MediaPipe 1.1.0, iPhone 12, GPU delegate, .video gives
  exactly what .image gives: all 1420 frames and all 51 blendshapes are identical. The same decoded
  RGBA bytes on a Galaxy S23+ differ between VIDEO and IMAGE on 1419 frames ... MPPFaceLandmarkerOptions+Helpers.mm
  still doesn't set stream mode at v1.2.2, so upgrading doesn't look like a fix." This is Google's
  iPhone app library, not the web one. The issue list shows it closed on 2026-11-16; whether a fix
  was released was not checked by me
- **Source:** https://github.com/google-ai-edge/mediapipe/issues/6393 (saved
  `work/pages/github.com/gh-mediapipe-6393.txt`)
- **Label:** POST

**1.4** A face a little far from the camera (a shopper standing back, or a store screen) is not
found with the default settings of the free trackers
- **Evidence:** WebAR.rocks.face #35 (2022-11-01): "I try to use the boilerplate demo with my face
  being further than the typical distance between the webcam and my face during a visio call ...
  and I can't detect it." Jeeliz FaceFilter #305 (2023-05-16): "the face will not be recognized if
  it is a little far away from the camera". Both were solved by changing the search settings
  ("scanSettings", "scale0Factor"). Google's iPhone library: MediaPipe #5866 (2025-02-21), "Face
  Landmarker has shorter detection range on iOS compared to Web": "On iOS, face detection fails
  beyond ~1.5 meters from the camera. On the Web implementation, detection works beyond 3 meters,
  even though both platforms use the same face_landmarker.task model." A contributor (2026-08-21):
  "i've tested from my end with the latest version i see the same problem." Open when read
- **Source:** https://github.com/WebAR-rocks/WebAR.rocks.face/issues/35 (`gh-webarrocks-face-35.txt`);
  https://github.com/jeeliz/jeelizFaceFilter/issues/305 (`gh-jeeliz-facefilter-305.txt`);
  https://github.com/google-ai-edge/mediapipe/issues/5866 (`gh-mediapipe-5866.txt`, 11:25)
- **Label:** POST

**1.5** When the shopper only moves the eyes, Google's face points and head position move too, so
glasses tied to them would move with the eyes
- **Evidence:** MediaPipe #1786 (2021-03-23), "Almost all Face Landmarks are (undesirably) affected
  by eyes and irises motion": "most of the face landmarks move every time the irises move. This
  leads to wrong variations in the face pose transformation matrix". A Google author of the face
  mesh paper (2021-04-12): "This has been to an extent addressed by the Attention Mesh model ...
  One might try to decrease the effect of the undesirable movement of some landmarks by adjusting
  their weights in the canonical face mesh fitting procedure." The issue was closed on 2022-01-11
  (GitHub's list); whether today's Face Landmarker still does this was not checked by me
- **Source:** https://github.com/google-ai-edge/mediapipe/issues/1786 (`gh-mediapipe-1786.txt`, 11:24)
- **Label:** POST

**1.6** The tracker's smoothing depends on the time stamp given with each picture; mistakes there
broke it, and mixing single photos with live video gives errors
- **Evidence:** MediaPipe #4809 (2023-09-18, Android): "The BaseVisionTaskApi class converts
  milliseconds to microseconds twice ... The timestamps getting processed in video and livestream
  mode aren't correct" (fixed by a change offered by the reporter). MediaPipe #4693 (2023-08-14,
  web): after live video, a still photo "sometimes ... does not give accurate results"; switching
  modes back and forth gave "Packet timestamp mismatch" errors. Google's answer: re-set the running
  mode, or leave "a sufficient time gap between time stamps"
- **Source:** https://github.com/google-ai-edge/mediapipe/issues/4809 (`gh-mediapipe-4809.txt`);
  https://github.com/google-ai-edge/mediapipe/issues/4693 (`gh-mediapipe-4693.txt`)
- **Label:** POST

**1.7** A face model run on a phone's graphics chip in the browser may compute with half-precision
numbers, so the same model can give different face points on a phone than on a laptop
- **Evidence:** TensorFlow.js (Google's library for running models in a web page), "Platform and
  environment": "On mobile devices, WebGL might only support 16 bit floating point textures. However,
  most machine learning models are trained with 32 bit floating point weights and activations. This
  can cause precision issues when porting a model for a mobile device as 16 bit floating numbers can
  only represent numbers in the range [0.000000059605, 65504]." And: "WebGL, on the other hand, is
  hardware-specific and different devices can have varying precision (e.g. fallback to 16-bit floats
  on iOS devices)." "WASM has portable 32-bit float arithmetic, offering precision parity across all
  devices." (WASM = WebAssembly, fast code that runs on the main processor.) So face tracking
  accuracy must be tested on each kind of chip, not only on the laptop (JUDGEMENT)
- **Source:** https://www.tensorflow.org/js/guide/platform_environment (2026-12-11 11:06; saved
  `work/pages/www.tensorflow.org/tfjs-platform-environment.html` and `.txt`, text lines 173 to 174
  and 216 to 218)
- **Label:** COMPANY (the last sentence is JUDGEMENT)

**1.8** Google's own face-mesh model (the free one most web try-ons can use) is written down by
Google as not suitable for faces turned away more than 80 degrees, "inclined" more than 8 degrees,
less than half visible, or far away; and its shaking grows in bad light and fast motion
- **Evidence:** Google's "Model Card MediaPipe Face Mesh V2" (a model card = the maker's sheet of
  what a model is for and where it fails): "The primary intended application is AR entertainment."
  "Videos should be captured in 'selfie' mode. As such, it's not suitable for detecting faces:
  looking away from the camera (more than 80°), inclined from the vertical orientation (more than
  8°), only partially visible (less than 50% of the face), located too far away from the camera
  (cropped face can't be rescaled to model input of 192x192 without quality degradation)."
  "When degrading the environment light, noise, motion or face overlapping conditions one can expect
  degradation of quality and increase of 'jittering' (although we cover such cases during training
  with real-world samples and augmentations)." "The model is optimized for real-time performance on
  a wide variety of mobile devices, but is sensitive to face position, scale and orientation in the
  input image." It needs the face crop placed by the previous picture: "Model is tolerant to certain
  level of input inaccuracy: 10% shift and scale ... 8° roll", and "Image must be rotated in a way
  that a horizontal line can connect the two centers of the eyes" (so the 8 degrees is about the
  picture handed to the model, which the tracking turns level using the last picture; JUDGEMENT).
  When tracking is lost, a separate
  face finder must run on the whole picture ("Reacquisition mode"). And: "the z-coordinate is
  obtained from synthetic data" (z = the depth of each point). For a try-on: the side view (arm over
  the ear) is where the model is weakest, and fast moves push it into the slower re-finding mode,
  which matches the project's measured loss on the fast shake (8.28) (JUDGEMENT)
- **Source:** https://storage.googleapis.com/mediapipe-assets/Model%20Card%20MediaPipe%20Face%20Mesh%20V2.pdf
  (2026-12-11 11:08; saved `work/pages/storage.googleapis.com/mediapipe-face-mesh-v2-model-card.pdf`
  and its text `.pdf.txt`, text lines 56 to 108, 127 to 137, 174 to 197; the PDF's letters "ti",
  "ff" and "rt" are missing in the text copy and were filled back in the quotes)
- **Label:** COMPANY (the last sentence is JUDGEMENT)

**1.9** Fast or large head turns break the try-on: the glasses slide off, and any "repair" of
the face (for example removing the shopper's own glasses) slides off with them
- **Evidence:** About Kobayashi et al.'s live glasses-replacement system: "Large or rapid head
  movements can misalign both the patch and virtual glasses, linking restoration reliability to
  geometric tracking." Their own table entry: "Requires a previous clean portrait; large or fast
  movements can misalign restored patch and glasses." Adapting to "changing skin colour,
  lighting, and shadows is proposed there as future work"
- **Source:** https://www.mdpi.com/2079-9292/15/22/5282 section 10.1 and Table 4 (read
  2026-12-11 10:59; `work/pages/www.mdpi.com/mdpi-2026-eyewear-vto-review.txt` lines 491, 516)
- **Label:** PAPER

**1.10** Smooth is not the same as right: a try-on can look steady and still sit in the wrong
place, and a good single picture says nothing about shaking
- **Evidence:** "a visually plausible frame does not quantify jitter, while smooth output can
  retain a systematic placement error." Tracking loss and getting the face back are a separate
  test: "tracking recovery concerns reacquisition after failure"
- **Source:** MDPI review https://www.mdpi.com/2079-9292/15/22/5282, section 10.1 (line 491)
- **Label:** PAPER

**1.11** Turning the head can make an arm suddenly appear that should stay hidden (the
"which is in front" decision flips between pictures)
- **Evidence:** "A stable overlay also requires consistent visibility decisions as the head
  turns, because changes in ordering can expose a temple that should remain hidden." (temple =
  the arm of the glasses)
- **Source:** MDPI review https://www.mdpi.com/2079-9292/15/22/5282, section 10.1 (line 491)
- **Label:** PAPER

**1.12** The shopper's own glasses, hair, a turned head, a blink or a smile all hurt the face
points, and some of these can only be fixed by asking for a new picture
- **Evidence:** "Large pose and hair or eyewear occlusion can require recapture or additional
  visible views; hidden support anatomy remains inferred. Expression changes and blinks require
  compatible reference states"
- **Source:** MDPI review https://www.mdpi.com/2079-9292/15/22/5282, section 4.4 (line 364)
- **Label:** PAPER

**1.13** (from Marelli) Live web try-on was judged slow and laggy, and short arms cut into the face
- **Evidence:** About Jeeliz's web widget: "the tracking of the face is slow, and the glasses
  positioning has some delays; it uses only the front frame and the very first part of the
  temples, which very often penetrate the user's face." About Luxottica's Virtual Mirror: "The
  user has to stand still, in a frontal position, looking downwards, for face detection"
- **Source:** https://www.mdpi.com/1424-8220/22/10/3832 section 2.1 (read 11:00; copy lines 140,
  141)
- **Label:** PAPER (the authors' judgement of other products, 2022)

**1.14** (from Google's face mesh paper) The free face mesh looks at each picture alone, so the
points shake; the cure (a smoothing filter) trades shaking against lag
- **Evidence:** "Since our model is operating on a single-frame level, the only information that
  gets passed between frames is the rotated facial bounding rectangle". Changes in view, head
  pose, light and camera noise lead "to human-noticeable fluctuations, or temporal jitter, in the
  trajectories of individual landmarks". Their fix is the "1 Euro filter": "in the trade-off
  between noise reduction and phase lag elimination, humans prefer the former (i.e.
  stabilization) when the parameters are virtually not changing and the latter (i.e. avoiding
  the lag) when the rate of change is high"
- **Source:** https://ar5iv.labs.arxiv.org/html/1907.06724 section 5 (copy lines 59, 60)
- **Label:** PAPER

**1.15** (from Google's face mesh paper) Its error is close to the disagreement between human
labellers, and a cheaper model for phones without a usable graphics chip is less exact
- **Evidence:** Error measured as mean distance divided by the distance between the eyes: full
  model (256x256 input) 3.96%, 2.5 ms on iPhone XS, 7.4 ms on Pixel 3; lightest model (128x128,
  "tailored for CPU") 5.29%. Eleven trained human labellers differed from each other by 2.56%.
  Lighter versions exist "to address CPU inference on the mobile devices lacking proper GPU
  support"
- **Source:** Google face mesh paper https://ar5iv.labs.arxiv.org/html/1907.06724, sections 1
  and 6, Table 1 (copy lines 26, 61 to 83)
- **Label:** PAPER

**1.16** People who need glasses cannot see their own face clearly without them, yet try-ons ask
them to take their glasses off; the paper says no system had handled own glasses
- **Evidence:** "for people who need to wear eyeglasses for correcting problems with eyesight, it
  is impossible for them to clearly observe their face in the mirror without wearing eyeglasses.
  This makes fitting them for new eyeglasses difficult. Many studies on virtual glasses try-on
  have been conducted, and some eyewear brands have already put the system into practical use,
  but none of these mixed reality systems considered processing in case users wear their own
  glasses."
- **Source:** https://www.jstage.jst.go.jp/article/iieej/49/2/49_119/_article/-char/en
  (abstract; copy line 119)
- **Label:** PAPER (the "none" is the authors' claim as of 2020)

**1.17** (from the MDPI review) Thick frames on the shopper's face made an older face tracker lose
the head far more often
- **Evidence:** Jha et al. tested face trackers in real driving videos. "For IntraFace, the
  reported failure proportions are 67.7% with thick frames and 15.4% without glasses". The review
  warns the groups "comprise different drivers", so this "is not a paired causal estimate of the
  effect of putting glasses on the same person." And: "an accurate conditional estimate cannot
  compensate for frequent loss of the target" (accuracy counted only on pictures where the face
  was found hides the pictures where it was lost)
- **Source:** https://www.mdpi.com/2079-9292/15/22/5282 section 5.3 (copy line 378)
- **Label:** PAPER (IntraFace is an older tracker, not MediaPipe)

**1.18** MediaPipe's face mesh loses the face at large head turns, and much sooner in poor light;
near the limit the points on the far side of the face scatter
- **Evidence:** Under a very bright surgical light (160,000 lux): "the algorithm stopped detection
  at 73° and 40°" (side turn and up-down tilt); "The repeatability of facial landmark detection at
  73° was 40% out of 10 attempts." With the camera's own infrared front light: "the maximum angle
  for face detection is significantly reduced. The test revealed that the algorithm detected the
  face at 30° in only 30% of the cases. However, at 24°, the facial landmark predictions were 100%
  successful." "At maximal rotation angles (70° in yaw and 40° in pitch), the landmarks on the
  rotated side of the face remain more accurately localized, while those on the opposite side
  became increasingly scattered". Their related work: "lighting conditions and head pose angles
  were identified as key challenges that affect the accuracy of facial landmark detection"
- **Source:** https://arxiv.org/html/2507.18248v1 sections 2 and 4 (copy lines 41, 56, 63)
- **Label:** PAPER (a dummy head, not people; an operating-room light and an infrared light, not
  a shop or a home)

**1.19** Face finders work less well for some skin tones and genders
- **Evidence:** Four pre-trained face detectors tested on a hand-labelled set: "We observe (i) a
  high disparity in detection accuracies across gender and skin-tone, and (ii) interplay of
  confounding factors beyond demography."
- **Source:** https://arxiv.org/abs/2211.03588 abstract (copy line 16)
- **Label:** PAPER (whether MediaPipe's face finder was among the four was not checked: the full
  text was not opened)

**1.20** Low light is hard for face finding, and simply brightening the picture first does not
reliably help
- **Evidence:** The track covers "face detection in poor visibility ... caused by bad weathers
  (haze, rain) and low light conditions. While existing enhancement methods are empirically
  expected to help the high-level end task, that is observed to not always be the case in
  practice." Baseline results show "the highly challenging nature of our new data as well as the
  large room for further technical innovations."
- **Source:** https://arxiv.org/abs/1904.04474 abstract (copy line 16)
- **Label:** PAPER (no numbers in the abstract; the full text was not opened)

## 2. Placement and true size

**2.1** Getting the glasses to the right size on the face is a question developers ask and do
not get answered
- **Evidence:** "I'm working on an AR glasses try-on project using Three.js ... The model either
  appears too large or too small when overlaying it on the face ... I've tried adjusting the scale
  using model.scale.set(x, y, z) but the result doesn't seem to match the face's size correctly."
  Tried: manual scale, a bounding box ("THREE.Box3()"), resizing the model in Blender (topic of
  2024-12-29; the saved copy holds no answer). An older topic (2021-07-26) asks how to place and
  turn a sunglasses model from three MediaPipe face points ("one above the nose, and two above the
  ears"); the only replies are two other people asking "Have you found any solution?"
  (2021-12-28) and "Have you find any salutation yet?" (2023-03-13)
- **Source:** https://discourse.threejs.org/t/scaling-issue-with-3d-model/75783 and
  https://discourse.threejs.org/t/update-a-sunglass-model-based-on-face-landmarks/28365 (read as
  /raw/75783 and /raw/28365, 2026-12-11 11:19; saved
  `work/pages/discourse.threejs.org/threejs-forum-75783-scaling-issue-raw.txt` and
  `threejs-forum-28365-sunglass-landmarks-raw.txt`)
- **Label:** POST

**2.2** Google's ready-made head position for 3D objects is tilted when the face is not in the
middle of the picture, although the face points look right
- **Evidence:** MediaPipe #4759 (2023-09-05, web): "The 2D-landmarks ... looks correct ... But
  when putting 3D objects on the face, using facialTransformationMatrixes ... the 3D content seems
  to be skewed when not centered ... Left of image: The forward (z) vector points left, even though
  the face is still parallel to the image." "This problem is also replicateble using the default
  demo from the mediapipe homepage." The issue list shows it closed on 2026-10-22 with the label
  "stale" (closed for no activity), not as fixed. For glasses this means arms that point the wrong
  way when the shopper is not centred (JUDGEMENT)
- **Source:** https://github.com/google-ai-edge/mediapipe/issues/4759 (`gh-mediapipe-4759.txt`)
- **Label:** POST

**2.3** Google's face tracker gives every face the same size; it cannot tell a small face near the
camera from a big face farther away
- **Evidence:** MediaPipe #1868 (2021-04-10), "What is the metric scale of the face landmarks?". A
  Google engineer (2021-04-12): "I sense that the precision of Face Geometry (in terms of metric
  units) might not be good enough for you. We have a canonical face 3D model and during runtime we
  make sure that the scale of detected face is set to the scale of the canonical face model. With
  perspective cameras, there's a non-trivial challenge of distinguishing between face size and its
  distance away from a camera". The asker: "So ... media pipe makes every face just as large as the
  canonical face model. The scale thus remains actually unknown". So true frame size needs another
  measure (iris size, a card, a depth camera; r4 section 3), and this fits GlamAR's "Default PD:
  60mm" and Fittingbox's size changing between sessions (report 8.6, 8.27) (JUDGEMENT)
- **Source:** https://github.com/google-ai-edge/mediapipe/issues/1868 (`gh-mediapipe-1868.txt`, 11:24)
- **Label:** POST (a Google engineer's answer) and JUDGEMENT (last sentence)

**2.4** The free glasses widget could not measure the distance between the pupils
- **Evidence:** Jeeliz glasses widget #27 (2020-07-21): "is it possible to measure the distance
  between the pupils?" The maintainer's whole answer (2020-09-07): "nop"
- **Source:** https://github.com/jeeliz/jeelizGlassesVTOWidget/issues/27 (`gh-jeeliz-vto-27.txt`)
- **Label:** POST

**2.5** From one ordinary camera the true size of the face cannot be seen: a small face close
to the camera and a big face far away give the same picture
- **Evidence:** "Projective ambiguity allows different physical sizes and camera distances to
  produce equivalent image evidence, so a geometrically plausible monocular reconstruction need
  not recover individual dimensions." Five ways to get the scale are compared (a known object
  such as a card, an assumed iris diameter, a depth camera, several views, a learned model);
  each has its own assumption
- **Source:** MDPI review https://www.mdpi.com/2079-9292/15/22/5282, section 5.5 and Figure 7 (lines 391 to 397)
- **Label:** PAPER

**2.6** "Looks the right width" is not "is the right size"; and where the arms rest on the ears
and nose is guessed, not seen
- **Evidence:** "visually matching image widths does not establish that the displayed product has
  its physical size." "Nasal and ear supports are regions, not a universal landmark set, and
  hidden posterior geometry remains inferred". One system "infer[s] head reference points using
  eye positions and an assumed circular head cross-section"
- **Source:** MDPI review https://www.mdpi.com/2079-9292/15/22/5282, sections 3.2, 3.3 and 6.3 (lines 327, 344, 443)
- **Label:** PAPER

**2.7** Nobody has a shared test that links a face picture to how a real frame actually fits
- **Evidence:** Abstract: "No shared benchmark linking facial inputs and preparation outputs to
  physical frame-fit ground truth was identified." Section 11.4: "no shared publicly documented
  resource jointly links these observations to physical frame-fit ground truth"
- **Source:** MDPI review https://www.mdpi.com/2079-9292/15/22/5282, abstract and section 11.4 (lines 122, 548)
- **Label:** PAPER

**2.8** (from Marelli) Size from a card held to the face annoys people; size from the iris can
fail, and then the glasses are placed without true size
- **Evidence:** A card or other marker "requires the user to inconveniently perform additional
  acquisitions and to have the proper marker at hand. Another problem with this approach is that
  the marker must be clearly visible, forcing the user to perform actions to deal with
  acquisition errors." Iris method: "In the unfortunate event that the estimation fails for both
  eyes, the subsequent step of glasses fitting estimates the parameters to best fit the glasses on
  the user's face without using the size information; in this case, the user is notified of such
  failure." (the code has `raise Exception("Face size estimation failed!")`)
- **Source:** Marelli https://www.mdpi.com/1424-8220/22/10/3832, section 5.2 (copy lines 231,
  245, 583)
- **Label:** PAPER

**2.9** (from Marelli) A turned head gives a bad 3D face; the fix was to ask for another photo
- **Evidence:** "If occlusions are present in the input image, the corresponding portions will be
  missing in the generated texture image." "if the detected face has a very skewed pose, the user
  is asked to take another shot in a more frontal position." Several photos from different sides
  would help but "could annoy the user since it requires many images"
- **Source:** Marelli https://www.mdpi.com/1424-8220/22/10/3832, section 5.1 (copy line 220)
- **Label:** PAPER

## 3. Occlusion (arms behind the ears, hair)

**3.1** The invisible "occluder" head that hides the arms behind the head hides other things too,
and engines have no simple switch for it
- **Evidence:** three.js forum, a developer making camera filters: "I'm using the NoBlending
  material with the shape of a head, to occlude the rings behind my head, but it is also occluding
  the plan[e] that is behind, and I don't want to occlude the plane, just the rings" (the plane =
  the camera picture; 2024-03-23). Babylon.js forum (another 3D engine), 2020-04-29: "I want to use
  the head to occlude the glasses, so I would like to make the head invisible but the part of the
  glasses that are over the ears should not be rendered." The answer was to switch off colour
  writing around the head by hand; a built-in "disableColorWrite" setting had been suggested, "but
  I don't think it has been done yet"
- **Source:** https://discourse.threejs.org/t/make-noblending-blending-affect-only-the-desired-layer/63140
  (read as /raw/63140, 11:19; saved `work/pages/discourse.threejs.org/threejs-forum-63140-noblending-occluder-raw.txt`);
  https://forum.babylonjs.com/t/use-a-mesh-to-occlude-part-of-another-mesh/10407 (read as /raw/10407,
  11:19; saved `work/pages/forum.babylonjs.com/babylon-forum-10407-occlude-glasses-raw.txt`)
- **Label:** POST

**3.2** Google's face points cover only the front of the face, so in a side view the glasses arms
behind the ears stay visible; Google's team had no official example and "lacks the bandwidth"
- **Evidence:** MediaPipe #5944, "How are areas of 3d model behind ears / hair are occluded in gif
  screenshot?" (2025-04-15): "The facemesh is for the front part of the face, so it doesn't include
  regions like hair or ears. So if i place glasses on face, then the temples behind ears are still
  visible ... First i render empty facemesh to depthBuffer ... occlusion works perfectly from the
  front view, but in side view, templ[es] ... are still visible". He guesses Google's demo glasses
  use a "transparent fading texture" on the arms, and "I could also use fake ears as occluder".
  Google (2025-04-23): "the referenced screenshot and blog pertain to the legacy Face Mesh ...
  Official examples for the new Face Landmarker are not yet available. Furthermore, our team
  currently lacks the bandwidth to address this request immediately." Closed 2025-04-24
- **Source:** https://github.com/google-ai-edge/mediapipe/issues/5944 (`gh-mediapipe-5944.txt`)
- **Label:** POST

**3.3** Common systems hide the arms with a generic stand-in head, not the shopper's real ears
and hair, and nobody has measured how right that is
- **Evidence:** "Yuan et al. use projected glasses vertices to suppress a temple arm under a
  frame-overlap rule, whereas Tang et al. compare triangle depths of registered glasses and a
  generic facial proxy" (Candide-3, a simple generic face model). "their mechanisms should not
  be equated with measured subject-specific hair or ear ordering"
- **Source:** MDPI review https://www.mdpi.com/2079-9292/15/22/5282, section 6.2 (line 441)
- **Label:** PAPER

**3.4** Hair crossing the frame edge is not solved: face-parsing models label regions, but the
soft see-through edge where hair crosses a rim has not been tested
- **Evidence:** A thin-frame segmentation output "should therefore not be interpreted as a
  validated hair-frame alpha matte" (alpha matte = a per-pixel see-through amount); matting's
  "suitability for hair crossing spectacle rims requires direct validation". The review adds that
  this does not establish "a field-wide absence of suitable methods"
- **Source:** MDPI review https://www.mdpi.com/2079-9292/15/22/5282, section 6.4 (line 445)
- **Label:** PAPER

**3.5** Thin frames are hard to find in the picture: a good score for "glasses" as a whole says
nothing about thin frame edges
- **Evidence:** "a glasses-class score does not isolate thin-frame boundaries." Miura et al. had to
  hand-label frame pixels to train for thin frames
- **Source:** MDPI review https://www.mdpi.com/2079-9292/15/22/5282, section 6.1 (line 436)
- **Label:** PAPER

**3.6** (from Marelli) Users missed hair and neck; half-made hair is worse than none
- **Evidence:** "The main concern was the lack of hair and neck in the face model." Hair
  reconstruction methods "are quite limited, and the hair is not fully reconstructed. Missing
  chunks of hair may annoy the user more than having no hair." A dedicated network for hair
  "could potentially solve the problem at the cost of adding computational complexity and time"
- **Source:** Marelli https://www.mdpi.com/1424-8220/22/10/3832, section 6 (usability study)
  (copy line 800)
- **Label:** PAPER

**3.7** A hair mask made picture by picture flickers; the usual cure was too heavy for phones, and
even people drawing hair by hand agree only 88%
- **Evidence:** "For AR applications, achieving temporal consistency of the computed masks across
  frames is key. Current methods utilize LSTMs [2] to realize this but are too computationally
  expensive for real-time applications on mobile phones." Their fix: feed in the previous
  picture's mask. "Hair is one of the most difficult classes to mark up due to its thin structure.
  ... The cross-validation across their hair markup was measured at 88% Intersection-Over-Union"
  (overlap between two people's hand drawings of the same hair). The training data took "tens of
  thousands of images" labelled to the pixel (hair, glasses, neck, skin, lips)
- **Source:** https://ar5iv.labs.arxiv.org/html/1907.06740 sections 2 and 3 (copy lines 40, 44)
- **Label:** PAPER

**3.8** Removing the shopper's own glasses from video is still a research problem, done offline
with heavy AI models, not live
- **Evidence:** "local video editing, particularly removal of small attributes like glasses,
  remains a challenge. Existing methods either alter the videos excessively, generate unrealistic
  artifacts, or fail to perform the requested edit consistently throughout the video." "Due to
  the lack of paired data, we adopt a weakly supervised approach and generate synthetic imperfect
  data, using an adjusted pretrained diffusion model" (diffusion model = a large image-generating
  AI, far too slow for live video on a phone: JUDGEMENT; the paper's speed was not read). The MDPI
  review says "existing-eyewear detection and removal accounts for 113" of its systematically
  selected reports (by main topic), and that "eyewear removal infers rather than observes hidden
  anatomy"
- **Source:** https://arxiv.org/abs/2406.14510 abstract (copy line 16);
  https://www.mdpi.com/2079-9292/15/22/5282 abstract and section 2.4 (copy lines 122, 317)
- **Label:** PAPER

## 4. Rendering (lenses, transparency, light, thin frames)

**4.1** Semi-transparent frames (clear or tinted acetate) draw wrongly: seen from the side, the
hinge disappears
- **Evidence:** A company building an eyewear configurator: "A lot of the materials are
  semi-transparent - if you look at it sideways you see through the frame and loose the hinge."
  The answer: "Make sure the materials aren't transparent (except for the lens themselves.)
  Transparency messes up the rendering order a little - and in case of semi-transparent frames you
  don't really need it - they only require translucency plus thickness on a MeshPhysicalMaterial"
  (rendering order = which surface is drawn first; MeshPhysicalMaterial = three.js's most
  realistic, and heaviest, surface type; whether it is fast enough on a cheap phone was not stated)
- **Source:** https://discourse.threejs.org/t/eyewear-alpha-transparency-semi-transparent-frames/76096
  (read as /raw/76096, 11:19; saved `work/pages/discourse.threejs.org/threejs-forum-76096-eyewear-transparency-raw.txt`;
  posts of 2025-01-06 and 2025-01-07)
- **Label:** POST

**4.2** See-through lenses made with three.js's glass setting hide what is behind them when the
glasses model mixes several materials
- **Evidence:** three.js forum (2023-01-20), a developer making tinted lenses with the
  "transmission" setting (light passing through the material): a single object showed what is
  behind it, but "when I put together a model, using different materials, (glasses in this case),
  I can not see the objects behind the thin glasses anymore". A three.js maintainer: "transmission
  only shows opaque surfaces behind it. Transmissive and transparent surfaces are not visible
  behind a transmissive surface." Another developer: "it's not possible", and points to a separate
  community-made glass material that "sees" all, "but the code that makes it support that ...
  can't be a self contained single class no more". (The same developer later filed the MediaPipe
  head-position issue in 2.2, so he was building a face try-on; JUDGEMENT from the name)
- **Source:** https://discourse.threejs.org/t/objects-with-transmission-not-showing-objects-behind/47113
  (read as /raw/47113, 2026-12-11 11:26; saved `work/pages/discourse.threejs.org/threejs-forum-47113-transmission-raw.txt`)
- **Label:** POST

**4.3** Thin objects and thin bright reflections (like thin metal frames and their highlights)
flicker and look jagged when they move; the cures cost drawing power, which phones lack
- **Evidence:** three.js forum (2022-08-31), see-through thin objects: "it's flickering! ... This
  particular case is definitely a result of my objects being very thin". The fix found: "I had to
  increase .setPixelRatio() on my renderer, to 2 or more ... not only does the refraction flicker
  -- but so does the thin object itself in general ... I don't know what it means for performance"
  (pixel ratio = how many screen pixels are drawn per page pixel; 2 means four times the pixels).
  A later answer (2023-04-20): "I wouldn't set the pixel ratio more than 2, instead you can enable
  the antialias and apply multisampling" (antialias / multisampling = smoothing of edges by
  drawing extra samples). Another thread (2021-10-11): "Aliasing is very disturbing when the
  objects are animated, especially when the reflect of the light is on the objects edges. It looks
  jagged and twinkling ... I tried with smaaPass, taa, fxaa, webGLmultisampleRenderTarget but
  nothing works"; answers: blur the lighting picture, or "Render image at a higher resolution and
  downsample -- of course this will be a bit performance intensive". A try-on moves every picture,
  so this shows on thin metal frames (JUDGEMENT; not seen in a glasses post by me)
- **Source:** https://discourse.threejs.org/t/refracted-objects-are-flickering/42065 and
  https://discourse.threejs.org/t/antialiasing-problem-thin-light-reflections-on-objects-edges-look-jagged/30713
  (read as /raw/, 2026-12-11 11:30; saved `work/pages/discourse.threejs.org/threejs-forum-42065-thin-refracted-flicker-raw.txt`
  and `threejs-forum-30713-thin-reflections-jagged-raw.txt`)
- **Label:** POST (the last sentence is JUDGEMENT)

**4.4** The browser can take the 3D drawing away from the page at any time (a "lost context"), and
the page must rebuild everything it had loaded into the graphics chip
- **Evidence:** The WebGL specification (Khronos, the standards group for WebGL): "Occurrences such
  as power events on mobile devices may cause the WebGL rendering context to be lost at any time and
  require the application to rebuild it". And: "WebGL implementations use context lost and restored
  events to regulate power and memory consumption". And, of a page's request for a better-quality
  drawing: "Implementations may decide to initially respect this request and, after some time, lose
  the context and restore a new context ignoring the request." For a try-on this means the frame's
  3D model, its textures and the occluder head (the invisible head that hides the arms) must be
  reloadable without a page reload (JUDGEMENT)
- **Source:** https://registry.khronos.org/webgl/specs/latest/1.0/ (2026-12-11 11:01; saved
  `work/pages/registry.khronos.org/khronos-webgl-spec-1.html` and `.txt`, text lines 503 to 517 and
  2605 to 2609)
- **Label:** COMPANY (the last sentence is JUDGEMENT)

**4.5** Frame, shadow, lens reflection and lens bending of the view all happen at once and are
an open problem when handled together
- **Evidence:** Open challenge H05: "joint frame/shadow/reflection/refraction handling"; H06:
  "photometric consistency" (the drawn glasses taking the room's light). One video method's own
  limitations: "inherited reference reflections as a source of lighting inconsistency"
- **Source:** MDPI review https://www.mdpi.com/2079-9292/15/22/5282, sections 12.2 and 10.1 (lines 661, 491)
- **Label:** PAPER

**4.6** (from Marelli) Users asked for lens highlights and reflections to make it look real
- **Evidence:** "some users suggested that adding highlights and reflections on the lenses would
  make the 3D model more realistic and appealing"; future work: "the global quality of the
  rendering, which should be improved"
- **Source:** Marelli https://www.mdpi.com/1424-8220/22/10/3832, sections 6 and 7 (copy lines
  800, 805)
- **Label:** PAPER

**4.7** (from Kobayashi) Real lenses change how the eyes look (smaller for short sight, larger
for long sight); a believable lens must draw that bending of light, plus reflections
- **Evidence:** Kobayashi: "taking into account the change due to distortion of the correction
  lens and the refraction and reflection of light, t is possible to generate more realistic
  glasses by drawing a virtual lens." IEEE Computer Society's summary of Zhang et al. ("A
  Virtual Try-On System for Prescription Eyeglasses", IEEE Computer Graphics and Applications,
  2017): "eyeglasses on the display are equipped with demo lenses that have zero corrective
  power, and thus refraction does not deform the eyes"; "The eyes of a person wearing corrective
  lenses for nearsightedness ... will appear smaller ... whereas the eyes of a person wearing
  lenses for farsightedness ... will appear larger."
- **Source:** Kobayashi abstract (above, copy line 119);
  https://www.computer.org/publications/tech-news/research/optical-computer-graphics-virtual-tryon-for-eyeglasses-lenses
  (dated October 16, 2017; read 2026-12-11 11:02; copy
  `work/pages/www.computer.org/ieee-cga-2017-prescription-eyeglasses-tryon-news.txt` lines 29, 30)
- **Label:** PAPER (the second through a news summary by the IEEE Computer Society, which r4
  section 5.3 already lists as PRESS; the full paper is a PDF and was not opened)

**4.8** (from MEGANE) Real-time graphics engines fake the contact between glasses and face with
simple rules, and earlier 3D try-ons could not draw see-through plastic frames well
- **Evidence:** "the interaction between the face and other objects is by necessity approximated
  with overly simplified physically-inspired constraints or heuristics (e.g., 'no
  interpenetrations'). Thus, they do not faithfully reconstruct all geometric and photometric
  interactions present in the real world." About earlier 3D try-on systems: "these approaches
  rely on predefined 3D glass models, and cannot represent novel glasses. In addition, supported
  frames are limited to non-transparent reflective materials and the fidelity is limited by
  real-time graphics engines." Also: "the shapes of eyeglasses and faces cannot be determined
  independently" (glasses press and shift the face; the face bends the arms)
- **Source:** https://ar5iv.labs.arxiv.org/html/2302.04868 sections 1 and 2 (copy lines 41, 45,
  96)
- **Label:** PAPER

**4.9** (from MEGANE) Lighting the glasses like the real room is too heavy for real time in the
best research model; even its makers removed the lenses to make the problem learnable
- **Evidence:** "running the relighting network for each point light source is too expensive for
  real-time use"; a cheaper "student model should be possible for real-time use cases" (not done
  in the paper). "To decouple learning frame style from lens effects (which vary across
  prescriptions), we remove the lenses from the eyeglasses for all datasets." Capture needed "a
  multi-view light-stage capture system" (a dome of cameras and lights), 25 people, 43 frames
- **Source:** MEGANE https://ar5iv.labs.arxiv.org/html/2302.04868, Appendix G "Limitations",
  section 4 (copy lines 863, 173, 65)
- **Label:** PAPER

**4.10** (from MEGANE) Generated (AI-painted) glasses look real in one picture but shake and
change between pictures and views
- **Evidence:** 2D generative approaches "can produce photorealistic images, animation results
  typically suffer from view and temporal inconsistencies due to the lack of 3D information." A
  video editing method "fails to maintain color and view consistency. Moreover, the approach
  cannot choose a specific type of glasses."
- **Source:** MEGANE https://ar5iv.labs.arxiv.org/html/2302.04868, sections 1 and 5 (copy lines
  46, 289)
- **Label:** PAPER

**4.11** Every new frame style needs its own 3D model, which is slow to make at catalogue scale;
AI-painted glasses avoid that but mostly give black plastic frames or sunglasses
- **Evidence:** "While there are many real-time eyeglasses virtual try-on systems based on 3D
  models, each change of eyeglasses style requires a new 3D eyeglasses model, which can be
  difficult to collect and scale." About image-generating methods: "the variations of generated
  eyeglasses in these methods are limited, e.g., only black plastic eyeglasses or sunglasses can
  be added in most cases." And size words are unreliable: "'big glasses' may produce different
  editing results with eyeglasses of varying sizes"
- **Source:** https://ar5iv.labs.arxiv.org/html/2304.12539 sections 1 and 2 (copy lines 36, 37,
  47, 85, 89)
- **Label:** PAPER

**4.12** Making a 3D model of a real frame by scanning or from photos is very hard: thin parts, no
texture, one colour, shine; depth cameras miss them, and template methods break on unusual frames
- **Evidence:** "the width of the thickest part of the frame is usually less than 5 mm. These thin
  elements have insufficient surface detail and few textures to extract features. What was worse,
  some kinds of eyeglasses frames may be uniform in color." "due to the low resolution of most
  depth cameras, they may fail to capture eyeglasses frames primarily consisting of thin or
  filamentary structures." Their own limits: "it can only reconstruct surfaces with fixed
  topology"; "our method cannot recover the structure of the bridge well" for a bridge unlike the
  template; "not good at the reconstruction of structures with abrupt changes in thickness or
  hollows"; "we recommend using common full-frame eyeglasses"
- **Source:** https://arxiv.org/html/2408.05402v1 sections 1 and 4.6 (copy lines 89 to 95, 606
  to 611)
- **Label:** PAPER

## 5. Browsers, cameras and devices (iPhone Safari, in-app browsers, permissions, low-end Android, memory, WebGL / WebGPU, download size)

**5.1** The free libraries open the camera at a low picture size by default; asking for more is
left to the developer, and asking too much fails on some cameras
- **Evidence:** WebAR.rocks.face #33 (2022-09-26), "how to override default video resolution"; the
  maintainer: in the glasses demo add "videoSettings: { idealWidth: 1280, idealHeight: 720 }". The
  Jeeliz glasses widget has an issue titled "Video resolution/quality is lower than the camera
  capability" (#14, 2019; title only, the page could not be opened). The project saw the other
  side: TryOnMe refused a camera that did not give its asked size (report 4.17); Safari gives
  640x480 unless asked (5.20) (JUDGEMENT linking them)
- **Source:** https://github.com/WebAR-rocks/WebAR.rocks.face/issues/33 (`gh-webarrocks-face-33.txt`);
  list `gh-jeeliz-vto-issues-all-p2.txt`
- **Label:** POST

**5.2** With Google's free face tracker, about 15.5 MB must download before the first face is
tracked, and none of it is shared between shops
- **Evidence:** A developer's answer to "best production-ready face tracking for Three.js WebAR on
  iOS & Android browsers" (2026-09-08): "For a commercial product the deciding number is not
  accuracy - all of them track well enough for glasses. It is what loads before the first frame.
  Measured today: @mediapipe/tasks-vision@1.0.1 bundle - 155 439 B; vision_wasm_internal.wasm (SIMD)
  - 11 756 954 B; face_landmarker.task (float16) - 3 758 596 B. About 15.5 MB before it tracks
  anything, none of it cached from elsewhere. On mobile data that is your first impression." He
  names Jeeliz as "much smaller, but no blendshapes and no head matrix". This is close to the 14.9 MB
  the project measured for Fittingbox (report statement 8.24) (JUDGEMENT). His sizes were not
  checked by me
- **Source:** https://discourse.threejs.org/t/best-production-ready-face-tracking-solution-for-three-js-webar-on-ios-android-browsers/94064
  (read as /raw/94064, 2026-12-11 11:18; saved `work/pages/discourse.threejs.org/threejs-forum-94064-raw.txt`; post #3)
- **Label:** POST

**5.3** On iPhone the camera picture silently fails to reach the 3D drawing unless the video is
marked "playsinline" and "muted"; it looks like a bug in the face library
- **Evidence:** Same post: "One iOS detail that costs an afternoon and looks like a library bug:
  the video element needs playsinline and muted, or Safari hijacks it into the fullscreen player
  and your canvas samples nothing." (Apple's own rule is in block 5.14)
- **Source:** same thread, post #3 (2026-09-08)
- **Label:** POST

**5.4** What developers say they still cannot judge before building: iPhone Safari reliability,
cheap Android speed, jitter, battery, delay, and what "looked good in a demo but caused problems in
production"
- **Evidence:** The question of 2026-09-05 lists exactly these: "iOS Safari reliability", "Android
  browser performance", "Tracking stability and jitter", "CPU/GPU and battery usage", "Latency",
  "Browser/device compatibility", "Licensing and commercial costs", "Ease of maintaining the
  solution long-term", and asks "are there any solutions you tried that looked good in a demo but
  caused problems in production?" In the saved copy (three replies) nobody answered that last
  question
- **Source:** same thread, post #1
- **Label:** POST

**5.5** Google's face tracker stopped working in iPhone browsers (Safari and Chrome, iOS 14 to 16,
as reported) for about two months, and crashed "half or more of the times" when loaded from the
browser's cache
- **Evidence:** MediaPipe #4604 (2023-07-10), "FaceMesh model not working on iOS browsers": "Model
  isn't working on any iOS device, let it be iPhone or iPad" (iOS 14 to 16; Safari 16.5 and Chrome
  on iPhone; Google's own demo page). Google: "We are able to reproduce the issue" (2023-07-11);
  "This should be fixed now" (2023-09-12). MediaPipe #4539 (2023-06-13, "iOS Safari & Chrome"):
  "the app crashes like half or more of the times"; Google could not reproduce it and a bot closed
  it for no activity (2023-07-07); another developer (2024-09-13): "if loaded from the network, it
  worked fine, but it failed if loaded from cache ... failing specifically on Safari 17.6"
- **Source:** https://github.com/google-ai-edge/mediapipe/issues/4604 (`gh-mediapipe-4604.txt`);
  https://github.com/google-ai-edge/mediapipe/issues/4539 (`gh-mediapipe-4539.txt`)
- **Label:** POST

**5.6** On the newest Android flagship phones, Google's face tracker stops after the first few
pictures when it runs on the graphics chip; only the slower main-processor path works
- **Evidence:** MediaPipe #5908 (2025-03-13), "MediaPipe Face Mesh Not Working on Galaxy S25
  Ultra": "Face Mesh successfully detects faces for the first few frames. After a short time,
  detection stops entirely ... including the official MediaPipe Web Demo." Google (2025-03-17):
  "a genuine issue with the Samsung S25 models ... Hopefully, no higher-priority tasks will take
  precedence over this." A developer (2026-06-10): "Failing: Snapdragon 8 Elite (Adreno 830) -
  Galaxy S25 Ultra, OnePlus 13 / Snapdragon 8 Elite Gen 5 (Adreno 840) / Snapdragon 8s Gen 3
  (Adreno 735). Working: Adreno 740 and older (S24 Ultra etc.), iPhone, desktop. Reliable
  workaround: delegate: "CPU" resolves it on all affected devices. GPU delegate is the broken
  path." The issue list (read 11:18) shows it still open, 21 months after it was reported
- **Source:** https://github.com/google-ai-edge/mediapipe/issues/5908 (`gh-mediapipe-5908.txt`);
  list `gh-mediapipe-q-facelandmarker-gpu-web.txt`
- **Label:** POST

**5.7** The same face tracker can start 10 to 30 times slower in one browser than another, or not
start at all in one browser on the same machine
- **Evidence:** MediaPipe #4679 (2023-08-08): "FaceLandmarker.createFromOptions takes anywhere
  between 18 and 30 seconds to complete under Firefox on my Windows 10 PC, whereas under Chrome it
  takes just under 1 second." MediaPipe #4855 (2023-10-04): Google's sample failed to start in
  Chrome and Firefox inside a virtual machine, while "on the exact same VM, this works fine on
  Edge". The Jeeliz glasses widget's own list has titles such as "Don't work on safari 11.1" (#1,
  2018) and "Don't work on Google Chrome." (#7, 2019) (titles only, not opened)
- **Source:** https://github.com/google-ai-edge/mediapipe/issues/4679 (`gh-mediapipe-4679.txt`);
  https://github.com/google-ai-edge/mediapipe/issues/4855 (`gh-mediapipe-4855.txt`); list
  `gh-jeeliz-vto-issues-all-p2.txt`
- **Label:** POST

**5.8** On iPhone, the camera in a web page saved to the home screen (a "web app") and in other
browsers' engines has broken again and again, from 2018 to 2024
- **Evidence:** WebKit bug 185448 (reported 2018-05-08): "getUserMedia not working in apps added
  to home screen that run in standalone mode"; a WebKit engineer: "This is a known limitation of
  WKWebView that we want to fix"; a developer on the workaround: "We have invented our own
  workaround in Cordova since iOS 11 by using a native plugin for capturing the camera, then
  sending it with WebRTC to the WKWebView". WebKit bug 208667 (2020-03-05): "getUserMedia does not
  work in iOS WKWebView-based browsers like Chrome, Firefox, works in iOS Safari" (the fix came with
  iOS 14.3, as the project already found in r4 2.3). Later: bug 252465 (2023-02-17, iOS 16.3, home-screen
  app: the video "is unable to play the stream, although the stream is active"; resolved fixed);
  bug 268159 (2024-01-26): "REGRESSION: [iOS 17.4 Beta] Camera fails to start after
  getUserMedia(...)"; bug 273938 (2024-05-09): home-screen app camera "does not work" on an iPhone 15
  Pro with iOS 17.4.1 but works on an iPhone 11 Pro with the same iOS, "no errors are thrown"
  (status NEW when read); bug 282327 (2024-10-30): "Camera doesn't start in PWA" (status NEW)
- **Source:** https://bugs.webkit.org/show_bug.cgi?id=185448, =208667, =252465, =268159, =273938,
  =282327 (read 2026-12-11 11:21; saved `work/pages/bugs.webkit.org/webkit-bug-<number>.txt`)
- **Label:** POST (bug reports in Apple's public WebKit tracker; the "known limitation" line is by
  a WebKit engineer)

**5.9** Inside other apps on iPhone (a link opened from mail, chat or social apps), the camera
has failed with a black frame and no error, or with "not allowed" after the user said yes; shoppers
do not understand "Open in Safari"
- **Evidence:** WebKit bug 183201 (2018-02-28), "Support WebRTC in Safari in-app browser": "User
  clicks the link and is taken to Safari in-app version of the browser. getUserMedia is not
  supported here ... the frame remains black. No feedback to the user is given of this error."
  "In our user testing, regular users have difficulty finding or understanding why they have to
  click the little "Open in Safari" icon ... Facebook makes matters worse by hiding this option
  behind a kebab menu". A WebKit engineer: "This is a known limitation." Fixed for Safari's in-app
  window in iOS 13 (comment in the same bug). WebKit bug 221031 (2021-01-27, an app's web view on
  iOS 14.4): after the user allowed the camera, "NotAllowedError ... Afterwards the permission
  request will not come again, only after I re-install the whole app"; a WebKit engineer: the page
  must come from an HTTP or HTTPS address. WebKit bug 255770 (2023-04-21): "Occasionally, the
  camera in iPhone doesn't work in SFSafariViewController ... But it works all fine in Safari", on
  iPhone SE, 8, 12 mini, 14, 14 Pro, 14 Pro Max with iOS 15.6 to 16.4 (status NEW when read).
  Instagram's or Facebook's own in-app browser was not tested by me
- **Source:** https://bugs.webkit.org/show_bug.cgi?id=183201, =221031, =255770 (read 2026-12-11
  11:29; saved `work/pages/bugs.webkit.org/webkit-bug-183201.txt`, `-221031.txt`, `-255770.txt`)
- **Label:** POST (bug reports; the quoted answers are by a WebKit engineer)

**5.10** A web AR platform that many developers built on is being shut down: 8th Wall (Niantic)
- **Evidence:** Niantic: "we've made the difficult decision to wind down the 8th Wall service."
  "February 28, 2026: End of platform access ... developers will no longer be able to create an
  account, log in, edit or create projects, or export projects or assets." "After February 28,
  2027: 8th Wall hosting services will be decommissioned". (Meta's Spark AR effects ended in
  January 2025: report statement 4.3.) For us: depending on someone else's web AR engine is a risk
  to the product itself (JUDGEMENT)
- **Source:** https://info.nianticspatial.com/blog/next-chapter (2026-12-11 11:21; saved
  `work/pages/info.nianticspatial.com/niantic-8thwall-next-chapter.txt`)
- **Label:** COMPANY (the last sentence is JUDGEMENT)

**5.11** Google's phone libraries for face points send usage data by default, with no setting to
turn it off
- **Evidence:** MediaPipe #6397 (2026-11-06): "MediaPipe Tasks SDK automatically collects and
  transmits telemetry data when used for Face Landmarker processing ... telemetry is enabled by
  default, and there is no official API to disable it." Answer (2026-11-16, by a contributor whose
  employer was not checked): "MediaPipe v1.2.3 has no telemetry opt-out API for iOS or Android ...
  to avoid telemetry you can either build the SDK from source ... or block the telemetry endpoint
  ... No input data is ever sent". This concerns the iPhone and Android app libraries; the web
  library was not checked. For a product that promises "your face never leaves the phone", this
  must be handled (JUDGEMENT)
- **Source:** https://github.com/google-ai-edge/mediapipe/issues/6397 (`gh-mediapipe-6397.txt`)
- **Label:** POST

**5.12** On iPhones the browser took the 3D drawing away ("WebGL: context lost") from every
three.js page after an iOS update, and at random in heavier scenes; the cause found in one case was
a large lighting picture of the kind used for lens and frame reflections
- **Evidence:** three.js forum (2023-11-11): on iPhone 12 Pro (iOS 17.0.3) and iPad, "the console
  being overrun with the message: [Error] WebGL: context lost." even with no objects added;
  "this impacts AL[L] the examples on the Three.js website". A three.js maintainer: "This is not a
  three.js specific issue, it affects all WebGL applications. So please report the issue directly
  to Apple/WebKit." A later post: "I confirm this is no longer an issue with iPadOS 17.1.1".
  Babylon.js forum (2024-07-24): "i receiving randomly this error "WebGL: context lost." on Iphone
  XR/11/12/13 also latest version of with IOS 17, with both Safari and Chrome"; a week later: "the
  problem was mainly due to using .hdr maps in the scene. Replacing with .env doesn't seem to be
  this problem anymore" (.hdr = a large high-range lighting picture used for reflections; .env =
  Babylon's compressed form of it). A third thread (2023-10) shows the debate: one developer
  ("Don't use WebGL for Android/iOS native application (in WebView) because you will not get
  stable and smooth 60 FPS ... Many Android phones have 2-3 GB RAM"), another answering "You took
  the 0.001% of cases and made a generalized conclusion" (his crashes came with his PC's memory
  99% full). So: lost drawing is real on iPhones, its causes vary, and the page must survive it
  (the WebGL rule itself is block 4.4) (JUDGEMENT)
- **Source:** https://discourse.threejs.org/t/three-js-broken-on-ios-17-with-context-lost/58025,
  https://forum.babylonjs.com/t/webgl-context-lost-on-some-iphone-devices/52293,
  https://discourse.threejs.org/t/how-to-fix-context-lost-android-iphone-ios/56829 (read as /raw/,
  2026-12-11 11:26; saved `work/pages/discourse.threejs.org/threejs-forum-58025-ios17-context-lost-raw.txt`,
  `...-56829-context-lost-raw.txt`, `work/pages/forum.babylonjs.com/babylon-forum-52293-context-lost-iphone-raw.txt`)
- **Label:** POST (the last two sentences are JUDGEMENT)

**5.13** Inside an Android app's web view, the tracker returned no faces in live mode until the
phone's web view was updated: old phones can carry old browser engines
- **Evidence:** MediaPipe #5618 (2024-09-10), Android 12, iQOO Neo 3, "Android System WebView
  91.0.4472.144": "FaceLandmarker and GestureRecognizer just give the result with no faces or
  gestures" in VIDEO mode, while IMAGE mode worked. The reporter the next day: "Problem resolved
  when I upgrade 'Android System WebView' to latest version '128.0.6613.127'." (91 is 37 versions
  behind 128, so the phone's web view was far out of date; its exact age was not checked by me;
  JUDGEMENT)
- **Source:** https://github.com/google-ai-edge/mediapipe/issues/5618 (`gh-mediapipe-5618.txt`, 11:31)
- **Label:** POST (the bracket is JUDGEMENT)

**5.14** On iPhone, the live camera picture must be marked "playsinline", or the video jumps to
full screen and the page cannot draw glasses over it
- **Evidence:** WebKit (Apple's browser engine team), iOS 10 policy: "On iPhone, <video
  playsinline> elements will now be allowed to play inline, and will not automatically enter
  fullscreen mode when playback begins." and "<video> elements without playsinline attributes will
  continue to require fullscreen mode for playback on iPhone." The same post names the use that a
  try-on needs: "painting a playing <video> to a <canvas> without taking that <video> into
  fullscreen mode." For apps that embed a web view it adds: "For clients of the WebKit framework on
  iOS, these policies can still be controlled through API"
- **Source:** https://webkit.org/blog/6784/new-video-policies-for-ios/ (2026-12-11 10:59; saved
  `work/pages/webkit.org/webkit-video-policies-ios.html` and `.txt`)
- **Label:** COMPANY

**5.15** Inside an Android app's web view (the web window inside an app), the camera is refused
unless the app's own code says yes to it
- **Evidence:** Android's reference for WebChromeClient.onPermissionRequest: "Notify the host
  application that web content is requesting permission to access the specified resources and the
  permission currently isn't granted or denied. The host application must invoke
  PermissionRequest.grant(String[]) or PermissionRequest.deny()." and "If this method isn't
  overridden, the permission is denied." So a try-on page opened inside an app whose makers did not
  write this code cannot open the camera at all; the try-on's own code cannot fix that
- **Source:** https://developer.android.com/reference/android/webkit/WebChromeClient (2026-12-11
  11:00; saved `work/pages/developer.android.com/android-webchromeclient.html` and `.txt`, lines
  8638 to 8647 of the text copy)
- **Label:** COMPANY (the last sentence is JUDGEMENT)

**5.16** Inside an iPhone app's web view, video plays full screen unless the app's makers switched
inline playing on; the try-on page cannot switch it on itself
- **Evidence:** Apple's page for WKWebViewConfiguration.allowsInlineMediaPlayback (WKWebView = the
  web window an iPhone app embeds): "A Boolean value that indicates whether HTML5 videos play inline
  or use the native full-screen controller." "When adding a video element to an HTML document on
  iPhone, you must also include the playsinline attribute." "The default value of this property is
  false for iPhone and true for iPad." So on iPhone both the page (playsinline, 5.14) and the app
  (this setting) must allow it
- **Source:** https://developer.apple.com/documentation/webkit/wkwebviewconfiguration/allowsinlinemediaplayback
  read as its data file
  https://developer.apple.com/tutorials/data/documentation/webkit/wkwebviewconfiguration/allowsinlinemediaplayback.json
  (2026-12-11 11:01; saved
  `work/pages/developer.apple.com/apple-wkwebview-allowsinlinemediaplayback.html` and `.txt`)
- **Label:** COMPANY (the last sentence is JUDGEMENT)

**5.17** Inside an iPhone app's web view, the app decides whether the page may use the camera; the
method for that exists only from iOS 15
- **Evidence:** Apple's page for WKUIDelegate webView(_:requestMediaCapturePermissionFor:
  initiatedByFrame:type:decisionHandler:): "Determines whether a web resource, which the security
  origin object describes, can access to the device's microphone audio and camera video." "If you
  don't implement this method in your delegate, the system returns prompt" (that is, the person is
  asked). Available from "iOS 15.0" (macOS 12.0). The project already has the other condition, from
  WebKit: since iOS 14.3 getUserMedia is "automatically exposed if the embedding application is able
  to natively capture either audio or video" (r4 section 2.3)
- **Source:** https://developer.apple.com/tutorials/data/documentation/webkit/wkuidelegate/webview(_:requestmediacapturepermissionfor:initiatedbyframe:type:decisionhandler:).json
  (2026-12-11 11:02; saved `work/pages/developer.apple.com/apple-wkuidelegate-requestmediacapture.html`
  and `.txt`)
- **Label:** COMPANY

**5.18** Safari gives the camera only to pages on HTTPS, and (as written in 2017) only to a frame
inside a page when every frame up to the top page comes from the same secure site
- **Evidence:** WebKit, "A Closer Look Into WebRTC" (Safari 11, iOS 11): "Websites that wish to
  access capture devices need to meet two constraints. First, the document requesting the camera and
  microphone needs to come from a HTTPS domain." "Second, when a sub-frame requests a media capture
  device, the chain of frames leading to the main frame needs to come from the same secure origin."
  Whether later Safari versions relaxed the second rule (for example through the iframe "allow"
  attribute, 5.20) was not checked by me
- **Source:** https://webkit.org/blog/7763/a-closer-look-into-webrtc/ (2026-12-11 11:03; saved
  `work/pages/webkit.org/webkit-closer-look-into-webrtc-7763.html` and `.txt`, text lines 44 to 47)
- **Label:** COMPANY

**5.19** Safari lets only one tab use the camera at a time; when the shopper opens the camera in
another tab, the try-on's camera goes silent (black) without stopping
- **Evidence:** Same WebKit page: "to avoid unexpected capture, WebKit only allows one tab to
  capture video or audio at a time. Tabs already using capture devices will see their
  MediaStreamTracks silenced and receive the mute event when a new tab gains access." And when the
  user pauses the camera from Safari's icon: "WebKit will send silent audio and black video frames,
  and your website can present appropriate UI by listening for the mute and unmute events". So a
  try-on must watch for "mute" and tell the shopper, or it shows a frozen or black face (JUDGEMENT)
- **Source:** same page and saved copy, text lines 114 to 118
- **Label:** COMPANY (the last sentence is JUDGEMENT)

**5.20** Safari's camera picture is 640x480 unless the page asks for more
- **Evidence:** Same WebKit page: "Let's say the 640×480 default resolution of the capture video
  track is not good enough. Continuing with the previous example, changing it dynamically can be
  done as follows: videoSender.track.applyConstraints({width: 1280, height: 720});". (The project's
  row 4.17: TryOnMe refused to start on a 640x480 camera; a try-on must work at 640x480 and ask for
  more only as a wish, not a demand. JUDGEMENT)
- **Source:** same page and saved copy, text line 105
- **Label:** COMPANY (the bracket is JUDGEMENT)

**5.21** A try-on placed inside a shop's page as an iframe (a page from another site shown inside
the shop's page) gets the camera only if the shop's page allows it, in two places
- **Evidence:** Chrome for Developers, "Control browser features with Permissions Policy": "With
  Permissions Policy, if you add a cross-origin frame to the origin list, the iframe tag for that
  origin must include the allow attribute." "A cross-origin iframe (trusted-site.example) added to
  the origin list, without the allow attribute, is blocked from using the feature." "A cross-origin
  iframe (ad.example) which wasn't added to the origin list is blocked from using the feature, even
  if the allow attribute is included in the iframe tag." "camera" is one of the features it governs
  ("features like geolocation and camera are managed"). So the try-on's own code cannot open the
  camera from inside an iframe; each shop has to write allow="camera" and, if it sends this header,
  list the try-on's site (JUDGEMENT)
- **Source:** https://developer.chrome.com/docs/privacy-security/permissions-policy (2026-12-11
  11:03; saved `work/pages/developer.chrome.com/chrome-permissions-policy.html` and `.txt`, text
  lines 140 to 174)
- **Label:** COMPANY (the last sentence is JUDGEMENT)

**5.22** On iPhone, opening the camera a second time (for example to change the picture size or
switch cameras) blacked out the first camera picture for years (2017 to 2022); a WebKit developer
reported a change in 2022, and another developer still saw it after that
- **Evidence:** WebKit bug 179363, "iOS calling getUserMedia() again kills video display of first
  getUserMedia()" (opened 2017): "On iOS, a second call to getUserMedia() kills the display of a
  video stream obtained by an earlier call to getUserMedia(). The original stream displays fine
  until the subsequent getUserMedia() call, then goes black." Another developer, 2018-06-28: "This
  is a blocker for us in switching between front and back camera on Safari iOS." The WebKit
  engineer (youenn fablet, 2018-06-29): "applyConstraints should be the solution for changing the
  resolution of a given video track. At this point, it is not feasible to have two tracks with
  different resolutions." The same engineer, 2022-03-28: "Bug 237359 fixes the case of muting a
  video track when another video track is created on iOS" and "if a new camera device is used, we
  will stop the previous capture and start the new one as the current API we are using does not
  allow to capture both at the same time"; workaround: "clone the track instead of calling
  getUserMedia". A developer, 2022-11-07: "I still get a black screen (after 3 secs) on the second
  call to getUserMedia() on iOS". Status: "RESOLVED CONFIGURATION CHANGED". So: open the camera once,
  change its size with applyConstraints, and never ask for it twice (JUDGEMENT)
- **Source:** https://bugs.webkit.org/show_bug.cgi?id=179363 (2026-12-11 11:04; saved
  `work/pages/bugs.webkit.org/webkit-bug-179363.html` and `.txt`, text lines 16 to 24, 97 to 106,
  258 to 271, 289 to 293, 325 to 328)
- **Label:** POST, in WebKit's own bug tracker: the answers are by WebKit developer youenn fablet
  (that he speaks for Apple was not checked by me); the others are developers' reports; the last
  sentence is JUDGEMENT

**5.23** On iPhone a web page is killed and reloaded when it passes a memory limit that "varies by
device"; no official number was found by me
- **Evidence:** WebKit bug 249527 (a page that kept crashing on an iPhone 14). WebKit developer Ben
  Nham, 2023-01-31: "This webpage is dying because the WebContent process it's running in hit a
  memory limit (X GB, varies by device)." The same, 2023-02-01: "the web page can't use all 6GB of
  RAM on your device. The OS sets a lower memory limit on individual processes for many reasons
  (e.g. to make multitasking work well). But the amount of memory afforded to a webpage is still
  significant--it's much more than a gigabyte." The logged case had "phys_footprint_mb: 1183". The
  bug's status: "NEW". An Apple or WebKit document that states the limit as a number: not found by
  me (one search, 11:05)
- **Source:** https://bugs.webkit.org/show_bug.cgi?id=249527 (2026-12-11 11:05; saved
  `work/pages/bugs.webkit.org/webkit-bug-249527.html` and `.txt`, text lines 143 to 187)
- **Label:** POST in WebKit's own bug tracker, answered by a WebKit developer (his employer not
  checked by me)

**5.24** Every browser on an iPhone is Safari's engine inside (outside the EU and Japan), so
Chrome on iPhone has Safari's camera and memory limits too
- **Evidence:** Apple's App Review Guidelines, 2.5.6: "Apps that browse the web must use the
  appropriate WebKit framework and WebKit JavaScript. You may apply for an entitlement to use an
  alternative web browser engine in your app. Learn more about these entitlements for the EU and
  Japan." So the blocks 5.14, 5.18 to 5.20, 5.22, 5.23, 5.25 and 6.5 apply to Chrome, Firefox,
  Instagram's and every other app's web window on an iPhone, except where the EU or Japan rule is
  used (JUDGEMENT)
- **Source:** https://developer.apple.com/app-store/review/guidelines/ (2026-12-11 11:05; saved
  `work/pages/developer.apple.com/apple-app-review-guidelines.html` and `.txt`, text line 243)
- **Label:** COMPANY (the last sentence is JUDGEMENT)

**5.25** On iPhone (iOS 15), taking a screenshot while the camera was on turned the camera picture
black, with no event telling the page
- **Evidence:** WebKit bug 230698, "REGRESSION: getUserMedia camera stream fails after viewing a
  screenshot" (2021): "On iOS 15 getUserMedia camera stream fails after viewing a screenshot
  (instant markup). This previously worked on iOS 14.8." "After the users exits the instant markup
  view, Safari give no indication of a change ('VisibilityChange', 'pageshow' are not called)." "The
  camera feed is now black". WebKit developer youenn fablet, 2021-09-29: "I think this is indeed a
  regression where camera track gets muted. This is detectable using onmuted. But we do not unmute
  when getting back. Putting Safari in the background for a second then back to foreground is
  unmuting the track." Status: "RESOLVED DUPLICATE of bug 230538" (bug 230538 not opened by me).
  Shoppers screenshot a try-on to share it, so this is the kind of break a try-on meets (JUDGEMENT)
- **Source:** https://bugs.webkit.org/show_bug.cgi?id=230698 (2026-12-11 11:06; saved
  `work/pages/bugs.webkit.org/webkit-bug-230698.html` and `.txt`, text lines 14 to 57)
- **Label:** POST in WebKit's own bug tracker, answered by a WebKit developer (his employer not
  checked by me); the last sentence is JUDGEMENT

**5.26** Safari had a separate limit on the memory of all drawing surfaces (canvases) of a page;
past it, new drawing surfaces failed, and on iPhone only quitting Safari cleared it (2019 to 2023)
- **Evidence:** WebKit bug 195325, "Canvas context allocation fails because 'Total canvas memory use
  exceeds the maximum limit'" (opened for iOS 12): "Canvas elements without a strong references do
  not get garbage collected immediately in Safari on iOS 12. No issues in iOS 11." Console message
  quoted: "Total canvas memory use exceeds the maximum limit (384 MB)." A developer, 2020-03-24:
  "at some point it just gives up and returns null for the context." WebKit developer Dean Jackson,
  2022-06-21, the options: "A. Do nothing - this is expected behaviour [1]. The workaround of setting
  the canvas size to 0 is probably the best solution." "B. Remove the canvas-specific limit. This
  would allow pages to create more/bigger canvas elements, although this means they are more likely
  to hit the overall Web page limit (iOS process limit) at which point the whole page will crash."
  A developer, 2023-04-12 (iOS 16.4): "Reloading the page doesn't help" "The only fix is to
  force-quit Safari". Then "Committed 265628@main" (2023-06-29), linked to Safari Technology
  Preview 174; status "RESOLVED FIXED". Which iOS version carries the fix, and what the limit is
  now, was not checked by me. A try-on that makes a new drawing surface for each snapshot or each
  frame picture can hit this on older iPhones (JUDGEMENT)
- **Source:** https://bugs.webkit.org/show_bug.cgi?id=195325 (2026-12-11 11:07; saved
  `work/pages/bugs.webkit.org/webkit-bug-195325.html` and `.txt`, text lines 14 to 28, 73 to 78,
  107 to 117, 236 to 240, 270 to 283)
- **Label:** POST in WebKit's own bug tracker, with answers by a WebKit developer (his employer not
  checked by me); the last sentence is JUDGEMENT

**5.27** Even where the browser has WebGPU, Chrome may switch it off for a given graphics chip,
and on a laptop it always uses the weaker built-in graphics chip
- **Evidence:** Chrome for Developers, "WebGPU: Troubleshooting tips and fixes": "WebGPU requires
  Chrome 113 or greater on ChromeOS, macOS, Windows and Chrome 121 or greater on Android." "The GPU
  adapter is null" (adapter = the graphics chip the page is given): "The GPU hardware has been
  specifically blocklisted. If you see 'WebGPU has been disabled via blocklist or the command line'
  in chrome://gpu ..." And: "Chrome always uses the same GPU adapter that's been allocated for other
  Chrome workloads, which for laptops is generally the integrated graphics card, due to the power
  usage aspect (ie: power saving). It means the powerPreference option doesn't have any impact when
  calling requestAdapter()." So a try-on must start without WebGPU and must be sized for the
  built-in graphics of a cheap laptop, like this project's Intel UHD (JUDGEMENT)
- **Source:** https://developer.chrome.com/docs/web-platform/webgpu/troubleshooting-tips
  (2026-12-11 11:09; saved `work/pages/developer.chrome.com/chrome-webgpu-troubleshooting.html` and
  `.txt`, text lines 135 to 163)
- **Label:** COMPANY (the last sentence is JUDGEMENT)

**5.28** The try-on's files (model, code, frame models) are downloaded again for every shop site:
since Chrome 86 the browser's cache is kept separately per site, even when the files come from the
same server
- **Evidence:** Chrome for Developers, "Gaining security and privacy by partitioning the cache":
  "Chrome will partition its HTTP cache starting in Chrome 86." "cached resources will be keyed using
  a new 'Network Isolation Key' in addition to the resource URL. The Network Isolation Key is
  composed of the top-level site and the current-frame site." Example: a page b.example "requests the
  same image (https://x.example/doge.png). Though the same image was loaded in the previous example,
  since the key doesn't match it will not be a cache hit." So a shopper who used the try-on on shop A
  downloads the whole engine again on shop B (the project measured 14.9 MB for Fittingbox, 8.24),
  and the vendor pays the network cost each time (JUDGEMENT)
- **Source:** https://developer.chrome.com/blog/http-cache-partitioning (2026-12-11 11:11; saved
  `work/pages/developer.chrome.com/chrome-http-cache-partitioning.html` and `.txt`, text lines 155
  to 192)
- **Label:** COMPANY (the last sentence is JUDGEMENT)

**5.29** Safari deletes a site's stored files (including a model kept in the browser's storage)
after seven days of Safari use without the shopper using that site, so returning shoppers download
everything again
- **Evidence:** WebKit, "Full Third-Party Cookie Blocking and More" (iOS and iPadOS 13.4, Safari
  13.1): "7-Day Cap on All Script-Writeable Storage" "deleting all of a website's script-writable
  storage after seven days of Safari use without user interaction on the site. These are the
  script-writable storage forms affected (excluding some legacy website data types): Indexed DB
  ... SessionStorage ... Service Worker registrations and cache". (Indexed DB and the Service Worker
  cache are where a page can keep a downloaded model.) Web apps added to the home screen "have their
  own counter of days of use"
- **Source:** https://webkit.org/blog/10218/full-third-party-cookie-blocking-and-more/ (2026-12-11
  11:11; saved `work/pages/webkit.org/webkit-full-third-party-cookie-blocking.html` and `.txt`,
  text lines 65 to 75)
- **Label:** COMPANY (the bracket is JUDGEMENT)

**5.30** Most people refuse a permission prompt that appears before they did anything, and a
refused camera is hard to get back
- **Evidence:** web.dev (written by Chrome's team), "Web permissions best practices": "Chrome
  telemetry shows that 77% of permission prompts on desktop are shown without a signal of user
  intent, and consequently, only 12% of such prompts are allowed. After a user interaction, allow
  rates increase to 30%." "Once a user has permanently denied access to a permission-gated
  capability, browsers honor that decision." "Recovering from the blocked state of a capability
  intentionally takes effort." It advises "a so-called pre-prompt, where you explain to your users
  what is about to happen". These figures are for all kinds of permission prompts on desktop, not
  for the camera alone (camera-only figures: not found by me). So the camera request must come only
  after the shopper presses "try on", with a plain reason, and a shopper who refused once needs a
  photo-upload path (JUDGEMENT)
- **Source:** https://web.dev/articles/permissions-best-practices (2026-12-11 11:13; saved
  `work/pages/web.dev/webdev-permissions-best-practices.html` and `.txt`, text lines 128 to 177)
- **Label:** COMPANY (the last sentence is JUDGEMENT)

**5.31** On computers whose graphics chip Chrome does not accept, 3D drawing in the page will soon
simply fail: Chrome is removing its slow software stand-in for WebGL, and says WebGL is never
guaranteed
- **Evidence:** Chromium Docs, "Using Chromium with SwiftShader" (SwiftShader = Chrome's software
  stand-in that draws WebGL on the main processor when there is no usable graphics chip):
  "Allowing automatic fallback to WebGL backed by SwiftShader has been deprecated and WebGL context
  creation will soon fail instead of falling back to SwiftShader." Reasons: "SwiftShader is a high
  security risk" and "Users have a poor experience when falling back from a high-performance
  GPU-backed WebGL to a CPU-backed implementation." "Chromium and other browsers do not guarantee
  WebGL availability. Please test and handle WebGL context creation failure and fall back to other
  web APIs such as Canvas2D or an appropriate message to the user." How many computers this hits:
  a figure in a Chrome mailing-list thread (shown in a search result) was not opened by me. For a
  product meant for "any user pc", a try-on needs a plan for no WebGL at all (for example a photo
  mode drawn on a server or in 2D) (JUDGEMENT)
- **Source:** https://chromium.googlesource.com/chromium/src/+/main/docs/gpu/swiftshader.md
  (2026-12-11 11:15; saved `work/pages/chromium.googlesource.com/chromium-docs-swiftshader.html` and
  `.txt`, text lines 20 to 30)
- **Label:** COMPANY (the last two sentences are JUDGEMENT)

**5.32** A browser pipeline (WebAssembly, MediaPipe, WebGL, three.js) does not by itself give a
speed guarantee; cheap phones are several times slower
- **Evidence:** "Wu et al. use WebAssembly, MediaPipe, WebGL and three.js in the browser front
  end, but this arrangement does not itself establish a latency guarantee." Welivita et al.:
  "60.3 fps on a 1.80 GHz PC with 4 GB RAM and 8.6 fps on a 1.2 GHz Android device with 1 GB RAM"
  (640x480 camera)
- **Source:** MDPI review https://www.mdpi.com/2079-9292/15/22/5282, section 10.2 (lines 493 to 497)
- **Label:** PAPER

**5.33** (from Marelli) Low-end phones and slow internet forced small glasses files
- **Evidence:** "Since the web application must still be usable on low-end devices and slow
  internet connections, the 3D models of the glasses have been optimized to reduce the size of
  the files to be transferred, in order to keep loading times below one second in most cases."
- **Source:** Marelli https://www.mdpi.com/1424-8220/22/10/3832, section 5.4 (copy line 786)
- **Label:** PAPER

**5.34** A model running inside a web page is many times slower than the same model in an app
- **Evidence:** "in-browser inference exhibits a substantial latency gap, averaging 16.9 times
  slower on CPU and 4.9 times slower on GPU compared to native inference on PC devices. The gap on
  mobile CPU and mobile GPU is 15.8 times and 7.8 times, respectively." (Note: the paper's own
  introduction gives "30.6x on GPU" for PCs, not 4.9x; the two numbers disagree inside the
  paper.) Causes named: "underutilized hardware instruction sets, inherent overhead in the
  runtime environment, resource contention within the browser, and inefficiencies in software
  libraries and GPU abstractions"
- **Source:** https://arxiv.org/html/2402.05981 abstract and section 1 (copy lines 88, 89, 109)
- **Label:** PAPER

**5.35** Running the face model on the graphics chip fights with drawing the page on the same chip:
faster model, jerkier page
- **Evidence:** "while WebGL-based inference generally boasts faster execution time compared to
  Wasm, it also results in significant degradation of up to 62.7% in smoothness due to resource
  conflicts arising from the competition between inference and the web application's reliance
  on GPU resources." "in-browser inference leads to a significant 67.2% increase in the time it
  takes for GUI components to render". Advice to web developers: use the CPU (WebAssembly) path
  for a smoother page, "albeit with a slight increase in inference latency"
- **Source:** browser inference study https://arxiv.org/html/2402.05981, abstract and section 1
  (copy lines 91, 112, 115)
- **Label:** PAPER (for a try-on, which must both run a face model and draw 3D glasses every
  picture, this conflict applies directly: JUDGEMENT)

**5.36** The first run is slow, and how slow differs hugely between devices; the graphics-chip
path is slowest to start because its programs are compiled at start
- **Evidence:** "In-browser inference exhibits severe warmup latency in WebGL because the shader is
  compiled in this stage" (shader = a small program for the graphics chip). On GPU "the setup and
  warmup latency is higher, being 1.2x and 14.1x higher compared to CPU". "the variance in warmup
  latency reached 25.3x on the Wasm backend and 14.4x on the WebGL backend" across devices
- **Source:** browser inference study https://arxiv.org/html/2402.05981, sections 4.1 (copy
  lines 199, 746, 757)
- **Label:** PAPER

**5.37** There is no typical phone: chips, graphics drivers and supported graphics standards differ,
so one setting does not suit all
- **Evidence:** OODIn: "there is no 'typical' smartphone or SoC and this makes it unusually
  difficult to apply optimisations that generalise across diverse devices" (SoC = the phone's main
  chip). Google: other engines use OpenCL, which "is not a part of the standard Android
  distribution", so those apps "may not be able to guarantee their inference performance e.g. on
  Google Pixel devices. Also note that SNPE does not run on devices with Arm Mali GPUs." Graphics
  chip start-up: "GPU backends require initialization involving shader compilation and
  optimization by the driver before inference. The cost of this process depends on network size
  and may take from few milliseconds to seconds"
- **Source:** https://ar5iv.labs.arxiv.org/html/2106.04723 section I (copy line 46);
  https://ar5iv.labs.arxiv.org/html/1907.01989 sections 3 and 5 (copy lines 200 to 202, 549 to
  553)
- **Label:** PAPER

## 6. Performance and battery

**6.1** Live face tracking plus 3D drawing keeps the graphics chip fully busy, even on a strong
desktop card
- **Evidence:** Jeeliz glasses widget #22 (2020-04-17), "100% GPU Usage on AMD Vega 64": with the
  plain demo "my GPU fan spins up ... it is being pushed to 100% usage for the duration of the
  demo." The maintainer: "it is normal, this library requires some computing power to detect your
  face and proceed to the rendering." On a phone this means heat and battery (JUDGEMENT; see 6.12
  on phones slowing down when hot)
- **Source:** https://github.com/jeeliz/jeelizGlassesVTOWidget/issues/22 (`gh-jeeliz-vto-22.txt`)
- **Label:** POST

**6.2** Google's newer face tracker felt slower than its old one in web pages, and the old one is
no longer being fixed
- **Evidence:** MediaPipe #5699 (2024-10-26): "face landmarker from task vision is slower like not
  responsive on the face, but legacy solution is more responsive i use javascript". Google: "We are
  aware of the issue noted here: #5130. Unfortunately, there's limited action we can take on the
  legacy face mesh." Closed by a bot for no activity (2024-11-13). The issue it points to, #5130
  (2024-02-09, Python on a Mac M2): "FaceLandmarkers is two times slower than FaceMesh even though
  both return only the facial landmarks", and "the speed up from switching from CPU to GPU for the
  FaceLandmarker is rather small (~15% faster, Mac M2) while the HandLandmarker improves by about
  80%". Google closed it on 2025-08-28 saying the legacy feature's support "has been completely
  ended"
- **Source:** https://github.com/google-ai-edge/mediapipe/issues/5699 (`gh-mediapipe-5699.txt`);
  https://github.com/google-ai-edge/mediapipe/issues/5130 (`gh-mediapipe-5130.txt`, 11:31)
- **Label:** POST

**6.3** Running the tracker in a background thread (so the page stays smooth) did not load in the
modern way, and the fix stayed in one developer's own copy
- **Evidence:** MediaPipe #5257 (2024-03-24), "Problem when using mediapipes from inside a worker
  loaded as a module": "When loading the code I get an importScript exception" (worker = a
  background thread of a web page). The reporter (2024-05-09): "I managed to patch the library and
  solve the issue by using a custom build of the package ... the version seems to be unchanged, not
  including the necessary changes ... So, the problem persists". A later issue with a similar title
  (#5527, "Facelandmarker failed to load inside a module web worker") was not opened; the list
  shows it closed on 2026-06-29. (The project found that Chrome's CPU slowdown does not reach
  workers, report 8.46, and that threads need special site headers, report 11.6)
- **Source:** https://github.com/google-ai-edge/mediapipe/issues/5257 (`gh-mediapipe-5257.txt`, 11:31);
  list `gh-mediapipe-q-facelandmarker-gpu-web.txt`
- **Label:** POST

**6.4** A free-library try-on built by a developer was "a bit slow" for the client; wrappers make
it slower; on some phones reading the video element directly is much slower than copying it to a
canvas first
- **Evidence:** A wristwatch try-on maker (2026-03-30): "The speed isn't really satisfactory yet and
  my client still finds it a bit slow." And: "since TensorFlow also uses Mediapipe under the hood,
  it actually sits on top of Mediapipe, which makes it even slower. I even tried compiling ... into
  WebAssembly, but it still wasn't fast enough." Another developer (2026-04-01): "on some devices
  running the inference on the HTML video element was significantly slower than drawing the video
  feed on an HTML canvas and running the inference on the canvas."
- **Source:** https://discourse.threejs.org/t/can-threejs-mediapipe-be-any-faster/90680 (raw copy as in
  1.1; posts #1, #5, #8)
- **Label:** POST

**6.5** On iPhone in Low Power Mode, Safari draws a page at most 30 times a second, on purpose;
it also drops below 60 when the phone is "busy, warm, or low in memory"
- **Evidence:** WebKit bug 215745, "Throttling requestAnimation Frame to 30 FPS in low power mode
  on iOS 14 (but not iOS 13)" (requestAnimationFrame = the browser's call that runs a page's
  drawing once per screen refresh). Answer by WebKit developer Said Abou-Hallawa, 2020-08-24: "This
  is intentional. In fact the behavior in iOS 13 was a bug." "In r213169, rAF was throttled to 30fps
  when low power mode is on." "Webkit and other browsers strive hard to achieve 60fps for rAF but it
  is not guaranteed. If the animation is really complex such that the frame is drawn in more than
  16ms, rAF will be running lower than 60fps. A similar situation is when the device is busy, warm,
  or low in memory." "Running rAF with 30fps is a little bit rough but it is okay." Status:
  "RESOLVED INVALID" (that is, not a bug). So a try-on on iPhone must look right at 30 pictures a
  second, and the project's speed tests on iPhone must say whether Low Power Mode was on (JUDGEMENT)
- **Source:** https://bugs.webkit.org/show_bug.cgi?id=215745 (2026-12-11 11:05; saved
  `work/pages/bugs.webkit.org/webkit-bug-215745.html` and `.txt`, text lines 16 to 48)
- **Label:** POST in WebKit's own bug tracker, answered by a WebKit developer (his employer not
  checked by me); the last sentence is JUDGEMENT

**6.6** The first run of a model in the browser's graphics path is slow, because its small
programs for the graphics chip (shaders) are built on the main thread at first use; the makers
advise a "warm-up" run
- **Evidence:** Same TensorFlow.js page: "These shaders are assembled and compiled lazily when the
  user asks to execute an operation. The compilation of a shader happens on the CPU on the main
  thread and can be slow." "In a typical machine learning model, this means weights are uploaded
  during the first p[rediction]" (cut in the printed line). "If you care about the performance of
  the first prediction through your model or TensorFlow.js code, we recommend warming the model up
  by passing an input Tensor of the same shape before real data is used." And on choosing:
  "WASM is a good choice when models are smaller or you care about lower-end devices that lack
  WebGL support (OES_texture_float extension) or have less powerful GPUs." This is one cause of the
  slow start-up the project measured (8.40: 3.4 to 4.9 s for Fittingbox) (JUDGEMENT)
- **Source:** same page and saved copy, text lines 175 to 185 and 221 to 224
- **Label:** COMPANY (the last sentence is JUDGEMENT)

**6.7** On a laptop on battery, Chrome's Energy Saver lowers the screen's refresh rate, so a
try-on gets fewer drawing turns a second and must not count on 60
- **Evidence:** Chrome for Developers, "What developers need to know about Chrome's Memory and Energy
  Saver modes" (Chrome 108): "When Energy Saver mode is enabled, Chrome conserves battery power by
  reducing the display refresh rate, affecting scrolling and animation fidelity and video frame
  rates." "if your site uses requestAnimationFrame() loops and assumes that exactly 16.67
  milliseconds will have elapsed between callbacks, your animations will run twice as slow when
  Energy Saver mode is enabled." "There is no dedicated web API to measure display refresh rate".
  The same page on Memory Saver: tab discards "are almost identical to page reloads", so a try-on
  left in a background tab may be thrown away and must start again cleanly. Together with 6.5
  (iPhone Low Power Mode, 30 a second), speed tests must name the power mode (JUDGEMENT)
- **Source:** https://developer.chrome.com/blog/memory-and-energy-saver-mode (2026-12-11 11:07;
  saved `work/pages/developer.chrome.com/chrome-memory-energy-saver.html` and `.txt`, text lines
  114, 171 to 180)
- **Label:** COMPANY (the last sentence is JUDGEMENT)

**6.8** Phones keep full speed only for a short time, then slow down when hot; Android tells apps
to lower their own work before that happens
- **Evidence:** Android Developers, "Thermal API" (for games): "The potential performance of your
  app is limited by the thermal state of the device, which can vary based on characteristics such
  as weather, recent usage, and the device's thermal design. Devices can only maintain a high level
  of performance for a limited amount of time before being thermally throttled." "Once the device
  overheats, the workload must drop below the sustainable performance level in order to dissipate
  heat." The page is for native apps (games); whether a web page can read the phone's heat state
  was not checked by me. A try-on (camera + face model + 3D drawing, all at once) should be timed
  over several minutes on a phone, not only in the first seconds, and should be able to lower its
  own load (JUDGEMENT)
- **Source:** https://developer.android.com/games/optimize/adpf/thermal (2026-12-11 11:14; saved
  `work/pages/developer.android.com/android-adpf-thermal.html` and `.txt`, text lines 785 to 810)
- **Label:** COMPANY (the last two sentences are JUDGEMENT)

**6.9** Speed numbers in papers are for one part on one machine, often a strong one; the whole
camera-to-screen delay and long running are not measured
- **Evidence:** Table 4 (five representative systems), for the live system of Welivita et al.: "no
  independent complete capture-to-display latency measurement"; for Marelli et al.: "network/
  display delays excluded"; Kobayashi et al.'s row gives only a frame rate (18 fps on a desktop
  Core i7); the other two are "not live tracking of a moving wearer" and "Offline inference".
  Reconstruction timed on "an Intel Core i7 7700 and NVIDIA Quadro RTX 6000 after discarding the
  first execution to represent a hot start. That protocol cannot establish sustained mobile
  responsiveness". Open challenge H08: "stability, tracking recovery and sustained operating
  budgets"
- **Source:** MDPI review https://www.mdpi.com/2079-9292/15/22/5282, Table 4 and sections 11.3 and 12.2 (lines 512, 546, 661)
- **Label:** PAPER

**6.10** The cloud route adds delays that the papers leave out
- **Evidence:** Marelli et al. "place reconstruction and fitting in a cloud back end, with browser
  acquisition and display; application component times exclude unmeasured transfer and display
  delays" (reconstruction 0.62 s, size estimation 0.13 s)
- **Source:** MDPI review https://www.mdpi.com/2079-9292/15/22/5282, section 10.2 and Table 4 (lines 497, 519 to 521)
- **Label:** PAPER

**6.11** A model in a web page can take far more memory than its file size
- **Evidence:** "in-browser inference imposes significant memory demands, at times exceeding 334.6
  times the size of the DL models themselves, partly attributable to suboptimal memory
  management."
- **Source:** browser inference study https://arxiv.org/html/2402.05981, abstract (copy line 90)
- **Label:** PAPER

**6.12** A model run on every camera picture heats the phone, and the phone then slows itself down;
a short test hides this
- **Evidence:** Google: "an increase in the phone's thermal profile causes throttling resulting in
  slower computation"; "Figure 8 shows how inference performance degrades over a sustained period
  of time due thermal throttling of the device." "For ongoing run-time inference, e.g. video
  segmentation, the right half illustrates the potential impact of thermal throttling due to
  sustained performance." OODIn, on a Samsung A71 (a mid-price phone) processing "a continuous
  stream of images from the camera": "After the 85th processed image, the NNAPI's performance
  rapidly deteriorates due to frequency reduction as dictated by the DVFS governor" (the phone
  lowers its chip speed); "After several inferences, GPU throttling is launched" too
- **Source:** https://ar5iv.labs.arxiv.org/html/1907.01989 sections 1 and 5 (copy lines 72, 73,
  554 to 561); https://ar5iv.labs.arxiv.org/html/2106.04723 section V (copy lines 339, 341)
- **Label:** PAPER (OODIn used a larger image model, InceptionV3, not a face model)

**6.13** In a camera-based view it is better to hold the camera picture back so the drawn object
arrives with it, than to show the picture fast and the object late
- **Evidence:** "users are able to perform significantly better when virtual and real-world
  latencies are matched (as in the case of simulated video see-through AR with perfect
  augmentation-to-real-world registration). Unequal levels of latency led to reduction in
  performance, even when overall latency levels were lower compared to the matched case."
  Delays make the virtual object "lag behind their real-world counterparts, resulting in
  'swimming' and misregistration". "One potential advantage of VST over OST is the option of
  delaying the video of the real scene so that it matches the virtual elements. The resulting AR
  display will be free from spatial misalignments, but at the cost of higher lag in the
  presentation of the real-world backdrop." (VST = video see-through, the camera picture shown on
  a screen, which is what a try-on is)
- **Source:** https://www.frontiersin.org/journals/ict/articles/10.3389/fict.2016.00034/full
  abstract, introduction, related work (copy lines 196, 199, 213)
- **Label:** PAPER. JUDGEMENT: this is the design our measurement found in Fittingbox (docs/07
  row 8.25: picture held back 2.2 to 2.4 frames, glasses lag 0 frames)

## 7. Testing and measuring quality

**7.1** There is no shared test to compare web face trackers; the makers themselves say it is hard
- **Evidence:** WebAR.rocks.face #39 (2023-04-11), asked for benchmarks against MediaPipe. The
  maintainer: "AFAIK there is no performance benchmarks to compare different webar solutions ...
  The performance of the techs is highly platform dependant. Some are running more on the GPU,
  others on the CPU ... the GPU architecture changes a lot between GPU markers ... The landmarks are
  often not the same. There is often a trade-off between accuracy and performance."
- **Source:** https://github.com/WebAR-rocks/WebAR.rocks.face/issues/39 (`gh-webarrocks-face-39.txt`)
- **Label:** POST

**7.2** Phone-specific bugs stay unfixed because the makers do not have the phone, or close the
issue when they cannot repeat it
- **Evidence:** Jeeliz FaceFilter #292 (2023-01-17), "Stretched face on Android Chrome" (not on
  iPhone). The maintainer: "I don't have an android phone to test ... You can also mail me a device
  with the issue." MediaPipe #4539 (iPhone crash, 5.5) was closed by a bot after Google wrote "We
  are not able to reproduce the issue"; #5699 (6.2) was also closed by a bot for no activity
- **Source:** https://github.com/jeeliz/jeelizFaceFilter/issues/292 (`gh-jeeliz-facefilter-292.txt`);
  MediaPipe #4539 and #5699 as above
- **Label:** POST

**7.3** What keeps coming back in the free glasses try-on projects is adding frames and fitting the
code into a website, more than tracking quality
- **Evidence:** A keyword count over the 75 issue titles of the Jeeliz glasses widget (48),
  WebAR.rocks.face (23) and bensonruan/Virtual-Glasses-Try-on (4), by `scripts/r12b_count_themes.py`,
  after removing two false hits by hand ("Safari" contains "far"; "jeelizGlassesVTOWidget cannot
  work" contains "Glasses"): adding or converting 3D frame models 18 titles (for example "How to
  add new glasses model to database", "how to convert glb to josn file", "Invalid SKU" three times);
  setting it up inside an app or website 17 (Next.js, React, Vue, "Plugin stuck in Loading");
  camera 9 ("Video resolution/quality is lower than the camera capability" #14, "Camera not
  detected in Chrome" #35, "WEBCAM_UNAVAILABLE" WebAR.rocks #40); a browser or device 6; tracking
  quality 2; speed 2. One title can count in several themes. In Google's MediaPipe, GitHub's search
  found 22 issues for "face mesh glasses", 18 for "face landmarker memory", 16 for "face landmarker
  ios web", 14 for "face landmarker gpu web", 12 for "slow", 8 for "jitter" (search hits, not all
  read). Reading: for the free projects, the frame catalogue and the integration were the daily
  pain (JUDGEMENT)
- **Source:** lists saved `work/pages/github.com/gh-jeeliz-vto-issues-all.txt`, `...-p2.txt`,
  `gh-webarrocks-face-issues-all.txt`, `gh-bensonruan-vto-issues-all.txt`, `gh-mediapipe-q-*.txt`
  (2026-12-11 11:18)
- **Label:** POST (counts) and JUDGEMENT (reading)

**7.4** Google publishes how far its face points are off, as a share of the eye distance: 2.62%
while tracking, 3.24% on the first picture, and the human markers themselves disagree by 2.56%
- **Evidence:** Same model card: error measured as "Mean Absolute Error normalized by Interocular
  Distance" (the distance between the eye centres), on 1,700 selfie pictures from 17 regions.
  "Total for all regions 2.62 [tracking mode] 1.03 [standard deviation] 3.24 [first frame] 1.29".
  Southern Asia: 2.97 tracking, 3.49 first frame; Europe 3.17 / 3.73; Central America 3.27 / 3.85
  (the worst). "compare the error range to the human annotation discrepancy, which is 2.56% IOD MAE.
  We flag any group that has a higher error rate than this discrepancy." For an eye distance of
  60 mm, 2.62% is about 1.6 mm per point on average (my arithmetic). So the free model's points are
  already about as uncertain as the people who marked the training pictures, and millimetre-true
  frame size cannot rest on single points of one picture (JUDGEMENT). The card has no numbers for
  side views, glasses wearers or low light: not found by me in its 7 pages
- **Source:** same PDF and text copy, lines 164 to 184, 201 to 267
- **Label:** COMPANY (the arithmetic and the last two sentences are JUDGEMENT)

**7.5** Safari has a built-in fake camera for tests, so camera code can be tested without a face
in front of the screen; Safari's own page names it for automated tests
- **Evidence:** WebKit, "A Closer Look Into WebRTC": "In the Develop > WebRTC menu, you can select
  'Use Mock Capture Devices' to replace the use of real capture devices with a mock one." "the mock's
  predictable data makes it easy to evaluate aspects of streaming media playback including
  synchronization, latency, and selection of input device." "The mock can also be useful for
  running automated tests in a continuous integration system." (The mock plays a fixed test
  pattern, not a face, so it tests the camera path, not the face tracking. JUDGEMENT)
- **Source:** https://webkit.org/blog/7763/a-closer-look-into-webrtc/ (2026-12-11 11:03; saved
  `work/pages/webkit.org/webkit-closer-look-into-webrtc-7763.txt`, text lines 48 to 50)
- **Label:** COMPANY (the bracket is JUDGEMENT)

**7.6** What must be measured in a live try-on is spelled out, and almost nobody measures it
- **Evidence:** "Deployment evaluation should measure capture-to-display latency, initialization,
  dropped frames, and sustained operation". "A deployment-oriented assessment should therefore
  record tracking loss and recovery, regional boundary stability, and illumination transitions
  alongside appearance quality. Tests should retain the motion and visibility conditions that
  trigger failure, rather than averaging them away within favourable video segments."
- **Source:** MDPI review https://www.mdpi.com/2079-9292/15/22/5282, sections 10.1 and 10.2 (lines 491, 497)
- **Label:** PAPER

**7.7** Papers cannot be compared with each other: each uses its own test, its own numbers and
its own machine
- **Evidence:** "heterogeneous protocols preclude a global ranking"; "geometry comparisons, image
  metrics, and user ratings do not establish a shared independently validated end-to-end physical
  frame-fitting benchmark"
- **Source:** MDPI review https://www.mdpi.com/2079-9292/15/22/5282, sections 13.1 and 10.4 (lines 672, 537)
- **Label:** PAPER

**7.8** (from Marelli) Users wanted to move and resize the frame by hand, even with automatic fit
- **Evidence:** "some users suggested that we allow a manual resize and position of the frame"
- **Source:** Marelli https://www.mdpi.com/1424-8220/22/10/3832, section 6 (copy line 799)
- **Label:** PAPER

**7.9** Measuring the true delay of a camera-based AR view is itself hard; researchers built
special methods and hardware clocks for it
- **Evidence:** "Measuring Visual Latency in VR and AR devices has become increasingly complicated
  as many of the components will influence others in multiple loops and ultimately affect the
  human cognitive and sensory perception." They measure it through people's performance on a fast
  movement task and check it against "hardware instrumentation measurements"; the page links a
  "Microsecond Arduino Latency Clock"
- **Source:** https://www.microsoft.com/en-us/research/publication/measuring-system-visual-latency-through-cognitive-latency-on-video-see-through-ar-devices/
  (copy lines 95, 96)
- **Label:** PAPER (a headset study; our own camera-to-screen method is in docs/research/r6)

**7.10** The MDPI review's twelve open challenges, in one list (named in its section 12.2; its
Table S17 with the details is in a supplementary file that was not opened)
- **Evidence:** H01 capture quality fitted to the task; H02 true scale and face measurements with
  known error; H03 nose and ear support shape; H04 thin structures and which-is-in-front; H05
  frame, shadow, reflection and refraction together; H06 matching the light; H07 keeping the
  person and the product true in generated images; H08 stability, tracking recovery and sustained
  running budget; H09 personalisation and testing on different groups of people; H10 a linked
  test from face picture to real fit; H11 reproducible methods and complete pipeline timing; H12
  privacy and responsible reuse of face data (my plain-English wording of the review's own words)
- **Source:** https://www.mdpi.com/2079-9292/15/22/5282 section 12.2 (copy
  `work/pages/www.mdpi.com/mdpi-2026-eyewear-vto-review.txt` line 661)
- **Label:** PAPER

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
   Snapdragon phones on the graphics path (5.6), broke in iPhone browsers for about two months
   (5.5), and
   phone graphics may compute with less precision (1.7); Chrome can switch WebGPU off or drop its
   WebGL stand-in (5.27, 5.31); phones differ widely (5.37). The same evidence says: own the core
   tracker in the end, because the free one's makers close issues for lack of time (3.2, 6.2,
   7.2), its iPhone library sends usage data (5.11), and a whole web AR platform can shut (5.10).
2. Own the smoothing and the timing. The free trackers shake (1.1, 1.2, 1.14), iPhone's library
   does no smoothing at all (1.3), time-stamp mistakes break it (1.6), and eye movement moves the
   head position (1.5). Smooth only from the rigid parts of the head, give each picture a true
   time, and hold the camera picture back so that picture and glasses match (6.13; Fittingbox does
   this, report 8.25).
3. Do not take the frame's size from the face tracker. It gives every face the same size (2.3);
   developers could not get size right (2.1, 2.4); one camera cannot see true size (2.5); the
   tracker's own error is about 2.6% of the eye distance (7.4). Measure size another way (iris or
   a card, r4 section 3) and show the shopper how sure we are.
4. Hiding the arms needs a whole head with ears and a hair answer, not the face mesh. Google's
   face points stop at the front of the face, so arms show in side view (3.2); the invisible head
   hides other things unless the drawing order is handled (3.1); stand-in heads are generic (3.3)
   and hair is unsolved (3.4, 3.7); arms can flip into view on turns (1.11); the side view is
   where the tracker is weakest (1.8). The side view must be a named test.
5. Lenses and frames need their own drawing rules: generic see-through settings lose the hinge or
   hide what is behind the lens (4.1, 4.2); thin parts and thin highlights flicker unless more
   pixels are drawn, which costs power (4.3); a big lighting picture crashed iPhones (5.12); true
   contact shadow and room light are heavy (4.8, 4.9). And the daily work in the free projects
   was adding frames (7.3), with real frames hard to model (4.11, 4.12): the frame pipeline is a
   product in itself.
6. Keep the first download small and hide the warm-up. Google's tracker alone is about 15.5 MB
   (5.2), like Fittingbox's 14.9 MB (report 8.24); the browser keeps a separate copy per shop
   (5.28) and Safari deletes it after 7 days (5.29); the first run is slow until the graphics
   programs are built (6.6, 5.36). Our own smaller model, loaded in parts, is the answer to test.
7. Treat iPhone and in-app browsers as their own platform: "playsinline" and "muted" (5.3, 5.14),
   the shop's frame must allow the camera (5.21), apps' web views may refuse the camera or show
   black with no error, and shoppers do not find "Open in Safari" (5.9, 5.15, 5.16, 5.17),
   home-screen web apps lost the camera again and again (5.8), Android apps' web views
   can be far out of date (5.13), one tab has the
   camera at a time (5.19), the camera can black out (5.22, 5.25), memory limits are unknown
   (5.23, 5.26), and the 3D drawing can be taken away at any time (4.4, 5.12). Detect each case
   and offer a way out (open in the browser, or a photo mode) instead of a black screen.
8. Ask for the camera only after the shopper presses a button (5.30), and ask for a picture size
   the camera has, with a lower fallback; the report saw TryOnMe fail on its camera request
   (report 4.17), and Safari gives 640x480 unless asked (5.20); the free libraries leave the
   picture size to the developer (5.1).
9. Plan for heat and battery: tracking plus drawing keeps the graphics chip full (6.1), phones
   slow down when hot (6.8, 6.12), iPhone Low Power Mode caps drawing at 30 a second (6.5),
   Chrome's Energy Saver too (6.7), and the model on the graphics chip fights the drawing (5.35).
   Run the model on fewer pictures than are drawn, keep it off the page's main thread (which
   needed patches in Google's library, 6.3, and special site headers for several cores, report
   11.6), and measure over minutes, not seconds.
10. Build our own test lab, because there is no shared test (7.1, 2.7, 7.7) and phone bugs
    stay open when makers lack the phone (7.2, 5.6): a set of real phones including the newest
    Snapdragon and old iPhones, the browser's fake camera for automatic runs (7.5), and our own
    numbers for shaking, size, side-view hiding and camera-to-screen delay (7.6, 7.10, 7.9,
    6.9; the project's rig already measures some of these, report 8.23 to 8.38).

## Not found / not checked

- Stack Overflow could not be read: its robots.txt answered HTTP 418 and its pages showed a
  "Human verification" check (11:21); the web search tool also refuses that site. So no Stack
  Overflow question is quoted here (row in `docs/research/skipped-and-why.md`).
- Developer posts about glasses wearers, beards, side views or low light in Google's tracker: not
  found by me. GitHub's search in MediaPipe's issues for "eyeglasses", "face beard" and "face
  landmarker profile side" gave one unrelated issue each; "face landmarks dark OR low light" gave
  17, mostly about hands and body, not opened. Papers on these are in 1.17 to 1.20.
- Thin frames flickering: only general three.js threads found (4.3), no post about glasses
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
