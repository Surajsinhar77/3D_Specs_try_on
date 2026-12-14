# r12b part: GitHub issues and developer forums (written by r12b itself)

## Forums (three.js forum, Babylon.js forum)

**1.f1** Called on every camera picture, the free face/body models shake (jitter), and the calls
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

**2.f1** Getting the glasses to the right size on the face is a question developers ask and do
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

**3.f1** The invisible "occluder" head that hides the arms behind the head hides other things too,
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

**4.f1** Semi-transparent frames (clear or tinted acetate) draw wrongly: seen from the side, the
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

**4.f2** See-through lenses made with three.js's glass setting hide what is behind them when the
glasses model mixes several materials
- **Evidence:** three.js forum (2023-01-20), a developer making tinted lenses with the
  "transmission" setting (light passing through the material): a single object showed what is
  behind it, but "when I put together a model, using different materials, (glasses in this case),
  I can not see the objects behind the thin glasses anymore". A three.js maintainer: "transmission
  only shows opaque surfaces behind it. Transmissive and transparent surfaces are not visible
  behind a transmissive surface." Another developer: "it's not possible", and points to a separate
  community-made glass material that "sees" all, "but the code that makes it support that ...
  can't be a self contained single class no more". (The same developer later filed the MediaPipe
  head-position issue in 2.f2, so he was building a face try-on; JUDGEMENT from the name)
- **Source:** https://discourse.threejs.org/t/objects-with-transmission-not-showing-objects-behind/47113
  (read as /raw/47113, 2026-12-11 11:26; saved `work/pages/discourse.threejs.org/threejs-forum-47113-transmission-raw.txt`)
- **Label:** POST

**4.f3** Thin objects and thin bright reflections (like thin metal frames and their highlights)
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

**5.f12** The free libraries open the camera at a low picture size by default; asking for more is
left to the developer, and asking too much fails on some cameras
- **Evidence:** WebAR.rocks.face #33 (2022-09-26), "how to override default video resolution"; the
  maintainer: in the glasses demo add "videoSettings: { idealWidth: 1280, idealHeight: 720 }". The
  Jeeliz glasses widget has an issue titled "Video resolution/quality is lower than the camera
  capability" (#14, 2019; title only, the page could not be opened). The project saw the other
  side: TryOnMe refused a camera that did not give its asked size (report 4.17); Safari gives
  640x480 unless asked (5.d7) (JUDGEMENT linking them)
- **Source:** https://github.com/WebAR-rocks/WebAR.rocks.face/issues/33 (`gh-webarrocks-face-33.txt`);
  list `gh-jeeliz-vto-issues-all-p2.txt`
- **Label:** POST

**5.f1** With Google's free face tracker, about 15.5 MB must download before the first face is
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

**5.f2** On iPhone the camera picture silently fails to reach the 3D drawing unless the video is
marked "playsinline" and "muted"; it looks like a bug in the face library
- **Evidence:** Same post: "One iOS detail that costs an afternoon and looks like a library bug:
  the video element needs playsinline and muted, or Safari hijacks it into the fullscreen player
  and your canvas samples nothing." (Apple's own rule is in block 5.d1)
- **Source:** same thread, post #3 (2026-09-08)
- **Label:** POST

**5.f3** What developers say they still cannot judge before building: iPhone Safari reliability,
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

## GitHub issues (Google MediaPipe, Jeeliz, WebAR.rocks, other glasses try-on code)

How chosen: the full issue lists of the free glasses try-on projects (Jeeliz glasses widget, 48
issues; WebAR.rocks.face, 23; bensonruan/Virtual-Glasses-Try-on, 4; first page of Jeeliz
FaceFilter, 25 of 236), and Google MediaPipe issues found by GitHub's own search for "face
landmarker" with jitter, safari, ios web, memory, slow, gpu web, head pose, and "face mesh
glasses". 26 single issues were opened and read; 2 could not be opened (name lookup failed).
Lists saved as `work/pages/github.com/gh-*-issues-all*.txt` and `gh-mediapipe-q-*.txt`; single
issues as `work/pages/github.com/gh-<project>-<number>.txt`. All read 2026-12-11 11:18 to 11:22.

