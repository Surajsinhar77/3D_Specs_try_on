# Fit while the face moves: does anyone simulate glasses sliding, resting on the cheeks, lifting on a smile?

**Note:** this research was stopped at 10:56 by the lead's mistake (the owner had not said stop)
and resumed at the owner's word ("dont stop"). His focus, 10:53: "i just want to identify the
real pain while the development of this ... there are some challenges where people making time
to fix, so this thing i need to beforehand understand when i am going to design the system".

Researcher r11. Started 2026-12-11, 10:39 (clock). Deadline 11:30, moved to 11:45 by the lead.
Resumed 10:57 to add, for each question, what builders struggled with or spent time fixing
(statements marked "Development difficulty"), and one JUDGEMENT line for our design.

Question from the lead (`docs/research/r10-what-is-4d.md`, item 3a): real glasses slide down the
nose, rest on the cheeks and lift when the wearer smiles. Does any product or paper show that? Can
a normal camera measure the nose and cheeks well enough? Can our test head be made to smile and
talk? How common is the problem?

How to read this file: each statement is a block with the evidence (a quote or a number), the
source (link, time read, saved copy), and a label: COMPANY (a company about itself), PAPER,
PATENT, PRESS, POST (a shopper or forum post), JUDGEMENT (our own reasoning; it names the
statements it rests on). "Not found by me" means my searches did not find it, not that it does
not exist.

## 1. Does any product or paper show the frame sitting and moving on a face that moves?

Short answer: not found by me. What exists works on a STILL head: it finds where a frame comes to
rest (patents of Google, Bespoke/Topology, Amazon), or keeps the frame steady while the head
turns (Fittingbox). None that I found moves the frame on the face when the face smiles or talks,
and none shows the frame sliding down the nose over time.

**1.1** Google holds two patents in which a machine-learning model predicts where a wearable
device touches a 3D head, and one of the "simulation parameters" is how far the device may slip
along the nose
- **Evidence:** US 11600051 B2 abstract: "receiving a first three-dimensional model (3D) model of at
  least a body part of a person, receiving a second 3D model of a wearable device, and predicting,
  by at least one machine-learning (ML) model, a plurality of contact points". In the text: "the
  at least one simulation parameter may include at least one of skin elasticity, device slippage
  tolerance, tolerable contact pressure, or nose shape". "Device slippage tolerance ... represents
  a distance (e.g., allowable distance) the device can slip from the predicted contact points
  before the user is likely to push the wearable device back to its original placement." The
  sizing simulator rests the glasses on a still head: "tilt the smartglasses 496 to rest on the
  ears, bend the smartglasses 496 to clear the temples, move the smartglasses 496 to the nose, and
  recenter ... until convergence". Owner: Google LLC; inventors Idris Aleem, Cecilia Abadie; filed
  2021-04-23; "Active, expires 2041-04-23". The second patent, US 12718493 B2 (same title, Google
  LLC, "Active, expires 2041-08-21"), claims the same for "a wearable device comprising a
  head-mounted display" and a "display fit value". The words "smile" and "expression" do not
  appear in the saved text of US 11600051 (searched by me).
- **Source:** https://patents.google.com/patent/US11600051 and
  https://patents.google.com/patent/US12718493 (read 2026-12-11 10:41; saved
  `work/pages/patents.google.com/us11600051-contact-points.txt`, `us12718493-contact-points.txt`)
- **Label:** PATENT (written for smart glasses with a display; a still head, not a moving face)

**1.2** A second pair of Google patents sizes smart glasses from photos taken with the user's own
phone camera, then runs a "fit simulator"
- **Evidence:** US 12100243 B2 abstract: "capturing image data including a face of a user ... A
  three-dimensional head pose and gaze measurements may be extracted and a three-dimensional model
  may be developed from the captured image data. The system may detect display fit measurements
  and/or ophthalmic fit measurements". Owner Google LLC; inventors Idris Syed Aleem, Daniel David
  Albin Balzerson; status "Active". US 11704931 has the same title (seen in search results only).
- **Source:** https://patents.google.com/patent/US12100243 (read 10:41; saved
  `work/pages/patents.google.com/us12100243-fit-simulator.txt`)
- **Label:** PATENT (measurements for choosing a size; nothing about the face moving)

**1.3** The "Headset fit system" patent is Lenovo's, and it uses a motion sensor inside the
device, not a camera try-on
- **Evidence:** US 11762203 B2 abstract: "A headset can include a frame; a display assembly ... a
  motion sensor that generates motion data responsive to motion of the frame; and circuitry that
  generates a frame fit signal via the motion data." Current owner "Lenovo Switzerland
  International GmbH" (original "Lenovo Singapore Pte Ltd"); "Active, expires 2041-04-15".
- **Source:** https://patents.google.com/patent/US11762203 (read 10:41; saved
  `work/pages/patents.google.com/us11762203-headset-fit.txt`)
- **Label:** PATENT (hardware in the worn device; not usable for an online try-on)

**1.4** Bespoke Inc (the company that publishes Topology's face-scan app, 1.8) patented a physics
preview that checks whether a frame will stay on the nose: gravity against friction, solved until
the frame comes to rest
- **Evidence:** US 9703123 B2: "A common problem with eyewear fit is the nose and temple sizes
  being incorrect, resulting in eyewear that slips down the nose of the user. A physics-based
  preview method can simulate if eyewear will stay on the nose." Inputs include "Coefficient of
  friction of eyewear material" and "Coefficient of friction of skin, which is estimated as a
  general property for human skin". The computer "solves a system of mechanics equations
  representing the balance of forces between gravity acting on the mass of eyewear and the
  opposing frictional force of the eyewear nose pads ... and the eyewear temples ... iteratively
  solved until a steady state is reached". Current owner: Bespoke Inc.
- **Source:** https://patents.google.com/patent/US9703123 (read 10:42; saved
  `work/pages/patents.google.com/us9703123-topology-custom-eyewear.txt`)
- **Label:** PATENT. This is the closest thing found to "will this frame slide?", but it finds one
  resting place on a still face scan; skin friction is one general number, not the shopper's
  skin; and whether Topology's product shows it to shoppers was not found by me.

**1.5** Fittingbox's own real-time try-on patent does track face expressions, but to hold the
frame steadier, not to move it on the face
- **Evidence:** US 10042188 B2 (owner FITTINGBOX, priority 2016-02-23): "step 100 also comprises
  estimation of expression parameters of the user's face"; "Expressions add variability to the face
  model and factoring them out enables a more stable and accurate estimation of the face pose and
  morphology parameters, which in turn improves the stability and accuracy of the try-on."
  Glasses deformation: "global and local deformation parameters of the virtual glasses, and arms
  articulation".
