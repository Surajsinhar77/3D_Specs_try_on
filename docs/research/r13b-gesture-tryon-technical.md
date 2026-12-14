# r13b: Taking the glasses off and putting them on with the hand, live: is it technically possible?

Researcher r13b. Started 2026-12-11 11:24 (clock). Deadline 12:10.

The owner's idea (2026-12-11, 11:20): the shopper takes the virtual glasses off and puts them back
on with the hand, live, like in a shop, so that it feels real and fast.

This file answers only the technical part: can it run live and fast on ordinary devices, and what
are the hard technical problems. Research only: nothing was installed or run on this PC.

Words used once and explained here:
- "Hand tracking" or "hand landmarks": a program finds 21 points on each hand (wrist, finger
  joints, finger tips) in every camera picture.
- "Face landmarks" or "face mesh": a program finds several hundred points on the face in every
  camera picture; try-on puts the glasses on these points.
- "Occlusion": one thing in front of another, hiding it. Here: the hand in front of the face or in
  front of the glasses.
- "Segmentation": a program marks, for each pixel, whether it belongs to the hand (or the person).
- "Latency": the delay from the real movement to the movement on screen, in milliseconds (ms).
  1000 ms = 1 second.
- "fps" (frames per second): how many pictures a second are shown.

Labels: COMPANY (a maker's own words or numbers), PAPER (a published study), POST (a public post or
issue by a user), OUR ARITHMETIC (our sum from numbers given), JUDGEMENT (my reading, with the
statements it rests on).

## 1. Hand tracking and face tracking together, live, in a browser and on phones

**1.1** Google's free hand tracker (MediaPipe Hand Landmarker) finds 21 points on each hand in about
12 to 17 ms per picture on a 2021 Google Pixel 6 phone
- **Evidence:** "On-device benchmark · Pixel 6 / HandLandmarker (Full, FP16) / CPU 17.12ms GPU
  12.27ms"; "the average latency on Pixel 6 using CPU / GPU" for "the whole pipeline"
- **Source:** https://ai.google.dev/edge/mediapipe/solutions/vision/hand_landmarker (read
  2026-12-11 11:25; page "Last updated 2026-12-03"); copy
  `work/pages/ai.google.dev/mediapipe-hand-landmarker.txt`
- **Label:** COMPANY

**1.2** The hand tracker is cheap while it keeps the hand, and expensive when it loses it: the
slower "find the palm" step runs again only when tracking is lost
- **Evidence:** "Since running the palm detection model is time consuming, when in video or
  livestream running mode, Hand Landmarker uses the bounding box defined by the hand landmarks
  model in one frame to localize the region of hands for subsequent frames. Hand Landmarker only
  re-triggers the palm detection model if the hand landmarks model no longer identifies the
  presence of hands or fails to track the hands within the frame." Palm finding: "average
  precision of 95.7%"
- **Source:** same page and copy as 1.1; older Google doc
  https://chuoling.github.io/mediapipe/solutions/hands (a copy of Google's old MediaPipe docs,
  read 11:27; copy `work/pages/chuoling.github.io/mediapipe-legacy-hands-doc.txt`)
- **Label:** COMPANY (the second page is a mirror of Google's old docs, not Google's own site)

**1.3** Google's ready-made gesture recognizer (hand points plus a gesture name such as "Thumb_Up")
takes about 17 to 21 ms per picture on a Pixel 6
- **Evidence:** "GestureRecognizer (FP16) CPU16.76ms GPU20.87ms" (Pixel 6, whole pipeline)
- **Source:** https://ai.google.dev/edge/mediapipe/solutions/vision/gesture_recognizer (read
  11:25); copy `work/pages/ai.google.dev/mediapipe-gesture-recognizer.txt`
- **Label:** COMPANY

**1.4** Google's face tracker (Face Landmarker) is smaller and faster than the hand tracker: 478 face
points, a 3.76 MB file, Apache 2.0 licence (commercial use allowed)
- **Evidence:** "Predict 478 3D facial landmarks"; inputs "FaceDetector: 128 x 128 /
  FaceLandmarker-V2: 256 x 256", "float 16". Earlier project reading: face finding 2.94 ms on a
  Pixel 6 CPU; face points 2.5 ms (iPhone XS) and 7.4 ms (Pixel 3) in Google's paper; bundle
  3.76 MB, "License: apache-2.0" (second-hand, Hugging Face summary). Today's Google page shows no
  time for the whole face task (not found by me)
- **Source:** https://ai.google.dev/edge/mediapipe/solutions/vision/face_landmarker (read 11:25;
  copy `work/pages/ai.google.dev/mediapipe-face-landmarker.txt`);
  `docs/research/r4-how-to-build-technical-options.md` lines 22, 67 and 68