**1.f2** The free trackers shake, and smoothing is left to each developer, who must trade shaking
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

**1.f3** On iPhone and iPad, Google's own app library for face points gives no smoothing between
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

**1.f4** A face a little far from the camera (a shopper standing back, or a store screen) is not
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

**1.f6** When the shopper only moves the eyes, Google's face points and head position move too, so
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

**1.f5** The tracker's smoothing depends on the time stamp given with each picture; mistakes there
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

**2.f2** Google's ready-made head position for 3D objects is tilted when the face is not in the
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

**2.f4** Google's face tracker gives every face the same size; it cannot tell a small face near the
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

**2.f3** The free glasses widget could not measure the distance between the pupils
- **Evidence:** Jeeliz glasses widget #27 (2020-07-21): "is it possible to measure the distance
  between the pupils?" The maintainer's whole answer (2020-09-07): "nop"
- **Source:** https://github.com/jeeliz/jeelizGlassesVTOWidget/issues/27 (`gh-jeeliz-vto-27.txt`)
- **Label:** POST

**3.f2** Google's face points cover only the front of the face, so in a side view the glasses arms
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

**5.f4** Google's face tracker stopped working in iPhone browsers (Safari and Chrome, iOS 14 to 16,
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

**5.f5** On the newest Android flagship phones, Google's face tracker stops after the first few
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

**5.f6** The same face tracker can start 10 to 30 times slower in one browser than another, or not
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

**5.f7** On iPhone, the camera in a web page saved to the home screen (a "web app") and in other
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

**5.f11** Inside other apps on iPhone (a link opened from mail, chat or social apps), the camera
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

**5.f8** A web AR platform that many developers built on is being shut down: 8th Wall (Niantic)
- **Evidence:** Niantic: "we've made the difficult decision to wind down the 8th Wall service."
  "February 28, 2026: End of platform access ... developers will no longer be able to create an
  account, log in, edit or create projects, or export projects or assets." "After February 28,
  2027: 8th Wall hosting services will be decommissioned". (Meta's Spark AR effects ended in
  January 2025: report statement 4.3.) For us: depending on someone else's web AR engine is a risk
  to the product itself (JUDGEMENT)
- **Source:** https://info.nianticspatial.com/blog/next-chapter (2026-12-11 11:21; saved
  `work/pages/info.nianticspatial.com/niantic-8thwall-next-chapter.txt`)
- **Label:** COMPANY (the last sentence is JUDGEMENT)

**5.f9** Google's phone libraries for face points send usage data by default, with no setting to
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

**5.f10** On iPhones the browser took the 3D drawing away ("WebGL: context lost") from every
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
  (the WebGL rule itself is block 4.d1) (JUDGEMENT)
- **Source:** https://discourse.threejs.org/t/three-js-broken-on-ios-17-with-context-lost/58025,
  https://forum.babylonjs.com/t/webgl-context-lost-on-some-iphone-devices/52293,
  https://discourse.threejs.org/t/how-to-fix-context-lost-android-iphone-ios/56829 (read as /raw/,
  2026-12-11 11:26; saved `work/pages/discourse.threejs.org/threejs-forum-58025-ios17-context-lost-raw.txt`,
  `...-56829-context-lost-raw.txt`, `work/pages/forum.babylonjs.com/babylon-forum-52293-context-lost-iphone-raw.txt`)
- **Label:** POST (the last two sentences are JUDGEMENT)