- **Source:** https://patents.google.com/patent/US10042188 (read 10:42; saved
  `work/pages/patents.google.com/us10042188-realtime-physical-tryon.txt`)
- **Label:** PATENT

**1.6** Amazon holds a patent that places virtual glasses by moving them toward the face until
"colliders" touch, then fixes them there
- **Evidence:** US 11798248 B1: "positioning the model of eyewear onto the model of the user's face
  by reducing a distance between the model of eyewear and the model of the user's face until the
  first collider ... collides with the second collider ... and anchoring the model of eyewear to
  the model of the user's face." Owner: Amazon Technologies Inc.
- **Source:** https://patents.google.com/patent/US11798248 (read 10:42; saved
  `work/pages/patents.google.com/us11798248-fitting-virtual-eyewear.txt`)
- **Label:** PATENT (a fixed placement, no sliding)

**1.7** Fittingbox sells paid add-ons that it says position the arms better "when the face moves"
and keep the frame steadier in big head movements; these are its own claims
- **Evidence:** Fittingbox: "Premium Positioning: A more accurate positioning of the temples of the
  frame when the face moves." Premium Experience page: "Based on 3 additional face detections, our
  technology creates a precise morphological reconstruction of the user's face"; "+90%
  Improvement of the 3D reconstruction of the face for a better positioning of the glasses";
  "+50% of stability and accuracy during major head movements". Price: "Get pricing" (not public).
- **Source:** https://fittingbox.com/en/glasses-virtual-try-on/luna-virtual-try-on and
  https://fittingbox.com/en/glasses-virtual-try-on/advanced-website/premium-experience (read
  10:41; saved `work/pages/fittingbox.com/fittingbox-luna-premium-positioning.txt`,
  `fittingbox-premium-experience.txt`)
- **Label:** COMPANY. My reading (JUDGEMENT): the words are about the arms and the head turning,
  not about the frame sliding on the nose or lifting on a smile. Not tested by us.

**1.8** Topology's app needs an iPhone with the Face ID depth camera, makes one 3D scan, and
picks or makes frames that fit it; its claims of precision are its own
- **Evidence:** App Store listing of "3-D Face Scan" by Bespoke, Inc.: "Please note: Device with
  FaceID required." "Our groundbreaking process begins with an incredibly accurate 3D scan of your
  face, made possible by the amazing FaceID sensor". "Our algorithms extract all your facial
  measurements, compare them against a growing database of branded eyewear products". 712 ratings.
- **Source:** https://apps.apple.com/us/app/3-d-face-scan/id1110119242 (read 10:42; saved
  `work/pages/apps.apple.com/topology-3d-face-scan-appstore.txt`)
- **Label:** COMPANY (one still scan; nothing about the face moving found on the page)

**1.9** Apple sizes its Vision Pro headset from a face scan in the Apple Store app: one scan to
pick a size, not a simulation of movement
- **Evidence:** MacRumors, 11 Jan 2024, from code in the app: "You may scan your face to determine
  your size for Apple Vision Pro"; "Light Seals and Head Bands come in several sizes".
- **Source:** https://www.macrumors.com/2024/01/11/vision-pro-apple-store-app-face-scan/ (read
  10:42; saved `work/pages/www.macrumors.com/macrumors-vision-pro-face-scan.txt`)
- **Label:** PRESS. A search result (Apple's community forum, not opened) says the scan uses the
  TrueDepth sensor of Face ID devices.

**1.10** One research paper models glasses and face pushing on each other at the contact points,
for 3D avatars, not for live try-on on a phone
- **Evidence:** MEGANE (Feb 2023): "Glasses and faces affect each other's geometry at their contact
  points, and also induce appearance changes due to light transport. Most existing approaches do
  not capture these physical interactions since they model eyeglasses and faces independently." It
  also models "casting shadows between faces and glasses". Authors: Junxuan Li, Shunsuke Saito,
  Tomas Simon, Stephen Lombardi, Hongdong Li, Jason Saragih (their employer not checked).
- **Source:** https://arxiv.org/abs/2302.04868 (read 10:42; saved
  `work/pages/arxiv.org/megane-arxiv-2302.04868.txt`)
- **Label:** PAPER. Speed on a phone and code licence: not checked. A second paper the search
  offered, GlassesGB (arXiv 2601.17088), was opened and is about designing the look of glasses for
  avatars, not about fit or sliding (saved `work/pages/arxiv.org/glassesgb-arxiv-2601.17088.txt`).

**1.11** A study that measured how far glasses slip down the nose, in millimetres, was not found
by me; what makes them slip is described only in sellers' guides and patents
- **Evidence:** Warby Parker guide (updated 2 April 2026): "If your glasses are sliding, it's almost
  always a fit or friction issue ... frame size, bridge shape, temple length, and skin type";
  "Natural oils act like a lubricant between your nose and the bridge of your glasses, especially
  with smooth plastic frames"; "Heavier lenses, especially in large frames, can add downward pull
  that makes slipping almost inevitable if the fit isn't perfect"; "Hinges loosen, temples flare
  outward, and nose pads flatten."
- **Source:** https://www.warbyparker.com/learn/glasses-slipping-on-nose-simple-fixes-to-try-at-home
  (read 10:43; saved `work/pages/www.warbyparker.com/warby-glasses-slipping-on-nose.txt`). Three
  searches for a measured study (10:41 to 10:44) found only patents and guides.