- **Label:** COMPANY and PAPER (via r4)

**1.5** Google's combined tracker (MediaPipe Holistic: body, face and both hands in one pipeline) ran
at only 15 to 20 pictures a second on mid-range devices of 2017 to 2018, by Google's own 2020
numbers
- **Evidence:** "Google Pixel 2 XL 18 / Samsung S9+ 20 / 15-inch MacBook Pro 2017 15. Performance
  on various mid-tier devices, measured in frames per second (FPS) using TFLite GPU." "MediaPipe
  Holistic requires coordination between up to 8 models per frame"; "runs in near real-time
  performance even on mid-tier devices and in the browser". Today's version: "553 human body
  landmarks in real time"; it can also give a body cut-out mask ("segmentation masks (optional)")
- **Source:** https://research.google/blog/mediapipe-holistic-simultaneous-face-hand-and-pose-prediction-on-device/
  (December 2020; read 11:26; copy `work/pages/research.google/google-blog-mediapipe-holistic.txt`);
  https://ai.google.dev/edge/mediapipe/solutions/vision/holistic_landmarker (read 11:25; copy
  `work/pages/ai.google.dev/mediapipe-holistic-landmarker.txt`)
- **Label:** COMPANY

**1.6** Running face and hand trackers side by side costs roughly the sum of the two: on a Pixel 6,
about 15 to 25 ms per picture before any drawing
- **Evidence:** hand 12.27 ms (GPU) to 17.12 ms (CPU) (1.1) plus face points a few ms (1.4).
  At 30 pictures a second each picture has 33 ms; at 15 a second (what Fittingbox shows, docs/07
  row 8.25) it has 67 ms
- **Source:** 1.1, 1.4; `docs/07-LIVE-3D-GLASSES-TRY-ON-RESEARCH-REPORT.md` row 8.25
- **Label:** OUR ARITHMETIC (not measured; the two may share the GPU badly or well, not known)

**1.7** In a browser, the hand tracker's video call is synchronous (the page waits for it); the live
mode instead drops camera pictures when the tracker is busy, so results stay current but pictures
are skipped
- **Evidence:** "VIDEO Every frame · no drops Synchronous tracking across decoded video frames";
  "LIVE_STREAM Async · drops frames when busy ... Automatically drops incoming frames when busy so
  results stay current with low latency." A search summary of Google's older web guide also said
  the calls block the page's main thread and advised web workers; that sentence is not on the page
  as I saved it (11:39)
- **Source:** https://ai.google.dev/edge/mediapipe/solutions/vision/hand_landmarker/web_js (read
  11:39; copy `work/pages/ai.google.dev/mediapipe-hand-landmarker-web-guide.txt` lines 214, 294);
  https://developers.google.com/edge/mediapipe/solutions/vision/hand_landmarker/web_js (search
  summary 11:28; no copy)
- **Label:** COMPANY (the worker advice second-hand)

**1.8** Old browser versions of the same models: face mesh "~3MB of weights", hand "~12MB weights"
(2020)
- **Evidence:** "Facemesh is a lightweight package containing only ~3MB of weights"; "Handpose is a
  relatively lightweight package consisting of ~12MB weights". Their speed tables are pictures and
  were not read
- **Source:** https://blog.tensorflow.org/2020/03/face-and-hand-tracking-in-browser-with-mediapipe-and-tensorflowjs.html
  (read 11:27; copy `work/pages/blog.tensorflow.org/tfjs-blog-face-hand-browser-2020.txt`)
- **Label:** COMPANY

**1.9** Plain answer to question 1: yes, face plus hand tracking runs live on a good phone; on a cheap
phone or an old laptop in a browser, nobody has published a number that I found, and Google's own
combined tracker was only 15 to 20 a second on mid-range devices of its day
- **Hard part:** the budget. Hand tracking alone costs more than face tracking. On a cheap device
  the two together may push the picture rate down to Fittingbox's 15 a second or below. A way out
  (judgement): run the hand tracker only when a hand comes near the face, or at a lower rate, and
  run the face tracker every picture
- **Label:** JUDGEMENT (rests on 1.1 to 1.6)

## 2. The hand covering the face: what face trackers do

Why it matters: to take glasses off, the hand goes to the temple, the nose bridge or the frame
front, which is exactly where the face tracker reads the eyes and nose, and exactly where our
glasses are drawn.