**6.f2** Live face tracking plus 3D drawing keeps the graphics chip fully busy, even on a strong
desktop card
- **Evidence:** Jeeliz glasses widget #22 (2020-04-17), "100% GPU Usage on AMD Vega 64": with the
  plain demo "my GPU fan spins up ... it is being pushed to 100% usage for the duration of the
  demo." The maintainer: "it is normal, this library requires some computing power to detect your
  face and proceed to the rendering." On a phone this means heat and battery (JUDGEMENT; see 6.p4
  on phones slowing down when hot)
- **Source:** https://github.com/jeeliz/jeelizGlassesVTOWidget/issues/22 (`gh-jeeliz-vto-22.txt`)
- **Label:** POST

**6.f3** Google's newer face tracker felt slower than its old one in web pages, and the old one is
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

**6.f4** Running the tracker in a background thread (so the page stays smooth) did not load in the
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

**5.f13** Inside an Android app's web view, the tracker returned no faces in live mode until the
phone's web view was updated: old phones can carry old browser engines
- **Evidence:** MediaPipe #5618 (2024-09-10), Android 12, iQOO Neo 3, "Android System WebView
  91.0.4472.144": "FaceLandmarker and GestureRecognizer just give the result with no faces or
  gestures" in VIDEO mode, while IMAGE mode worked. The reporter the next day: "Problem resolved
  when I upgrade 'Android System WebView' to latest version '128.0.6613.127'." (91 is 37 versions
  behind 128, so the phone's web view was far out of date; its exact age was not checked by me;
  JUDGEMENT)
- **Source:** https://github.com/google-ai-edge/mediapipe/issues/5618 (`gh-mediapipe-5618.txt`, 11:31)
- **Label:** POST (the bracket is JUDGEMENT)

**7.f1** There is no shared test to compare web face trackers; the makers themselves say it is hard
- **Evidence:** WebAR.rocks.face #39 (2023-04-11), asked for benchmarks against MediaPipe. The
  maintainer: "AFAIK there is no performance benchmarks to compare different webar solutions ...
  The performance of the techs is highly platform dependant. Some are running more on the GPU,
  others on the CPU ... the GPU architecture changes a lot between GPU markers ... The landmarks are
  often not the same. There is often a trade-off between accuracy and performance."
- **Source:** https://github.com/WebAR-rocks/WebAR.rocks.face/issues/39 (`gh-webarrocks-face-39.txt`)
- **Label:** POST

**7.f2** Phone-specific bugs stay unfixed because the makers do not have the phone, or close the
issue when they cannot repeat it
- **Evidence:** Jeeliz FaceFilter #292 (2023-01-17), "Stretched face on Android Chrome" (not on
  iPhone). The maintainer: "I don't have an android phone to test ... You can also mail me a device
  with the issue." MediaPipe #4539 (iPhone crash, 5.f4) was closed by a bot after Google wrote "We
  are not able to reproduce the issue"; #5699 (6.f3) was also closed by a bot for no activity
- **Source:** https://github.com/jeeliz/jeelizFaceFilter/issues/292 (`gh-jeeliz-facefilter-292.txt`);
  MediaPipe #4539 and #5699 as above
- **Label:** POST

**7.f3** What keeps coming back in the free glasses try-on projects is adding frames and fitting the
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

**6.f1** A free-library try-on built by a developer was "a bit slow" for the client; wrappers make
it slower; on some phones reading the video element directly is much slower than copying it to a
canvas first
- **Evidence:** A wristwatch try-on maker (2026-03-30): "The speed isn't really satisfactory yet and
  my client still finds it a bit slow." And: "since TensorFlow also uses Mediapipe under the hood,
  it actually sits on top of Mediapipe, which makes it even slower. I even tried compiling ... into
  WebAssembly, but it still wasn't fast enough." Another developer (2026-04-01): "on some devices
  running the inference on the HTML video element was significantly slower than drawing the video
  feed on an HTML canvas and running the inference on the canvas."
- **Source:** https://discourse.threejs.org/t/can-threejs-mediapipe-be-any-faster/90680 (raw copy as in
  1.f1; posts #1, #5, #8)
- **Label:** POST