- **Label:** COMPANY (a seller's guide, no numbers)

**1.12** What this means for us
- **Evidence:** Every method found either finds one resting place on a still head (1.1, 1.4, 1.6),
  measures for a size (1.2, 1.8, 1.9), tracks the head (1.5, 1.7) or renders avatars (1.10). None
  found moves the frame on the face as it smiles or talks, warns that a frame will slide, or runs
  such a physics step live in a browser.
- **Label:** JUDGEMENT, resting on 1.1 to 1.11. The field is patented around the edges (Google on
  ML contact points and slippage tolerance; Bespoke on gravity-friction rest), so a product here
  would need a patent check before launch.

**1.13** Smart-glasses makers, whose display must stay in front of the eye, still fit in person or
with a depth-camera scan, not from a normal webcam
- **Evidence:** Meta Ray-Ban Display ($799): "Meta isn't allowing online sales of its display
  glasses ... you'll need to book an appointment for a demo"; Meta says this is "to make sure
  customers get the glasses and band that's perfect for them" (Engadget). North Focals (2019):
  first "professionally measured and fitted" in stores in Toronto or New York; then the Focals
  Showroom app, "compatible with iPhone X or higher due to its reliance on the TrueDepth camera";
  North's CEO: "our 3D scanning technology is validated and consistent on that platform"
  (VentureBeat).
- **Source:** https://www.engadget.com/how-to-buy-and-try-the-meta-ray-ban-display-glasses-121500138.html
  (read 10:55; saved `work/pages/www.engadget.com/engadget-meta-rayban-display-how-to-buy.txt`);
  https://venturebeat.com/business/north-taps-the-iphones-truedepth-camera-to-sell-its-focals-ar-glasses-online
  (read 10:54; saved `work/pages/venturebeat.com/venturebeat-north-focals-truedepth.txt`).
  Meta's own FAQ page returned "HTTP 400" to our page script (kept in `work/pages/www.meta.com/`).
- **Label:** PRESS (quoting the companies). JUDGEMENT: even the companies with the most money in
  this field (1.1, 1.2, 1.13) fit from a still scan or in person; none found fits a moving face
  from a webcam.

**1.14** A measured study shows that just talking and raising the eyebrows moves glasses-shaped
devices on the face enough to matter, but it measures the effect on gaze, not millimetres of slip
- **Evidence:** Niehorster et al., Behavior Research Methods (2020), eye-tracking glasses (Tobii Pro
  Glasses 2, SMI, Pupil-Labs): "we investigated data quality when participants speak, make facial
  expressions, and move the eye tracker"; "the other systems exhibited significant errors (0.8–3.1°
  increase in gaze deviation over baseline) even for the small amounts of glasses movement that
  occurred during the speech and facial expressions tasks". The "facial expression" task was
  raising the eyebrows "at a frequency of about 1 Hz"; speaking was repeating vowels.
- **Source:** https://pmc.ncbi.nlm.nih.gov/articles/PMC7280360/ (read 10:55; saved
  `work/pages/pmc.ncbi.nlm.nih.gov/pmc7280360-eyetracker-slippage.txt`)
- **Label:** PAPER. It confirms that the face moving moves the frame; the distance in mm, and
  smiling, were not measured in what I read.

**1.15** Development difficulty: the market leader keeps adding fixes for where the frame sits,
and vendors hide the parts that go wrong
- **Evidence:** Fittingbox's own changelog: "VERSION 10.10.0 - 2025-01-07 ... Added new frame
  positioning option: display glasses lower on the face." Its paid "Premium Positioning" exists for
  "the temples of the frame when the face moves" (1.7). Zakeke offers a "Hidden" mode for the arm
  ends because they are "incorrectly positioned behind the ears on different head shapes"
  (`docs/07-LIVE-3D-GLASSES-TRY-ON-RESEARCH-REPORT.md` 4.13).
- **Source:** Fittingbox help centre changelog, saved earlier by this project
  (`work/pages/fittingbox.com/fittingbox-help-changelogs.txt`, lines 198 to 200, read by me
  10:58); docs/07 row 4.13
- **Label:** COMPANY
- **JUDGEMENT for our design (rests on 1.1 to 1.15):** where the frame rests (height on the nose,
  arms at the ears) is a problem builders are still patching; our system should treat the rest
  position as its own part, computed from the face shape and the frame's bridge and pads, not a
  fixed offset from the eyes, and it should be measured on the rig as its own number.

## 2. Can a normal phone or laptop camera measure the nose and cheeks, and how they move?

Short answer: it can tell THAT the cheeks rise or the jaw opens, in every picture, on any device.
It cannot yet give the exact shape of the nose bridge in millimetres: the best published methods
from one photo are only about half a millimetre better than simply assuming an average face, and
the true size needs a reference such as the iris.

**2.1** Google's free MediaPipe Face Landmarker gives, for every camera picture, 478 points on
the face in 3D, 52 expression scores, and the head's position and turn
- **Evidence:** "Track 478 3D facial mesh landmarks and 52 ARKit expression blendshapes." Each
  result has "52 facial expression coefficients (browDownLeft, jawOpen, eyeBlinkRight, etc.)" and
  an optional "4x4 facial transformation matrix from canonical face coordinates to the detected
  face". It runs "on-device across Web, Android, iOS, Python". ("Blendshape" = a score from 0 to 1
  for one face movement, such as "jaw open".) "*Left and *Right correspond to the subject's face;
  mirroring the input image inverts them."
- **Source:** https://ai.google.dev/edge/mediapipe/solutions/vision/face_landmarker (read 10:44;
  saved `work/pages/ai.google.dev/mediapipe-face-landmarker-guide.txt`)
- **Label:** COMPANY (Google's documentation). The page does not list all 52 names; that they are
  exactly Apple's names (2.2) is "not checked" beyond the words "52 ARKit expression blendshapes".

**2.2** Apple's ARKit names the cheek and nose movements; they describe movement, not shape
- **Evidence:** Apple: "cheekPuff: The coefficient describing outward movement of both cheeks";
  "cheekSquintLeft: The coefficient describing upward movement of the cheek around and below the
  left eye" (and Right); "noseSneerLeft: The coefficient describing a raising of the left side of
  the nose around the nostril" (and Right); "mouthSmileLeft: ... upward movement of the left corner
  of the mouth"; "jawOpen: ... an opening of the lower jaw".
- **Source:** https://developer.apple.com/documentation/arkit/arfaceanchor/blendshapelocation.md
  (read 10:44; saved `work/pages/developer.apple.com/arkit-blendshapelocation.txt`)
- **Label:** COMPANY. The cheek score "cheekSquint" is exactly the movement that would lift a
  frame resting on the cheeks during a smile (JUDGEMENT, from the definition above).

**2.3** Apple's face tracking no longer strictly needs the Face ID depth camera, but Apple's own
sample is written for it, and ARKit is for Apple's own apps only
- **Evidence:** "Face tracking is available on all devices with Apple Neural Engine in iOS 14 &
  iPad OS 14, and requires a device with TrueDepth camera on iOS 13 & iPadOS 13 and below." The
  sample runs "on devices with a TrueDepth front-facing camera".
- **Source:** https://developer.apple.com/documentation/arkit/tracking-and-visualizing-faces.md
  (read 10:44; saved `work/pages/developer.apple.com/arkit-tracking-and-visualizing-faces.txt`)
- **Label:** COMPANY. How much less accurate it is without the depth camera: not found by me.
  ARKit runs in iPhone and iPad apps, not in a web page on Android or a laptop (JUDGEMENT), so for
  "any user PC" MediaPipe (2.1) is the one that fits.

**2.4** The NoW benchmark (a public test of face shape from photos, scored against real 3D scans,
in millimetres): the best true-size result is 0.97 mm median error, and an average face with no
fitting at all scores 1.49 mm
- **Evidence:** Metrical leaderboard ("no scale is computed", page says "last updated:
  26.08.2022" but lists a 2023 method): TokenFace 0.97 mm median (1.24 mean); MICA 1.08 (1.37);
  DECA 1.35 (1.80); "FLAME 2020 template" 1.49 (1.92), where "FLAME 2020 template refers to the
  performance of the static template of the FLAME face model". Non-metrical leaderboard (size
  corrected before scoring, "last updated: 27.10.2025"): TokenFace 0.76, MICA 0.90, DECA 1.09.
  EMOCA and SMIRK are not on either page.
- **Source:** https://now.is.tue.mpg.de/metricalevaluation.html and
  https://now.is.tue.mpg.de/nonmetricalevaluation.html (read 10:44; saved
  `work/pages/now.is.tue.mpg.de/now-metrical-leaderboard.txt`, `now-nonmetrical-leaderboard.txt`)