**2.1** Google states its face tracker is not made for faces less than half visible
- **Evidence:** Out-of-scope list, summarised from Google's model cards: "Human life-critical
  decisions, crowd counting, or faces > 80° rotated / < 50% visible." Its accuracy figure (error
  2.62% of the eye-to-eye distance while tracking) was measured on 1,700 selfie pictures, not on
  faces covered by a hand
- **Source:** https://huggingface.co/litert-community/MediaPipe-FaceLandmarker (read 2026-12-10
  23:49 by r4; copy `work/pages/huggingface.co/r4-hf-litert-facelandmarker.txt` lines 257 to 268)
- **Label:** COMPANY (second-hand: a Hugging Face page summarising Google's model-card PDFs; who
  runs that page was not checked)

**2.2** Google's face tracker has a "face presence" score: when it drops below a set level the
tracker gives up tracking and searches for the face again from scratch
- **Evidence:** "minFacePresenceConfidence: The minimum confidence score for face presence in
  landmark detection"; "minTrackingConfidence: The minimum confidence score for face tracking to be
  considered successful." The hand tracker documents the same pattern in words: "a score lower
  than this threshold re-triggers palm detection"
- **Source:** https://ai.google.dev/edge/mediapipe/solutions/vision/face_landmarker (copy
  `work/pages/ai.google.dev/mediapipe-face-landmarker.txt` lines 633 to 639); hand page as 1.1
- **Label:** COMPANY. What the face score does when a real hand covers one eye was not found
  published (not found by me); it must be measured

**2.3** Researchers name the hand over the face as one of the main causes of face analysis errors, and
say there was little data of it
- **Evidence:** Hand2Face (2017): "the performance of existing approaches is challenged by facial
  occlusions"; "One of the reasons that this problem has not gained attention is the lack of
  naturalistic occluded faces that contain hand over face occlusions". Cambridge, ICMI 2014 (search
  summary, not opened by me): "one of the main factors that limit the accuracy of facial analysis
  systems is hand occlusion", and the hand is hard to separate because face and hand "have similar
  colour and texture"
- **Source:** https://arxiv.org/abs/1708.00370 (read 11:28; copy
  `work/pages/arxiv.org/arxiv-hand2face-1708.00370.txt`);
  https://www.cl.cam.ac.uk/~pr10/publications/icmi14.pdf (search result only, no copy)
- **Label:** PAPER

**2.4** Tracking a hand touching a face in 3D from one ordinary camera was called unaddressed until
2023, and the first method for it is a research method, not a live one
- **Evidence:** Decaf (SIGGRAPH Asia 2023): "Existing methods for 3D tracking from monocular RGB
  videos predominantly consider articulated and rigid objects"; tracking hand and face separately
  "would suffer from multiple artefacts ... such as depth ambiguity, unnatural intra-object
  collisions"; "this paper introduces the first method that ... allows tracking human hands
  interacting with human faces in 3D from single monocular RGB videos"
- **Source:** https://arxiv.org/abs/2309.16670 (read 11:28; copy
  `work/pages/arxiv.org/arxiv-decaf-2309.16670.txt`)
- **Label:** PAPER. Its speed on a phone was not read (not checked)

**2.5** A face-effects seller claims its tracker keeps working with 70% of the face covered
- **Evidence:** "The patented Banuba's AI Face Detection technology ensures accuracy in low light,
  with 70% facial occlusion, and from 7 meters away in real-time use across mobile, web, and
  desktop"
- **Source:** https://www.banuba.com/faq/best-sdk-for-face-tracking-accuracy (read 11:28; copy
  `work/pages/www.banuba.com/banuba-faq-face-tracking-accuracy.txt`)
- **Label:** COMPANY claim; no outside test found by me

**2.6** Plain answer to question 2: a hand in front of the face is a known weak point. With Google's
free tracker, more than half the face covered is outside what it is made for; the glasses would
then jump or vanish exactly when the shopper is taking them off
- **Hard part:** the glasses must stay steady while the hand covers one eye or the nose. A way out
  (judgement): while the hand is near the face, stop trusting new face points and hold the head
  pose from the last good pictures (the head barely moves in that second), and let the hand
  tracker, not the face tracker, carry the glasses once they are "in the hand". Fittingbox already
  loses the glasses for about 3 s on a fast head shake (docs/07 row 4.15), so recovery speed
  matters
- **Label:** JUDGEMENT (rests on 2.1 to 2.5 and docs/07 row 4.15)

## 3. Drawing the hand correctly in front of or behind the virtual frame

What is needed: when fingers hold the arm of the frame, some fingers are in front of the arm and
some behind it. The picture must hide the part of the frame that is behind a finger, pixel by
pixel, every picture. Two ways exist: a hand cut-out (segmentation) laid over the glasses, or a 3D
hand shape built from the hand points and drawn as an invisible "occluder" (a hidden shape that
only hides what is behind it).