- **Label:** PAPER (benchmark run by the Max Planck Institute). JUDGEMENT: the gain over "assume
  the average face" is about 0.5 mm over the whole face; the error on the nose bridge alone is
  not given. The test uses still photos with a calm face, not a smiling or talking one.

**2.5** The good single-photo methods forbid company use; one newer method's code is MIT
- **Evidence:** DECA, MICA and EMOCA licence files, each: "Software Copyright License for
  non-commercial scientific research purposes ... for the sole purpose of performing peaceful
  non-commercial scientific research". SMIRK's code: "MIT License, Copyright (c) 2024 George
  Retsinas" (a licence that allows company use). SMIRK is built on the FLAME head model, whose
  licence is in 3.1; whether SMIRK works with the company-allowed FLAME 2023 Open: not checked.
  TokenFace's licence: not checked.
- **Source:** https://raw.githubusercontent.com/yfeng95/DECA/master/LICENSE ,
  https://raw.githubusercontent.com/Zielon/MICA/master/LICENSE ,
  https://raw.githubusercontent.com/radekd91/emoca/release/EMOCA_v2/LICENSE ,
  https://raw.githubusercontent.com/georgeretsi/smirk/main/LICENSE (read 10:45; saved in
  `work/pages/raw.githubusercontent.com/`)
- **Label:** COMPANY (the authors' own licence files)

**2.6** One camera cannot tell true size on its own; the iris is the usual ruler, with known error
- **Evidence:** already checked in this project: Google's iris method takes the iris as "11.7 ±
  0.5 mm" and reports "4.3% mean error" in camera-to-face distance on over 200 people, with the
  camera's focal length known; Fittingbox sizes from an average by default.
- **Source:** `docs/07-LIVE-3D-GLASSES-TRY-ON-RESEARCH-REPORT.md` statement 10.6 (sources there)
- **Label:** PAPER and COMPANY, from docs/07. JUDGEMENT: 4% of an example length of 20 mm is
  0.8 mm (arithmetic only), so true size is a smaller problem than the bridge shape itself (2.4).

**2.7** What this means for "fit while moving"
- **Evidence:** 2.1 to 2.6.
- **Label:** JUDGEMENT. A webcam can drive the movement (cheeks up, jaw open, every picture, on
  any device: 2.1, 2.2). The exact nose-bridge shape and the skin's grip cannot be measured from
  a webcam with proof today (2.4, 1.4: even Topology's patent uses one general skin friction
  number). So an honest product could show "this frame is likely to touch your cheeks when you
  smile" or "likely to slide on a low bridge" as a warning with a stated uncertainty, not as an
  exact simulation. That is untested.

**2.8** Development difficulty: builders fight jitter of the face points, and the market leader
added an automatic true-size feature and then had to pull it back
- **Evidence:** MediaPipe forum post, "How to reduce jittering in mediapipe face mesh": "I am using
  mediapipe face mesh model, but I am facing jittering issue ... I have seen in Holistic model
  there is one option named as Smooth_landmarks ... but I am not able to achieve in face mesh
  model." Fittingbox changelog: "VERSION 10.10.1 - 2025-09-07 ... Added a new size calculation to
  ensure the frame are displayed on the right scale", then "Temporarly rolled back Automatic size
  guarantee feature due to performance issues on user detection" (the next entries; the date format
  on that page looks like year-day-month). In our own tests Fittingbox's size changed about 10%
  between sessions on the same head (`docs/07` 8.27).
- **Source:** https://groups.google.com/g/mediapipe/c/2oBuqsHGdAs/m/MCqd03uJAgAJ (read 11:00;
  saved `work/pages/groups.google.com/mediapipe-group-face-mesh-jitter.txt`); Fittingbox
  changelog (saved copy, lines 186 to 192); docs/07 8.27
- **Label:** POST and COMPANY
- **JUDGEMENT for our design (rests on 2.1 to 2.8):** the camera gives expression and pose every
  picture, but the raw points shake and the size is fragile; our system needs a smoothing step
  and a size step that are tested on their own (same head, many sessions, the same answer), and it
  should not promise millimetre nose-bridge shape from a webcam.

## 3. Can our test head be made to smile and talk?

Short answer: yes for the shape. FLAME 2023 Open and Google's GNM Head both allow company use and
both have expression controls; GNM also has eyeballs, teeth and tongue. Neither gives a skin
texture we may use in a product (FLAME's texture is non-commercial; GNM's: not found by me). Every
recorded moving-face dataset I checked forbids company use.

**3.1** FLAME 2023 Open (released November 2025) may be used by a company, with credit; the older
FLAME versions and FLAME's skin texture may not
- **Evidence:** Licence page: "The following license applies ONLY to the FLAME 2023 Open model";
  "The FLAME model is under a Creative Commons Attribution license. Hence, Max-Planck grants you
  the right to share and adapt the model for any purpose, including commercial use under following
  terms: You must give appropriate credit, provide a link to the license, and indicate if changes
  were made". Not allowed: pornography and "fake, libelous, misleading, or defamatory content".
  The older versions: "Any other use, in particular any use for commercial ... purposes is
  prohibited", and they forbid using them "to train methods/algorithms/neural networks/etc. for
  commercial ... use". News on the home page: "11/25: Released FLAME 2023 Open Model with the Open
  Source License (CC-BY-4.0)"; "11/25: Released conversion code to translate the expression
  parameters from the FLAME 2023 (flame2023.pkl) model to the FLAME 2023 Open
  (flame2023_Open.pkl)", so the Open model has expression controls. The home page shows "jaw
  articulation". Texture licence: "Creative Commons BY-NC-SA 4.0 ... for non-commercial purposes".