**3.1** Snap's own eyewear try-on template already has a "Hand Occluder" that hides the glasses where
the hand is in front of them
- **Evidence:** "Hand Occluder: Use hand segmentation to occlude the glasses when hands are in
  front of the glasses, to increase the realism of the experience." Snap's hand cut-out guide:
  "you can use an occluder in 3D space so you can have an object to move around a hand and as soon
  as it goes behind the hand it will get occluded"
- **Source:** https://developers.snap.com/lens-studio/features/try-on/eyewear-try-on (read
  2026-12-10 23:45 by an earlier agent; copy
  `work/pages/developers.snap.com/snap-eyewear-try-on-template.txt` line 122);
  https://developers.snap.com/lens-studio/features/ar-tracking/hand/hand-tracking-templates/hand-segmentation
  (read 11:30; copy `work/pages/developers.snap.com/r13b-snap-hand-segmentation.txt` lines 91 to 125)
- **Label:** COMPANY. Whether it holds up when fingers grip the arm (some fingers in front, some
  behind) is not stated, and no speed is given (not found by me)

**3.2** Snap warns that hand tracking makes things slower in its web and app kit, worst on Windows PCs
and phones
- **Evidence:** "Resource-intensive features, such as 3D Body and Hand Tracking, and SnapML-powered
  Lenses, may cause lower framerates, especially on Windows devices and mobile platforms."
- **Source:** https://developers.snap.com/camera-kit/integrate-sdk/web/guides/web-considerations
  (read 2026-12-11 02:40 by an earlier agent; copy
  `work/pages/developers.snap.com/r7-snap-camerakit-web-considerations.txt` line 68)
- **Label:** COMPANY

**3.3** Google offers no hand-only cut-out model; its cut-out that includes a "body skin" class (which
covers hands) takes 71 ms on a Pixel 6 GPU and 218 ms on its CPU, too slow for every picture
- **Evidence:** classes "0 background, 1 hair, 2 body-skin, 3 face-skin, 4 clothes, 5 others
  (accessories)"; "SelfieMulticlass (256 x 256) Pixel 6 217.76ms 71.24ms"; whole-person cut-out
  "SelfieSegmenter (square) Pixel 6 33.46ms 35.15ms"
- **Source:** https://ai.google.dev/edge/mediapipe/solutions/vision/image_segmenter (read
  2026-12-11 00:09 by an earlier checker; copy `work/pages/ai.google.dev/check-r4-mp-image-segmenter.txt`
  lines 846 to 902)
- **Label:** COMPANY; "too slow for every picture" is OUR ARITHMETIC (71 ms is more than twice the
  33 ms a picture has at 30 a second)

**3.4** A small cut-out network for finger-sized things can run live on a tablet: nail polish try-on,
94.5% overlap score at 29.8 ms a picture on an iPad Pro, also in web apps
- **Evidence:** "semantic segmentation of small objects that enables nail polish try-on AR
  applications to run client-side in realtime in native and web mobile applications ... achieving
  94.5 mIoU at 29.8ms runtime in native applications on an iPad Pro"
- **Source:** https://arxiv.org/abs/1906.02222 (ModiFace, 2019; read 11:30; copy
  `work/pages/arxiv.org/arxiv-nail-polish-tryon-1906.02222.txt`)
- **Label:** PAPER. An iPad Pro is not a cheap device; speed on a cheap phone not given

**3.5** A 2023 paper makes a hand cut-out from Google's 21 hand points alone (no extra network) so that
it runs on phones without a graphics chip, and used it to hide virtual objects behind the hand
- **Evidence:** search summary of the paper: hand masks from MediaPipe's landmarks with
  "morphological and logical operations"; runs on "non-accelerated mobile and monocular hardware";
  an AR occlusion demo. The paper itself was blocked to my reader (Springer "Client Challenge";
  the university copy behind a bot wall), so its numbers were not read
- **Source:** https://link.springer.com/article/10.1007/s10055-023-00858-0 (Virtual Reality
  journal, 2023; search result 11:30; no copy, blocked)
- **Label:** PAPER (second-hand through the search summary)

**3.6** The hand points carry a rough depth for each finger joint, which is what is needed to decide
"finger in front of the arm" or "finger behind the arm"
- **Evidence:** Google: 21 "3D landmarks", "the brighter ones denoting landmarks closer to the
  camera"; the task also gives "world coordinates" (hand points in metres)