- **Source:** https://flame.is.tue.mpg.de/modellicense.html ,
  https://flame.is.tue.mpg.de/ , https://flame.is.tue.mpg.de/texturelicense.html (read 10:45 to
  10:46; saved `work/pages/flame.is.tue.mpg.de/flame-model-license.txt`, `flame-home.txt`,
  `flame-texture-license.txt`)
- **Label:** COMPANY (the owner's licence pages). Whether the Open model keeps FLAME's eyeballs:
  not checked (files not downloaded, as the brief says).

**3.2** Google's GNM Head allows company use and has expressions, eyeballs, teeth and tongue
- **Evidence:** "The ecosystem is released under the Apache 2.0 permissive license suitable for
  both non-commercial and commercial applications." GNM Head: "Parametric 3D statistical human
  head and face geometry model providing fine-grained, disentangled control over identity,
  expressions, and head pose. The model contains controllable internal anatomy including eyeballs,
  teeth and tongue." Backends: "NumPy, JAX, PyTorch, and TensorFlow".
- **Source:** https://github.com/google/GNM (read 10:46; saved
  `work/pages/github.com/google-gnm-github.txt`)
- **Label:** COMPANY. A skin texture for GNM: not found on that page.

**3.3** The recorded moving-face (4D) datasets checked all forbid company use
- **Evidence:** VOCASET (talking faces, Max Planck): "Any other use, in particular any use for
  commercial purposes, is prohibited", and it forbids training networks "for commercial use of
  any kind". COMA (Max Planck): "Software Copyright License for non-commercial scientific
  research purposes". Multiface (Meta's research group, "multiple identities performing a
  sequence of facial expressions"): licence "Attribution-NonCommercial 4.0 International".
  FaceScape (847 people): "The datasets are only released for non-commercial research use".
  NeRSemble: access only through a request form; its terms were not on the page I read.
- **Source:** https://voca.is.tue.mpg.de/license.html , https://coma.is.tue.mpg.de/license.html ,
  https://raw.githubusercontent.com/facebookresearch/multiface/main/LICENSE ,
  https://github.com/zhuhao-nju/facescape , https://github.com/tobias-kirschstein/nersemble-data
  (read 10:46 to 10:47; saved in `work/pages/` under each site)
- **Label:** COMPANY (the owners' licence pages). D3DFACS: not checked.

**3.4** What this means for our rig
- **Evidence:** 3.1 to 3.3; `scripts/rig/README.md`: our head is a rigid scan, "eyes closed", no
  hair, no expressions.
- **Label:** JUDGEMENT. A smiling, talking test head can be built from FLAME 2023 Open or GNM Head
  (shape and movement allowed for company use), driven by expression values we set ourselves
  (no dataset needed), with a skin texture we make or license. This would let the rig test
  whether a product's frame stays right when the cheeks rise. Not tried: no files downloaded.

**3.5** Development difficulty: until November 2025 the standard face model could not be used by
a company at all, and the tools built on it still cannot
- **Evidence:** FLAME news: "11/25: Released FLAME 2023 Open Model with the Open Source License
  (CC-BY-4.0); previous versions are only available for non-commercial research purposes", and
  "Released conversion code to translate the expression parameters from the FLAME 2023
  (flame2023.pkl) model to the FLAME 2023 Open (flame2023_Open.pkl)". DECA, MICA and EMOCA (all
  built on FLAME) keep their non-commercial licences (2.5). Every 4D face dataset checked is
  non-commercial (3.3).
- **Source:** statements 2.5, 3.1, 3.3 (saved copies there)
- **Label:** COMPANY (licence pages)
- **JUDGEMENT for our design (rests on 3.1 to 3.5):** the moving test head and any trained part
  must be built only on FLAME 2023 Open or GNM Head plus data we record or license ourselves;
  the ready-made research tools and datasets are for reading, not for the product. This costs
  time that the older companies may have spent years ago.

## 4. How common is the problem?

Short answer: common enough that big sellers run separate "low bridge" lines and write guides
about it, and the sellers themselves name the moving face ("when you smile or talk", "within
minutes") as the moment it goes wrong. A real count of how many people have a low nose bridge,
or how many returns are for sliding, was not found by me. The only number is a 2019 survey by a
company that sells fitting technology.

**4.1** Warby Parker sells a "Low Bridge Fit" line and names sliding, resting on the cheeks and
fogging when smiling as the signs
- **Evidence:** "Low-bridge fit refers to sunglasses designed for individuals with lower or flatter
  nose bridges and/or higher cheekbones, where standard frames may slide, rest on the cheeks, or
  sit too low on the face. On these faces, standard bridges often leave a gap, letting the frame
  slide down until it rests on the cheeks." Signs: "Your frames slide down within minutes, no
  matter how often you push them up." "The bottom of the lenses or frame rim rests on your cheeks,
  which may smear makeup or fog up when you smile."
- **Source:** https://www.warbyparker.com/learn/low-bridge-fit (read by the lead 10:26, saved
  `work/pages/www.warbyparker.com/4d-warby-low-bridge.txt`; quotes checked by me in that copy
  10:48)
- **Label:** COMPANY

**4.2** Zenni names the exact moving-face moment: the frame touches the cheeks "when you smile or
talk"
- **Evidence:** Zenni blog, "Low Bridge Glasses: Key Features, Fit Signs, and Adjustment Tips",
  Sep 05, 2023: "The bottom of your glasses touches your cheeks when you smile or talk." "Your
  frames tend to slide down your nose throughout the day." "Anyone who has dealt with glasses
  constantly slipping down their nose or pressing into their cheeks should explore this fit."
- **Source:** https://www.zennioptical.com/blog/bridging-the-gap/ (read 10:54 through the
  assistant's web reader, because our page script's name lookup failed twice; no saved copy)
- **Label:** COMPANY

**4.3** An eye-health information site says low-bridge ("Asian fit", "global fit") frames exist
because standard frames slide on lower bridges and rest on the cheeks
- **Evidence:** "a number of eyewear companies offer Asian fit glasses, also called 'low bridge' or
  'global' fit. They're designed to lay comfortably on and flatter a low nose bridge and high
  cheekbones, features often shared by people of Asian descent." "Having a higher nose bridge
  keeps standard frames from sliding. It also prevents frames from touching the eyelashes, or
  resting too heavily on the cheeks." "there are many non-AAPI people who could benefit from Asian
  fit frames."
- **Source:** https://www.allaboutvision.com/eyewear/eyeglasses/what-are-asian-fit-glasses/ (read
  10:49; saved `work/pages/www.allaboutvision.com/allaboutvision-asian-fit.txt`)
- **Label:** PRESS (an information site; whether an optician reviewed this page: not checked)

**4.4** A 2025 review in an optometry journal says frames are mostly designed on European faces and
slide on lower nose bridges
- **Evidence:** "A lower nasal bridge height may cause frames to slide down"; "Common issues include
  frames slipping down the nose due to lower nasal bridge height, bridge pinching or visible gaps";
  "Over 80% of eyewear designs are based on European and North American facial measurements" (the
  review cites its reference 3 for this; that source was not opened by me). Clinical Optometry,
  volume 17, published 8 October 2025.
- **Source:** https://www.dovepress.com/african-facial-anthropometry-and-spectacle-frame-design-a-review-peer-reviewed-fulltext-article-OPTO
  (read 10:49; saved `work/pages/www.dovepress.com/dovepress-african-anthropometry-frames.txt`)
- **Label:** PAPER (a narrative review about African faces, not a measurement of slipping)

**4.5** The only number found: a 2019 survey by Fuel3D, a company selling 3D fitting technology,
says "nearly half" of eyewear purchases are returned or adjusted for poor fit
- **Evidence:** "an independent online survey of 4,536 adults in the U.K. and America who wear
  glasses or eyewear"; "more than 1 in 4 adults (28 percent) struggle to find eyewear that fits";
  "nearly half of eyewear purchases are returned or have to be adjusted due to poor fit";
  "Forty-four percent of respondents said they prioritize fit, 33 percent said price and 23
  percent said style." Fuel3D "has developed FitsYou, a 3D capture and fitting platform".
  20/20 Magazine, July 2019.
- **Source:** https://2020mag.com/article/new-study-says-retailers-lose-26-billion-a-year-to-poor-fits-0719
  (read 10:51; saved `work/pages/2020mag.com/2020mag-fuel3d-26-billion-poor-fit.txt`)
- **Label:** PRESS reporting a COMPANY's survey. It mixes "returned" and "adjusted", gives no
  share for sliding or cheek contact, covers the UK and USA only, and the seller of fitting tools
  ran it. The full report was not opened.

**4.6** How many people have a low nose bridge, how many in India, and what share of returns are
for sliding: not found by me
- **Evidence:** Three searches (10:48 to 10:52) found retailer guides and the items above, no
  population count. `docs/07-LIVE-3D-GLASSES-TRY-ON-RESEARCH-REPORT.md` statement 2.27 already records that no published return
  rate for glasses bought online was found.
- **Label:** JUDGEMENT (a record of what was not found)

**4.7** What this means
- **Evidence:** 4.1 to 4.6.
- **Label:** JUDGEMENT. The problem is real and named by sellers in their own words, and the
  failure happens exactly when the face moves (smile, talk, minutes of wear: 4.1, 4.2). How big
  it is in numbers is not known. A try-on that drew attention to it would be answering a pain
  sellers already describe, but whether shoppers would value a warning, and how often it would
  be right, is untested.

**4.8** Development difficulty: sellers solve sliding with separate frame versions and with hands
in a shop, not with software; and fit changes as a frame wears
- **Evidence:** Warby Parker sells a separate "Low Bridge Fit" line (4.1); its slipping guide sends
  people to a shop: "Many optical shops offer complimentary adjustments and know how far a frame
  can safely flex", and says fit drifts: "Hinges loosen, temples flare outward, and nose pads
  flatten." (1.11)
- **Source:** statements 1.11 and 4.1 (saved copies there)
- **Label:** COMPANY
- **JUDGEMENT for our design (rests on 4.1 to 4.8):** to say anything about sliding, our frame
  catalogue must hold fit data for each frame (bridge type, pad shape, width, ideally weight),
  which a 3D model made for looks does not carry; whether Fittingbox's 3D catalogue holds such
  data was not checked.

## 5. Can 4D (using time: many frames, a moving 3D face) solve the deep problems?

The owner, about 11:00: "may by 4d research solve some deep level problem". Below, each deep
problem already measured or found in this project (`docs/07-LIVE-3D-GLASSES-TRY-ON-RESEARCH-REPORT.md`), the method that uses
time, the evidence, whether it runs live on an ordinary phone or laptop, and a verdict. "Using
time" here means using earlier pictures (and the shopper's own earlier session) to decide the
current one.

**5.a** Problem: Fittingbox loses the glasses for about 3 s on a fast head shake (docs/07 4.15)
- **Method (plain words):** keep tracking the face from picture to picture, predict where it goes
  next, and when it is lost, search for it again at once instead of after a delay.
- **Evidence:** In the same shake, "Auglio, DeepAR ShopAR, Jeeliz and Warby Parker kept the glasses"
  (docs/07 4.15, measured on this laptop). Fittingbox's changelog shows it tuning exactly this:
  "VERSION 10.1.0 - 2023-12-07 ... Adjustment on the delay of the recovering process when the
  tracking of the face is lost"; "VERSION 10.2.1 - 2024-01-25 ... Adjustment of the number of retry
  when the user face tracking is lost". Google's MediaPipe has a tracking threshold,
  "minTrackingConfidence: The minimum confidence score for face tracking to be considered
  successful", and a live mode that "drops incoming frames when busy so results stay current with
  low latency"; its single-photo mode "Resets temporal tracking state on every call", so its video
  and live modes already carry information from one picture to the next.
- **Runs live on ordinary devices:** yes; the four products that kept the glasses ran in Chrome
  on this laptop (4.15).
- **Source:** docs/07 4.15; Fittingbox changelog (saved copy, lines 438 and 462); MediaPipe guide
  (saved copy, lines 299 and 637); MediaPipe's licence: "Apache-2.0 license" (allows company use),
  https://github.com/google-ai-edge/mediapipe (read 11:02; saved
  `work/pages/github.com/mediapipe-github-repo.txt`)
- **Label:** COMPANY and our measurement. **JUDGEMENT:** solved today by ordinary tracking over
  time; it is engineering and tuning, not a new "4D" idea (as r10 3c said).

**5.b** Problem: the frame size changed about 10% between sessions on the same head (8.27)
- **Method:** estimate the face shape (and so the size) from many pictures, keep one shape for
  the whole session, refine it as new head angles arrive, and remember it for the next visit.