- **Source:** 1.1 and 1.2 copies (`mediapipe-hand-landmarker.txt`, `mediapipe-legacy-hands-doc.txt`)
- **Label:** COMPANY. How accurate that depth is for one finger against a 2 mm thick frame arm was
  not found published (not found by me)

**3.7** Plain answer to question 3: hiding glasses behind a hand is already shipped by Snap, so the
basic thing is possible; doing it pixel-exact while fingers wrap around a thin frame arm, live on
a cheap device, has no published proof that I found
- **Hard part:** the finger and the frame arm are both a few millimetres thick and touch each other;
  a wrong depth order by one finger is seen at once. The cheapest route (judgement): build a 3D hand
  from the 21 points (each finger as a tube) and draw it as an invisible occluder, so no extra
  network runs; use a cut-out network only to clean the edges, and only near the hand
- **Label:** JUDGEMENT (rests on 3.1 to 3.6)

## 4. Recognising "take off" and "put on"

What is needed: the program must tell a real "take the glasses off" (fingers close on the frame
near the temple or the bridge, then the hand moves away from the face) from all the other times a
hand comes near the face (scratching the nose, pushing hair back, resting the chin). And it must
tell "put on" (a hand holding glasses comes back to the face).

**4.1** Google's ready gesture list has no "grasp", "pinch" or "take off" gesture: only seven fixed
hand shapes; new gestures need our own training
- **Evidence:** built-in gestures: "None", "Closed_Fist", "Open_Palm", "Pointing_Up",
  "Thumb_Down", "Thumb_Up", "Victory", "ILoveYou"; options for "a custom gesture classifier head"
- **Source:** gesture recognizer page as 1.3 (copy lines 632 to 641 and 950 to 972)
- **Label:** COMPANY

**4.2** Published webcam gesture accuracies from Google's hand points are in the high 80s to high 90s
per cent, on fixed hand shapes, not on movements like "take off"
- **Evidence:** (search summaries, papers not opened by me) a Stanford course report: 83.7% on its
  own five gestures, 97.5% after fine-tuning; a Chalmers thesis: 93.1% static and 88.1% moving
  gestures; a clinical paper found MediaPipe hand detection at 57.6% on its own clinical pictures
- **Source:** https://cs231n.stanford.edu/papers/text_file_841435106-231n%20Final%20Report.pdf;
  https://odr.chalmers.se/server/api/core/bitstreams/fb879cbd-06ac-4daf-96ef-88a59b90aa48/content;
  https://arxiv.org/pdf/2407.14903 (all search results 11:31; no copies)
- **Label:** PAPER (second-hand through the search summary; small, own datasets; not comparable)

**4.3** A false trigger rate for "take off" or for a pinch on a webcam was not found published; the
research field calls the problem "background activity" (normal movement read as a command), the
"Midas touch" problem
- **Evidence:** "In real settings, natural body movements can be erroneously recognized by
  whole-body input systems as explicit input actions. We call body activity not intended as input
  actions 'background activity.'" The paper's answer is to redesign the gestures so that they
  conflict less with normal movement
- **Source:** https://arxiv.org/abs/1509.06109 (read 11:31; copy
  `work/pages/arxiv.org/arxiv-background-activity-gesture-conflicts-1509.06109.txt`)
- **Label:** PAPER (Kinect cameras in a living room, not a webcam try-on)

**4.4** People touch their own face often: about 23 times an hour in one observed group, so a hand
near the face is not by itself a "take off"
- **Evidence:** (search summary) Kwok, Gralton and McLaws 2015, American Journal of Infection
  Control: 26 medical students on video touched their face on average 23 times per hour; 44% of
  touches were the mouth, nose or eyes
- **Source:** https://pubmed.ncbi.nlm.nih.gov/25637115/ (PubMed and PubMed Central refused my
  reader: cookie page and reCAPTCHA; search result 11:32; no copy)
- **Label:** PAPER (second-hand through the search summary; one small group)

**4.5** The largest public hand-gesture picture set has 554,800 pictures from 37,583 people, which is
the kind of data a gesture model is trained on; it has no "take glasses off" class
- **Evidence:** "HaGRID contains 554,800 images ... recorded by 37,583 subjects ... with
  subject-to-camera distances from 0.5 to 4 meters"; 18 gestures for controlling devices
- **Source:** https://arxiv.org/abs/2206.08219 (read 11:31; copy
  `work/pages/arxiv.org/arxiv-hagrid-2206.08219.txt`)
- **Label:** PAPER. "No take-off class" is from its stated purpose (device control gestures); I did
  not read its class list