- **Evidence:** RealDenseFace (arXiv, 10 Aug 2026): "As more informative keyframes are added, the
  online method progressively refines the shared identity and the neutral reconstruction error
  decreases." On its video test (NeRSemble), offline sequence result "CD 1.69" and live ("online")
  tracking "CD 1.73", against MICA "1.85" and Pixel3DMM "1.76" (CD = Chamfer distance, a mean
  surface gap; units not stated in the lines I read). Speed: "real-time online tracking at 84 FPS
  on an RTX 4090 GPU" (a top desktop graphics card); one picture alone takes "64.4 ms" on the same
  card. The paper's own simple baseline for video is "averaging the predicted FLAME shape
  coefficients over all frames". A number for the same method on one picture against many pictures
  was not found by me (its single-picture and video results are on different tests). An older
  paper (Deng et al., 2019) also "performs multi-image face reconstruction by exploiting
  complementary information from different images for shape aggregation" (abstract read 11:05,
  saved `work/pages/arxiv.org/deng2019-single-image-to-image-set-arxiv.txt`; its numbers are in
  the paper body, not read). Fittingbox's paid "Multi-Detection: Based on
  3 additional face detections ... precise morphological reconstruction", "+90% Improvement of the
  3D reconstruction" (its own claim, 1.7). Fittingbox's patent fixes the person's shape and
  estimates only pose and expression in each picture, for "stability and accuracy" (1.5).
- **Runs live on ordinary devices:** RealDenseFace shown only on an RTX 4090; not shown on a phone
  or a laptop like ours. Keeping one shape per session and storing it is cheap (JUDGEMENT).
- **Source:** https://arxiv.org/abs/2608.09238 and its HTML text (read 10:58 and 11:01; saved
  `work/pages/arxiv.org/realdenseface-arxiv-2608.09238.txt`, `realdenseface-arxiv-html.txt`,
  lines 58, 288, 290, 342); statements 1.5, 1.7
- **Label:** PAPER and COMPANY. Code licence: not checked. **JUDGEMENT:** this is a real fix for the
  session-to-session wobble (a shape kept and refined over time cannot jump 10% between visits),
  if it is built light enough for a laptop; not proven on our hardware.

**5.c** Problem: the size comes from a default or an average, not measured (2.3, 11.3)
- **Method:** measure true size from the iris (or from a depth camera where the phone has one),
  over many pictures.
- **Evidence:** Iris "11.7 ± 0.5 mm", 4.3% mean distance error (docs/07 10.6). Snap: "True Size is
  only supported on Apple devices that support Face ID" (docs/07 10.17). Fittingbox added "a new
  size calculation" and then "rolled back" its automatic size "due to performance issues on user
  detection" (2.8).
- **Runs live on ordinary devices:** the iris method uses the normal camera (docs/07 10.6).
- **Source:** docs/07 10.6, 10.17; statement 2.8
- **Label:** PAPER and COMPANY. **JUDGEMENT:** many pictures reduce the random part of the error;
  they do not remove the fact that irises differ between people (0.5 / 11.7 is about 4%,
  arithmetic). So time helps, but only partly.

**5.d** Problem: placement slips most on head turns and nods (8.43)
- **Method:** a smoothing step that adapts to speed (the "One Euro filter": strong smoothing when
  the head is still, light smoothing when it moves fast, so neither shake nor lag), plus a fixed
  personal face shape so only the head pose changes from picture to picture.
- **Evidence:** The filter's authors: "To minimize jitter and lag when tracking human motion, the
  two parameters (fcmin and beta) can be set using a simple two-step procedure"; free versions:
  "Python version (BSD Licence)", "C version (MIT licence)", "C++ version (BSD Licence)"; paper
  at CHI 2012, pp. 2527-2530. Builders ask for exactly this (2.8, the jitter post).
- **Runs live on ordinary devices:** yes; it is a few arithmetic steps per number per picture
  (JUDGEMENT; the authors call it "simple").
- **Source:** https://gery.casiez.net/1euro/ (read 10:59; saved
  `work/pages/gery.casiez.net/one-euro-filter-casiez.txt`)
- **Label:** PAPER (authors' page). **JUDGEMENT:** smoothing stops shaking but cannot correct a
  placement that is wrong at a turned angle; that error comes from a poor 3D face shape, and the
  cure for it is 5.b. Partly solves.

**5.e** Problem: the arms go wrong behind the ears on some heads (4.13) and on chin up or down
- **Method:** build the sides of the head (and the ear position) from the pictures where the
  shopper turns, keep that shape, and hide the arms behind an invisible head shape.
- **Evidence:** Snap's eyewear template has "an invisible head shape for the arms" (docs/07
  10.17). Fittingbox sells "Premium Positioning ... of the temples of the frame when the face
  moves" and "+50% of stability and accuracy during major head movements" (its own claims, 1.7).
  Zakeke hides the arm ends instead (4.13).
- **Runs live on ordinary devices:** Fittingbox and Snap run live (Snap not tested by us).
- **Label:** COMPANY. **JUDGEMENT:** plausible and partly sold already (paid); no independent
  number found. Whether MediaPipe's face points include the ears: not checked.

**5.f** Problem: glasses wearers must take their glasses off and then cannot see (2.5)
- **Method A:** record a short video once without glasses, build a moving 3D copy of the head, and
  look at it later with each frame. **Method B:** remove the real glasses from each live picture.
- **Evidence:** Recorded try-on lost to live: a client moved "from our legacy recorded Virtual
  Try-On technology to Fittingbox's live Virtual Try-On" (docs/07 4.5). Live removal exists
  (Fittingbox, Perfect Corp, Snap: 10.17), but at Specsavers in back light "the face showed as a
  smeared double copy with the glasses on the nose and mouth for several seconds" (4.19).
- **Label:** COMPANY and SEEN (docs/07). **JUDGEMENT:** the recorded moving head helps this group
  as an addition to live, not a replacement; live removal is the direct fix but still breaks in
  hard light. Time alone does not solve it.

**5.g** Problem: nothing looks like a real photo (2.9)
- **Method:** estimate the room's light and keep it steady over time, draw shadows that move with
  the face, render real lenses.
- **Evidence:** Fittingbox sells "Natural and dynamic shadows" (paid, 1.7). MEGANE models shadows
  and contact between glasses and face for avatars (1.10). Moving-scene ("4D Gaussian") rendering
  was reported on an RTX 3090 (r10 section 2).