**4.6** Plain answer to question 4: the take-off is not a symbolic sign but a real movement, and
nobody has published how often a webcam system mistakes it or misses it. It can be built from
rules on the hand points (judgement): (a) fingertips within a few centimetres of where our virtual
frame's arm or bridge is drawn, (b) thumb and fingers close together (a pinch or grip), (c) then
the hand moves away from the face by more than a set distance. Each rule is cheap. "Put on" is the
same in reverse, and is easier because the glasses are already "in the hand"
- **Hard part:** false triggers from normal face touching (4.4), and missed grips when the fingers
  are hidden behind the hand or by the head turn (the hand tracker's view of the fingers is worst
  exactly when the hand is side-on at the temple). The thresholds must be measured on recorded
  videos of real people, with the pass limit written before the run
- **Label:** JUDGEMENT (rests on 4.1 to 4.5)

## 5. How fast it must be to feel real

**5.1** The closest study to a try-on mirror: people moving in front of a virtual mirror image of
themselves did worse, and judged movement and image as "not at the same time", once the delay was
above 75 ms; the feeling "this is my body and I am moving it" dropped above 125 ms
- **Evidence:** (search summary of the paper; my saved PDF copy came out damaged and was deleted)
  Waltemate and others, VRST 2016: mirror image delays from 45 to 350 ms; "motor performance and
  simultaneity perception are affected by latencies above 75 ms"; sense of agency and body
  ownership "only decline at a latency higher than 125 ms, and deteriorate for a latency greater
  than 300 ms"
- **Source:** https://cg.cs.tu-dortmund.de/publications/2016-latency.pdf (search result 11:34; no
  usable copy); record https://pub.uni-bielefeld.de/record/2905752 (bot wall)
- **Label:** PAPER (second-hand through the search summary; done in a room-sized projection system,
  a "CAVE", not on a laptop screen)

**5.2** When a finger drags something directly on a touch screen, people notice delays of a few
milliseconds; this is the bar for "touching" a thing, far below what any camera system reaches
- **Evidence:** (search summaries; papers not opened) Ng and others, UIST 2012: dragging delay
  noticed "as low as 6 ms" (another citation of the same group: 2.38 ms); Jota and others, CHI 2013:
  performance is hurt more by delay when targets are small or far; commercial devices then had "up
  to 125ms"
- **Source:** https://dgp.toronto.edu/?p=697 and https://unpaywall.org/10.1145%2F2470654.2481317
  (search results 11:34; no copies)
- **Label:** PAPER (second-hand). A touch screen is a different case: there the finger and the
  object are in the same place, so even 6 ms shows. In a mirror try-on, the hand on screen is
  itself a delayed picture (see 5.5)

**5.3** Headsets today have 12 to 60 ms from movement to screen, and in a 2026 study people preferred
2 or 14 ms over 23 or 29 ms when catching a ball
- **Evidence:** "In modern devices this latency is usually in the range of 12-60 milliseconds";
  "Across two user studies and 57 participants we find that 2 and 14.3 millisecond latencies are
  preferred over 23 and 29 milliseconds when attempting to catch a ball"
- **Source:** https://arxiv.org/abs/2603.15796 (Penner and others, submitted 16 March 2026; read
  11:35; copy `work/pages/arxiv.org/arxiv-penner-latency-catch-ball-2603.15796.txt`)
- **Label:** PAPER (headset with a see-through camera, not a phone or laptop mirror)

**5.4** What a good try-on does today: Fittingbox, camera to glasses on screen about 100 to 110 ms,
15 pictures a second; this is already above the 75 ms line of 5.1 before the webcam's and
screen's own delays are added
- **Evidence:** docs/07 row 8.25: "15 pictures a second (every second camera frame); picture delay
  2.2 to 2.4 frames (72 to 81 ms); glasses lag 0 frames. Camera to glasses on screen: about 0.10 to
  0.11 s (a real webcam's own delay and the screen's are not included)"
- **Source:** `docs/07-LIVE-3D-GLASSES-TRY-ON-RESEARCH-REPORT.md` row 8.25 (our own measurement)
- **Label:** OUR ARITHMETIC (comparing our measured 100 to 110 ms with 5.1's 75 ms)

**5.5** In a try-on mirror, two delays matter and they are different: (a) real hand to hand on
screen (the whole mirror delay, felt as "sluggish"); (b) hand on screen to glasses on screen (felt
as "the glasses slip out of my fingers"). Fittingbox keeps (b) at zero by holding the picture back
until the glasses are drawn (row 8.25: "glasses lag 0 frames"). For the gesture, (b) must also be
zero, or the fingers and the frame visibly separate
- **Evidence:** 5.1, 5.4. The catch: the hand tracker is slower than the face tracker (1.1 against
  1.4), so holding the whole picture back until the hand is tracked makes (a) longer for everyone;
  not holding it back makes (b) non-zero
- **Label:** JUDGEMENT (rests on 1.1, 1.4, 5.1, 5.4)

**5.6** The picture rate matters as much as the delay during a fast hand movement: at 15 pictures a
second, a hand moving 0.5 m a second jumps about 3.3 cm between pictures; at 30 a second, 1.7 cm
- **Evidence:** 0.5 / 15 = 0.033 m; 0.5 / 30 = 0.017 m. The 0.5 m a second hand speed is an assumed
  example, not measured
- **Label:** OUR ARITHMETIC

**5.7** Plain answer to question 5: no one has published a threshold for "taking glasses off in a
screen mirror". The nearest numbers say: under about 75 ms from real movement to screen to feel
"at the same time" (5.1), and zero delay between the hand picture and the glasses. Today's best
measured try-on is at about 100 to 110 ms plus the webcam (5.4). So the target (judgement): 30
pictures a second, under 75 ms movement to screen on a mid-range phone, 0 frames between hand
and glasses. That must be measured on our rig, not assumed
- **Label:** JUDGEMENT (rests on 5.1 to 5.6)

## 6. Real glasses: a wearer takes off their own glasses with the hand

**6.1** If the shopper takes their real glasses off with their own hand, nothing has to be erased
from the picture after that moment: the camera shows the real glasses leaving in the real hand.
What the program needs is to know when real glasses are on the face and when they are off
- **Evidence:** this follows from the scene itself; compare the hard case, removing glasses that
  stay on the face (6.3, 6.4)
- **Label:** JUDGEMENT

**6.2** Telling "glasses on" from "glasses off" is a solved, cheap task in research: small networks of
the MobileNet kind run on a Raspberry Pi 5 for real-time eyeglasses detection
- **Evidence:** "The optimized models were deployed and benchmarked on Raspberry Pi 5 and NVIDIA
  Jetson Orin Nano platforms"; "MobileNet architectures achieved the most favorable balance
  between inference speed and accuracy, demonstrating their suitability for real-time eyeglasses
  detection in resource-constrained environments"; trained on the FFHQ face set; the paper names
  "virtual try-ons" as a use. Its milliseconds were not read by me
- **Source:** https://www.mdpi.com/2079-9292/14/14/2796 (Electronics, 2025; read 11:36; copy
  `work/pages/www.mdpi.com/mdpi-2025-eyeglasses-detection-edge.txt`)
- **Label:** PAPER

**6.3** Erasing glasses that are still on the face, live, is shipped by Snap and Fittingbox but each
maker names cases where it fails
- **Evidence:** Snap: "Glasses Removal: This is a machine learning component that detects glasses
  in the frame and will produce a new image without them. This runs automatically, and currently
  will target regular glasses (not shaded)." Fittingbox: fails "especially rimless frames" or when
  "not facing the camera directly". Perfect Corp on its old method: "a faint outline of the old
  frame, smudged skin, or a distorted eye area" (docs/07 row 4.14)
- **Source:** Snap copy `work/pages/developers.snap.com/snap-eyewear-try-on-template.txt` line 104
  (page as 3.1); Fittingbox
  https://fittingbox.com/en/resources/help-center/faq-why-isnt-frame-removal-applied (copy
  `work/pages/fittingbox.com/check-fb-help-faq-why-isnt-frame-removal-applied.txt` line 25);
  docs/07 row 4.14
- **Label:** COMPANY

**6.4** In our own test, Fittingbox's glasses-removal step inside Specsavers broke the face for
several seconds in back light (smeared double copy of the face)
- **Evidence:** docs/07 row 4.19: "the face showed as a smeared double copy with the glasses on the
  nose and mouth for several seconds; about 27 s from 'Let's go!' to glasses on the eyes" (one run)
- **Source:** `docs/07-LIVE-3D-GLASSES-TRY-ON-RESEARCH-REPORT.md` row 4.19
- **Label:** SEEN in our test (one run, back light only)

**6.5** The newest research removal for video (2026) reaches 27.68 pictures a second, but it is built
on a large image network, and the hardware behind that speed was not stated in the parts I read
- **Evidence:** "maintaining inference speed of 27.68 FPS" on 12,163 FFHQ face pictures; it uses
  "The pre-trained DINOv2" (a large image network); it lowers its lens simulation "for extreme head
  poses ... approaching a profile view"
- **Source:** https://arxiv.org/html/2608.20212 (read by earlier agents 2026-12-10 23:59 and
  2026-12-11 00:17; copy
  `work/pages/arxiv.org/check-r4-arxiv-glasses-removal-video.txt` lines 95, 171, 242)