- **Label:** COMPANY and PAPER. **JUDGEMENT:** realism is mostly a per-picture drawing problem
  (light, shadow, lens); time only keeps the light from flickering. Selling this as "4D" would be
  hype.

**5.h** Problem: in real life the frame slides or rests on the cheeks, most when smiling or talking
(sections 1 to 4)
- **Method:** read the cheek and jaw movement in every picture, keep a personal face shape, place
  the frame with a simple rest calculation (gravity, grip, contact points) and update it as the
  cheeks rise.
- **Evidence:** Per-picture cheek and jaw scores exist (2.1, 2.2). A rest calculation exists only
  for a still face (Bespoke patent, 1.4); Google patented ML contact points with "device slippage
  tolerance" (1.1). Talking and eyebrow movement measurably shift glasses-shaped devices (1.14).
  Sellers name smiling and talking as the moment (4.2). No product found does it live (1.12).
- **Runs live on ordinary devices:** the expression part, yes (MediaPipe on device); a contact
  step every picture in a browser: not shown by anyone I found.
- **Label:** JUDGEMENT, resting on the statements named. This is the one deep problem that truly
  needs time, because the failure happens while the face moves, so "4D" is not hype here. But the
  inputs (exact bridge shape, skin grip, frame weight) cannot be measured from a webcam today
  (2.4, 1.4), so the honest first version is a warning such as "likely to touch your cheeks when
  you smile", with its uncertainty, tested on a smiling test head (3.4) before any claim.

**5.i** Verdict on 4D across the deep problems
- **Label:** JUDGEMENT, resting on 5.a to 5.h. Using time truly helps three of them: a stable
  personal size and face shape across a session and across visits (5.b), shaking and lag (5.d),
  and fit while smiling or talking (5.h, untested). It helps partly with true size (5.c) and the
  arms (5.e). For lost tracking (5.a) it is ordinary engineering others already do. It does not
  solve realism (5.g) or glasses wearers (5.f) on its own.

## Answer in short

- Nobody found by me shows a frame moving on a moving face. Google, Bespoke/Topology and Amazon
  patents place the frame on a STILL head; Fittingbox's paid "Premium Positioning" is about the
  arms when the head turns; Meta sells its display glasses only after an in-store fitting (1.1 to
  1.7, 1.12, 1.13). Talking and eyebrow movement measurably shift glasses-shaped devices (1.14);
  no study gives the slip in millimetres (1.11).
- Builders' real struggles, from their own records: where the frame rests (Fittingbox added
  "display glasses lower on the face"; Zakeke hides the arm ends), shaking face points, true size
  (Fittingbox added a size calculation and rolled it back), and recovery after the face is lost
  (Fittingbox adjusted its recovery delay and its number of retries) (1.15, 2.8, 5.a).
- A normal webcam gives cheek-rise and jaw-open scores every picture (MediaPipe, Apache-2.0), but
  not the nose-bridge shape with proof: best one-photo result 0.97 mm against 1.49 mm for just the
  average face, and the good methods forbid company use (2.1 to 2.5).
- A smiling, talking test head can be built from FLAME 2023 Open or Google's GNM Head (company use
  allowed); FLAME's texture and every moving-face dataset checked are non-commercial, so our own
  data is needed (3.1 to 3.5).
- The problem is common enough for Warby Parker and Zenni to sell low-bridge lines; Zenni names the
  moment: "touches your cheeks when you smile or talk". The only number is a fit-technology
  seller's 2019 survey ("nearly half" returned or adjusted for poor fit); no count of low nose
  bridges was found (4.1 to 4.6, 4.8).
- 4D truly helps three deep problems: a personal size and face shape kept and refined over a session
  and across visits (stops the 10% size swing), speed-adaptive smoothing (stops shaking without
  lag), and fit while smiling or talking. It helps partly with true size and the arms; for lost
  tracking it is ordinary engineering; it does not solve realism or glasses wearers (5.a to 5.i).
- So "fit while moving" is an open gap, but its honest first version is a warning with stated
  uncertainty, tested on a smiling test head, not an exact physics simulation; the area is
  patented around the edges (1.12, 2.7, 5.h).

## Not found / not checked

- Smart-glasses fitting: only Meta's buying rules and North's 2019 app were read (1.13), from the
  press; Meta's own FAQ page did not open (HTTP 400). Whether Meta's in-store fitting uses any
  scan: not found.
- Whether Topology's product shows its physics "stay on the nose" check to shoppers: not found.
- US 11704931: seen only as a search result title (same title as US 12100243); not opened.
- Ray-Ban's size guide: a search result quotes its "Low bridge fit ... A good choice if eyewear
  tends to slide down your nose, sit too low, or press on your temples or cheeks", but the page
  did not open for me (SSL error; headless Chrome got an empty page; the assistant's web reader got
  the same SSL error), so it is NOT confirmed. JINS's low-bridge page: same SSL error, not read.
- Warby Parker's "glasses for flat nose bridge" page (which a search says gives a smile test:
  "do your frames lift off your nose, or do the lenses rest on your cheeks?"): name lookup failed
  twice and the web reader got HTTP 403; NOT confirmed.
- The Fuel3D survey's full report, and two Optician Online articles on fit surveys (HTTP 403, a
  bot check); InVision's article (SSL error on both routes).
- EMOCA's and SMIRK's NoW scores (not on the NoW pages), TokenFace's licence, whether SMIRK runs
  with FLAME 2023 Open, and whether FLAME 2023 Open keeps eyeballs: not checked.
- A licensed skin texture for GNM Head: not found on its page. D3DFACS licence and NeRSemble's
  terms: not read.
- MEGANE's code, licence and speed; the authors' employer: not checked.
- How accurate Apple's face tracking is without the depth camera: not found.
- Any number for low nose bridges in India or worldwide: not found by me.
- 4D section: a number for one picture against many pictures for the same method (not found:
  RealDenseFace reports them on different tests); RealDenseFace's code licence and its speed on a
  laptop or phone (only an RTX 4090 is reported); whether MediaPipe's face points include the ears;
  steady light estimation over time for the front camera; Snap's arm handling (not tested by us).
  TokenFace, the best NoW result, "is not publicly available" according to the RealDenseFace paper.
- Whether Fittingbox's 3D frame catalogue holds fit data (bridge type, pads, weight): not checked.
- Nothing here was tested hands-on.

FINISHED 11:05 (clock). Pages saved under `work/pages/`; public keys in saved pages blanked with
`scripts/redact_page_keys.py` (38 keys in 14 files, 11:03); refusals added to
`docs/research/skipped-and-why.md`.