- **Label:** PAPER. "Not on a cheap phone" is my JUDGEMENT from the large network; not proven

**6.6** Plain answer to question 6: the gesture idea makes the wearer's case easier, not harder (my
judgement): the shopper takes their own glasses off by hand, a cheap "glasses on or off" check sees
it (6.2), and only then are virtual glasses offered. Live erasing (6.3 to 6.5) is then needed only
for "try over my own glasses", which docs/07 row 10.7 already ranks as the riskier path
- **Hard part:** (a) while the real glasses are in the hand near the face, the hand tracker, the face
  tracker and the glasses check all see a confusing scene (a hand holding a frame against a face);
  (b) for a short time the face has neither real nor virtual glasses, and a short-sighted shopper
  may not see the screen well (a user question, left to the other researchers; not checked by me)
- **Label:** JUDGEMENT (rests on 6.1 to 6.5 and docs/07 row 10.7)

## Answer in short

Possible or not: possible to build, by my judgement, but not proven on cheap devices. Every single
part exists somewhere: Google's free face and hand trackers run live on a good phone (1.1, 1.4);
Snap's eyewear template already hides glasses behind a hand and erases real glasses live (3.1,
6.3); a "glasses on or off" check is cheap (6.2). What I did not find anywhere is all of it
together (fingers gripping the frame, glasses following the hand off the face and back on), live,
with published speed on an ordinary laptop or cheap phone. Whether any company sells it is r13a's
part.

At what speed: face plus hand tracking is about 15 to 25 ms a picture on a 2021 Pixel 6 (our
arithmetic, 1.6), which fits 30 pictures a second on such a phone. Google's own all-in-one tracker
ran at 15 to 20 a second on mid-range devices of 2017 to 2018 (1.5). On cheap phones and old
laptops in a browser: no published number found. To feel real, the nearest study says under about
75 ms from movement to screen (5.1), with zero delay between the hand and the glasses in the
picture (5.5). Fittingbox today: about 100 to 110 ms plus the webcam, at 15 pictures a second (5.4).

The 3 hardest problems:
1. Keeping the glasses steady while the hand covers the face. The hand sits exactly where the face
   tracker reads the eyes and nose; Google's tracker is not made for faces under half visible (2.1);
   research calls hand-on-face tracking from one camera nearly unaddressed until 2023 (2.4)
2. Fingers in front of and behind a 2 mm frame arm, right in every picture, cheaply. Snap does a
   hand cut-out over glasses (3.1), but Google's cut-out with hands is 71 to 218 ms on a Pixel 6
   (3.3), and no published proof covers fingers gripping a thin arm (3.7)
3. Speed and sync on cheap devices: the hand tracker costs more than the face tracker (1.1, 1.4);
   holding the picture back until the hand is tracked slows the whole mirror past 75 ms, and not
   holding it back lets the glasses slip out of the fingers on screen (5.5)

Next after those three: telling a real "take off" from the about 23 face touches an hour people
make anyway (4.4); no false-trigger rate is published (4.3).

## Not found / not checked

- A published speed for face and hand tracking together in a browser on a cheap phone or an old
  laptop: not found by me
- What Google's face tracker does, in numbers (jump size, time lost), when a real hand covers one
  eye or the nose: not found published; only the "< 50% visible" out-of-scope line (2.1)
- The speed and quality of Snap's Hand Occluder, and whether it works with fingers gripping the arm:
  not stated on its pages
- A false-trigger or missed-gesture rate for any "take off" or pinch gesture on a webcam: not found
- How exact the hand tracker's per-finger depth is, against a frame arm about 2 mm thick: not found
- Papers whose numbers are second-hand here because my reader was blocked or the copy was damaged:
  Waltemate 2016 (PDF copy damaged, record page bot wall), Ng 2012 and Jota 2013 (not opened),
  Kwok 2015 (PubMed cookie page, PubMed Central reCAPTCHA), the 2023 hand-mask paper (Springer
  "Client Challenge", university copy bot wall), Cambridge ICMI 2014 and the gesture-accuracy
  reports in 4.2 (search results only). Rows added to `docs/research/skipped-and-why.md`
- The hardware behind the 27.68 pictures a second glasses-removal paper (6.5): not in the parts read
- A webcam's own delay and the screen's delay: not part of any number here
- Nothing was run on this PC; every speed here is someone else's number on someone else's device
- Whether a short-sighted shopper can see the screen after taking their glasses off: a user
  question, left to the other researchers, not checked by me

FINISHED 11:38 (clock, after the last check), file closed.

