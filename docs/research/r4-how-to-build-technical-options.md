# How a live 3D glasses try-on can be built: the ways, and the evidence for each

Research agent r4. Started 2026-12-10, 23:47. Work in progress: this file grows after each
question. The companies, the business pain and the test setup are in other agents' files;
this file is only about the technical ways.

## Labels

COMPANY (a company's own page or documentation), PAPER (a research paper; "peer-reviewed"
or "preprint" said each time), PRESS, BLOG (weak), POST, JUDGEMENT (my reading), NOT
VERIFIED. Every fact has its URL and the date read. Page copies are in
`work/pages/<site>/r4-*.txt`; every request is in `logs/fetch-log.csv`.

## Summary table (kept current)

All nine questions worked through by 2026-12-11 00:12; questions 8 and 9 are thinner,
because the web search limit ran out during them. Details and sources in the sections
below; the end of the file says what could not be checked.

| Requirement | Ways found | Best evidence | Not known |
|---|---|---|---|
| Live: face tracking fast enough | MediaPipe Face Landmarker (web, Android, iPhone); ARKit (iPhone app); ARCore Augmented Faces (Android app); 3DDFA_V2 (research code) | PAPER: face points in 2.5 ms (iPhone XS) and 7.4 ms (Pixel 3); COMPANY: face finding 2.94 ms on a Pixel 6 processor; model 3.76 MB, Apache 2.0 (commercial use allowed) | Speed in a browser on a cheap Android phone: not found published |
| Accurate: stays on the face when the head turns | Same trackers; 3DDFA_V2 better at large angles | PAPER (one person only): MediaPipe off by more than 10 degrees from about 30 degrees of turn and 35 of nodding; 3DDFA_V2 within 10 degrees to 58 of nodding. Google's own model card: faces turned over 80 degrees are out of scope | Jitter in millimetres: not found |
| Accurate: true size | Iris size (11.7 ± 0.5 mm); card held to the face; depth camera (iPhone Face ID); phone PD apps | COMPANY (Google): distance error 4.3% mean, 4.8% with glasses, 200+ people; PAPER: best iPhone PD apps 0.51 mm mean error (44 people). Fittingbox pulled its own automatic size feature in July 2025 | Error of the iris method in a browser (no focal length): not found |
| Realistic: arms behind ears and hair | Invisible head shape (Snap does this); hair cut-out network | COMPANY (Google): hair model 52 to 58 ms on a Pixel 6, too slow for every frame at 30 fps; PAPER 2019: small hair model 6 ms on Pixel 3 | Ear position: not among MediaPipe's points |
| Realistic: light, shadow, lenses | Light from the face (neural network); PBR; soft shadow maps; ray tracing | PAPER (Google): light from the face 10.6 ms on a Pixel 4 graphics chip; COMPANY: Snap's ray tracing only on flagship phones and not on the web | No independent "passes as a photo" test found for any live try-on |
| Robust: glasses already worn | Glasses-removal networks | PAPER 2026 (Google authors): 27.68 FPS on unnamed hardware; all sources name failures with rimless, tinted, strong lenses, turned heads | Real-time removal on a cheap phone: not found |
| Runs on cheap phones and old computers | WASM with SIMD and threads; WebGL 2; WebGPU; native apps | caniuse data: WASM SIMD 96.75%, threads 97.14%, WebGL 2 97.26%, WebGPU 86.74% of browser use; but Google says WebGPU on Android only from Android 12 with Qualcomm or ARM graphics; threads need special site headers | Real share of cheap devices where the graphics chip works: not found |
| In-app browsers (Instagram, Facebook) | None we control | COMPANY (Android): camera denied unless the host app allows it; Fittingbox: camera blocked in those apps | Instagram on iPhone today: not verified |
| Scale to a billion users | Everything per-frame on the device; files from a CDN | COMPANY: Cloudflare R2 "without egress fees"; AWS CloudFront flat plans $0 to $1,000 a month. JUDGEMENT: model download for a billion users is about 3.76 million GB, tens of thousands of dollars, small | Size of one 3D frame and of the web runtime: not found |
| 3D frames for every product | AI from 2 photos; studio scanning; CAD | COMPANY (Fittingbox): 2 photos, under 1 minute, but "cannot ensure quality" for thin, rimless, sports frames; studio 3 weeks; €9 to €250 per frame | Millimetre accuracy of any frame-making way: not found |
| Our own trained model | Real datasets; synthetic (rendered) faces | Every real face dataset checked is non-commercial (300-W, CelebA, FFHQ, Microsoft synthetics). PAPER (ICCV 2021): synthetic-only training beat real on 300-W (3.09 vs 3.37), at 150 GPUs for 48 hours | A commercial-use dataset with glasses, ears and hair labelled: not found |
| Privacy law | Consent, on-device, nothing stored | LAWYER: federal court let Dior's try-on off under BIPA's health care exemption (2023); PRESS: Illinois appeals court did not, for nonprescription sunglasses (2024) | India's DPDP Act not read from its text; whether on-device only takes a try-on outside BIPA: not found |
| Measured delay camera to screen | None published found | Only single-stage times (above) | End-to-end delay of any glasses try-on: not found |

## Questions

1. Face tracking
2. Running in a browser or on a cheap phone
3. True size of the frame from one camera
4. Arms behind ears and hair; removing glasses already worn
5. Realism on weak hardware
6. Making 3D models of frames
7. Training our own model: datasets and licences
8. Serving a billion users: device or server, cost, privacy law
9. Measured delay, camera to screen

(Sections are added below as each is done.)

---

## 1. Face tracking

Face tracking means: finding the face in each camera picture and working out where its
points are (eyes, nose bridge, ears) and how the head is turned, many times a second.
The glasses are then drawn at that place.

### 1.1 Google MediaPipe Face Landmarker (and ARCore Augmented Faces, which also gives a 468-point mesh)

What it is: three small neural networks in one file. A face finder (BlazeFace), a model
that puts 478 points on the face in 3D (468 face points plus 10 iris points), and a model
for 52 face expressions.

| Fact | Label | Source, date read |
|---|---|---|
| "Predict 478 3D facial landmarks, expression blendshapes, and facial transforms on-device across Web, Android, iOS, Python, and Flutter." In the browser it "Runs in your browser with WebAssembly." Input sizes: face finder 128 x 128, landmark model 256 x 256, numbers stored as float 16 | COMPANY | https://ai.google.dev/edge/mediapipe/solutions/vision/face_landmarker, 2026-12-10 23:48 (page last updated 2026-12-03) |
| Licence of the model files: "License: apache-2.0", "Stated as Apache License, Version 2.0 in the bundled upstream Google model-card PDFs". Apache 2.0 allows commercial use | The "LiteRT Community" page on Hugging Face, which says its files are "byte-identical" to Google's and summarises Google's model cards. Who runs that page was not checked by me, so treat as second-hand | https://huggingface.co/litert-community/MediaPipe-FaceLandmarker, 23:49 |
| Size of the whole bundle: "face_landmarker.task, 3.76 MB (3,758,596 B)", float16 weights | same | same |
| Accuracy (Face Mesh V2 model card, 15 September 2022, as summarised on that page): error 2.62% of the distance between the eyes while tracking, 3.24% when finding the face again, on 1,700 selfie pictures from 17 world regions; human annotators disagree with each other by 2.56%. Across skin types 1 to 6: 2.49% to 2.90% | same (second-hand summary of Google's model card; I could not read the card itself, see "Could not check") | same |
| Out of scope in the model card: "faces > 80° rotated / < 50% visible" | same | same |
| Speed, first version (468 points), from Google's own paper: full model (256 x 256) 2.5 ms on iPhone XS and 7.4 ms on Pixel 3; lightest model 0.7 ms and 2.6 ms; error 3.96% (full) to 5.29% (lightest) of eye distance. "The speed estimations are based on the TensorFlow Lite GPU framework" (so: phone graphics chip, 2019 phones) | PAPER, a CVPR 2019 workshop paper (per its arXiv page); arXiv 1907.06724 | https://arxiv.org/abs/1907.06724 and https://ar5iv.labs.arxiv.org/html/1907.06724, 23:48 to 23:49 |
| Jitter: the paper says single-frame models give "human-noticeable fluctuations, or temporal jitter"; they fix it with a "1 Euro filter" (a smoothing filter that smooths more when the head is still and less when it moves fast, to avoid lag) | PAPER, same | same |
| The newer "Attention Mesh" model "runs at over 50 FPS on a Pixel 2 phone" | PAPER, preprint arXiv 2006.10962 | https://arxiv.org/abs/2006.10962, 23:49 |
| ARCore Augmented Faces (Google's phone AR kit) gives "a center pose, three region poses, and a 468-point 3D face mesh" and works "without specialized hardware"; Google's page names "layering virtual glasses behind a specific part of the nose" as a use | COMPANY | https://developers.google.com/ar/develop/augmented-faces, 23:49 |

Large head turns (the weak point):

| Fact | Label | Source |
|---|---|---|
| One study compared MediaPipe, 3DDFA_V2 and OpenFace 2.0 against a motion-capture system. With a tolerated error of 10 degrees, MediaPipe failed past about 35 degrees of nodding (up or down) and about 30 degrees of turning left or right; 3DDFA_V2 stayed within 10 degrees up to 58 degrees of nodding and through the whole turning range. Mean errors at large angles: MediaPipe 11.00 degrees turning, 7.00 nodding; 3DDFA_V2 5.62 and 0.87 | PAPER, peer-reviewed (Sensors, 2022). Weak: ONE person, 24 trials, 2021-era MediaPipe, head angle computed by the authors from the points | https://pmc.ncbi.nlm.nih.gov/articles/PMC9502716/, 23:51 |

### 1.2 Apple ARKit face tracking (iPhone app only)

| Fact | Label | Source |
|---|---|---|
| "detects faces within 3 meters of the device's front camera". "Face tracking supports devices with Apple Neural Engine in iOS 14 and iPadOS 14 and requires a device with a TrueDepth camera on iOS 13 and iPadOS 13 and earlier" | COMPANY | https://developer.apple.com/documentation/arkit/arfacetrackingconfiguration (read as its data file .../tutorials/data/documentation/arkit/arfacetrackingconfiguration.json), 23:49 |

JUDGEMENT: ARKit works only inside an iPhone app, not on a website, and only on iPhones
from the ones with a "Neural Engine" (Apple's AI chip) onward. It is free with Apple's
tools. No published speed or accuracy number was found by me on Apple's page.

### 1.3 3D face model fitting (3DMM: a statistical 3D head shape that is bent to match the photo)

| Way | Speed (published) | Licence | Label, source |
|---|---|---|---|
| 3DDFA_V2 (ECCV 2020) | "about 1.35ms/image on CPU" for the shape numbers; face finding "15ms for a 720p image"; whole thing tested on "13-inch MacBook Pro (i5-8259U CPU @ 2.30GHz)", no graphics card | "MIT license" (allows commercial use) | COMPANY (author's own GitHub page), https://github.com/cleardusk/3DDFA_V2, 23:49. Its repository has a "bfm" folder (a 3D face base model it depends on) whose own licence was not checked by me |
| FLAME head model (Max Planck) | not a tracker; a head shape used by DECA, EMOCA, SMIRK | FLAME 2017, 2019, 2020, 2023: "non-commercial scientific research" only; "Any other use, in particular any use for commercial ... purposes is prohibited", and it forbids using it "to train methods/algorithms/neural networks/etc. for commercial" use. Only "FLAME 2023 Open" is under a Creative Commons Attribution licence (commercial use allowed) | COMPANY (licence page), https://flame.is.tue.mpg.de/modellicense.html, 23:50 |
| DECA (SIGGRAPH 2021) | not published on its page | "available for non-commercial scientific research purposes" | https://github.com/yfeng95/DECA, 23:50 |
| EMOCA (CVPR 2022) | not published on its page | "available for non-commercial scientific research purposes" | https://github.com/radekd91/emoca, 23:50 |
| SMIRK (CVPR 2024) | not published on its page | code "MIT license", but its install "includes downloading the FLAME model. This requires registration", so the FLAME limits apply | https://github.com/georgeretsi/smirk, 23:50 |
| Google GNM Head (released 2026) | a head shape model, not a tracker | "released under the Apache 2.0 permissive license suitable for both non-commercial and commercial applications"; has eyeballs, teeth, tongue | COMPANY, https://github.com/google/GNM, 23:50 |

### 1.4 What this means for us (JUDGEMENT)

- For the web and cheap phones, MediaPipe Face Landmarker is the only option found that
  is at once free for commercial use, small (3.76 MB), runs in a browser, and is
  measured by its maker. Its weak points are large head turns and jitter, both written
  by Google itself; a single study shows failure from about 30 degrees of turn.
- 3DDFA_V2 is better at large angles in that one small study and is MIT, but it is a
  research code in Python, not a web product, and its speed was measured on a laptop
  processor, not a cheap phone.
- DECA, EMOCA and older FLAME are not allowed for a commercial product. FLAME 2023 Open
  and Google GNM Head are the two head models found that are allowed.
- Not found by me: any published jitter number in millimetres, or any published test of
  any tracker on a cheap Android phone (under about 150 dollars) in a browser.

---

## 2. Running in a browser or on a cheap phone

Words used: WebAssembly (WASM) = a way to run fast compiled code inside a web page, on the
main processor. SIMD = doing several number operations in one step ("128-bit SIMD operations", per caniuse). Threads = using
several processor cores at once. WebGL 2 = the older way a web page uses the graphics
chip. WebGPU = the newer, faster way. "In-app browser" = the web window inside Instagram,
Facebook and similar apps.

### 2.1 How many browsers support each piece

Source for all four rows: caniuse.com's own data files (the "usage_perc_y" number: the
share of world browser use whose browser VERSION supports the feature; where caniuse gets
its usage figures was not checked by me), read
2026-12-10 23:52 to 23:55 from https://raw.githubusercontent.com/Fyrd/caniuse/main/features-json/
(`wasm-simd.json`, `wasm-threads.json`, `webgl2.json`, `webgpu.json`). Label: COMPANY
(caniuse is a data site, not a browser maker; I treat it as the standard reference).

| Feature | Share of world browser use with support | First iPhone (Safari) version |
|---|---|---|
| WebAssembly SIMD | 96.75% | iOS 16.4 |
| WebAssembly threads | 97.14% | iOS 14.5 |
| WebGL 2 | 97.26% | iOS 15.0 |
| WebGPU | 86.74% full, 3.25% partial | iOS 26.0 |

The big catch, for WebGPU: caniuse marks Chrome on Android as supported, but Google's own
post says it is on by default only "on devices running Android 12 and greater powered by
Qualcomm and ARM GPUs. Support will gradually expand ... including those running on
Android 11 in a near future" (COMPANY, Chrome 121 post, January 2024,
https://developer.chrome.com/blog/new-in-webgpu-121, read 23:54). So the browser counts say
nothing about which phones' graphics chips really run it. JUDGEMENT: for cheap phones,
WebGPU cannot be the only path; WASM and WebGL 2 must be the base.

Threads have a condition: "To use shared memory your document must be in a secure
context and cross-origin isolated" (COMPANY, MDN, Mozilla's reference,
https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SharedArrayBuffer,
23:55). "Cross-origin isolated" means the web site must send two special headers. JUDGEMENT:
a try-on placed inside a shop's page by a script tag may not be able to set those
headers on the shop's site; then it runs on one core only.

### 2.2 Speed of each way, as published

| Fact | Label | Source |
|---|---|---|
| WASM with SIMD is "1.7-4.5X" faster than plain WASM, and threads give "another 1.8-2.9X speedup on top of that"; measured in Chrome on BlazeFace (Google's face finder) and other models. The per-device table is a picture on the page and was not read by me. Mobile threads were "still a work-in-progress" then | COMPANY (Google, TensorFlow blog, 2 September 2020; old) | https://blog.tensorflow.org/2020/09/supercharging-tensorflowjs-webassembly.html, 23:55 |
| ONNX Runtime Web (Microsoft's engine for running models in a page): WASM "Use it for very small models or environments where GPU is not available"; WebGPU "Use it when the device has a decent GPU"; WebGL "designed to run models using GPU on older devices that do not support WebGPU"; WebNN "not supported by default in browsers" | COMPANY | https://onnxruntime.ai/docs/tutorials/web/performance-diagnosis.html, 23:55 |
| MediaPipe Face Landmarker in a page "Runs in your browser with WebAssembly" | COMPANY | Google's guide, section 1 |
| The owner's laptop (Intel i7-1355U, Intel UHD graphics, no separate graphics card) ran both Warby Parker's and Fittingbox's live try-on in Chrome | SEEN (owner) | `docs/02` section 5 |

Not found by me: a published speed of MediaPipe Face Landmarker (or any face tracker) in
a browser on a cheap Android phone. Google's 2020 browser tables are pictures, and on
old phones and models.

### 2.3 In-app browsers (Instagram, Facebook) and the camera

| Fact | Label | Source |
|---|---|---|
| iPhone: since iOS 14.3, "navigator.mediaDevices.getUserMedia can now be exposed to WKWebView applications" (WKWebView = the web window an iPhone app embeds); "automatically exposed if the embedding application is able to natively capture either audio or video" | COMPANY (WebKit, Apple's browser engine team) | https://webkit.org/blog/11353/mediarecorder-api/, 23:54 |
| Android: the app that embeds the web window must answer the page's camera request; "If this method isn't overridden, the permission is denied" | COMPANY (Android reference, `WebChromeClient.onPermissionRequest`) | https://developer.android.com/reference/android/webkit/WebChromeClient, 23:55 |
| Fittingbox says links opened inside Instagram, Facebook, X or Snapchat cannot use the camera; on iPhone, "Local photo only" | COMPANY (Fittingbox help) | `docs/03`, "Where Fittingbox itself says it fails" |

JUDGEMENT: inside an in-app browser, camera access is decided by Instagram's or
Facebook's own code, not by us. No web try-on can fix that alone. The way round it, used
by Fittingbox, is a photo mode, or a button that opens the real browser.
NOT VERIFIED by me: whether Instagram's in-app browser on a current iPhone gives the
camera today (the WebKit rule says it could, Fittingbox says it does not).

### 2.4 Native app options

- MediaPipe Face Landmarker also runs inside Android and iPhone apps (same model; Google's
  guide has Android, iOS, Python and Flutter code). COMPANY, section 1.
- ARKit (iPhone only) and ARCore Augmented Faces (Android). COMPANY, section 1.
- JUDGEMENT: an app gets the camera without the in-app browser problem and can use the
  phone's AI chip, but each shop must ship our code inside its app. Fittingbox does not
  support that for Android at all (`docs/03`).

---

## 3. True size of the frame on the face, from one ordinary camera

The problem: one camera picture has no scale. A small face near the camera looks like a
big face far away. To show a 140 mm frame at its true size, the program must know the
face's size in millimetres. PD (pupillary distance) = the distance between the two pupils,
the usual number for this.

### 3.1 The iris-diameter method (no extra object, works on any camera)

| Fact | Label | Source |
|---|---|---|
| "the horizontal iris diameter of the human eye remains roughly constant at 11.7±0.5 mm across a wide population". Distance from the camera found from the iris size and the camera's focal length | COMPANY (Google Research blog, August 2020) | https://research.google/blog/mediapipe-iris-real-time-iris-tracking-depth-estimation/, 23:48 |
| Tested against the iPhone 11 depth sensor on "over 200 participants": "mean relative error of 4.3% and standard deviation of 2.4%"; with glasses on "4.8% (standard deviation 3.1%)"; contact lenses not accounted for; not tested on eye diseases | COMPANY (same) | same |
| It needs the camera's focal length (lens setting), "obtained using camera capture APIs or directly from the EXIF metadata" | COMPANY (same) | same |

JUDGEMENT (my arithmetic, not a published number): 0.5 mm spread on 11.7 mm is about 4%
from one person to the next. On a pupil distance of about 62 mm that is about 2.6 mm,
which matches the 4.3% Google measured for distance (the 62 mm is the mean pupil
distance in the Cureus study in 3.2). The method needs the camera's focal length. Whether
a web page can read it from the browser was not checked by me; if it cannot, the focal
length must be guessed, and how much error that adds was not found by me.

### 3.2 Phone apps that measure PD, tested against an optician's instrument

| Fact | Label | Source |
|---|---|---|
| 44 people, iPhone apps against a digital pupillometer (the optician's instrument): Eye Measure and Warby Parker apps had mean absolute error 0.51 mm; PDCheck AR 1.375 mm. Warby Parker's app was closest most often. Weak: one examiner, one clinic | PAPER, peer-reviewed (Cureus, 2023) | https://pmc.ncbi.nlm.nih.gov/articles/PMC10389117/, 23:56 |
| 40 students: the Eye Measure app gave "significantly smaller distance IPD measurements than other methods", yet the error stayed within the ISO tolerance (prism under 0.33 diopter); "mobile App can be efficiently used for screening purposes", with caution for complex cases | PAPER, peer-reviewed (Clinical Optometry, 2024) | https://www.dovepress.com/a-comparative-analysis-of-interpupillary-distance-measurement-techniqu-peer-reviewed-fulltext-article-OPTO, 23:57 |
| Whether Warby Parker's app uses the iPhone's Face ID depth camera (TrueDepth) | NOT VERIFIED: its help page refused me (403); search summaries say it does and needs iPhone X or later | see `skipped-and-why.md` |

JUDGEMENT: these are iPhone apps, used still, with care. They say nothing about a web
page on a cheap Android phone while the head moves.

### 3.3 A card (or other object of known size) held to the face

| Fact | Label | Source |
|---|---|---|
| Fittingbox's own patent: a gauge such as "a credit card for example"; if it is held level with the eyes without touching the face, "Users in general make a centering error of about one centimeter, this being too imprecise"; with ordinary cameras "pixel errors represent several millimeters". Its own method "guarantees a precision of 0.5 mm" (the patent's claim) | COMPANY (patent US10201273B2, Fittingbox, priority 2013) | https://patents.google.com/patent/US10201273, 23:57 |
| Fittingbox pulled its "Automatic size guarantee" in July 2025 for "performance issues on user detection"; its size feature used the shopper's chosen gender until December 2026 | COMPANY | `docs/03` |

Not found by me: an independent, published accuracy test of the card method.

### 3.4 Depth sensors (iPhone Face ID camera, LiDAR)

| Fact | Label | Source |
|---|---|---|
| Google measured the iPhone 11 front depth sensor's error as "< 2% for distances up to 2 meters, using a laser ranging device" | COMPANY | Google Research iris blog, above |
| iPhone 14 Pro with 3D scan apps, phone on a tripod, person turned 360 degrees, against a clinical 3dMD scanner: mean surface distance 1.46 to 1.66 mm; 15 people; scale set with Lego bricks glued to the face | PAPER, peer-reviewed (Journal of Clinical Medicine, MDPI, 2024) | https://www.mdpi.com/2077-0383/13/22/6678, 23:57 |
| ARKit face tracking needs a TrueDepth camera on iOS 13 and earlier; from iOS 14 any iPhone with Apple's Neural Engine | COMPANY | Apple, section 1.2 |

JUDGEMENT: depth sensors give true scale but only on iPhones (and some tablets), and only
in an app. Most cheap Android phones have no front depth sensor. Not a base for "any
device".

### 3.5 What this means (JUDGEMENT)

- No way found gives true size to within 1 mm on any device, from a web page, with no
  object, while the head moves. The best published numbers (0.5 mm) are from iPhone apps
  used carefully, or from a patent's own claim.
- The iris method is free and works on every camera, but carries about 4% error from
  person to person by its nature, plus an unknown error from not knowing the focal length
  in a browser.
- Fittingbox itself pulled its automatic size feature in 2025. This is an open problem,
  not a solved one.

---

## 4. Arms behind ears and hair (occlusion), and removing glasses already worn

Occlusion = hiding the parts of the virtual frame that should be behind something real
(the ear, hair, a hand).

### 4.1 Ways to hide the arms behind the head, ears and hair

| Way | Fact | Label | Source |
|---|---|---|---|
| An invisible 3D head ("occluder"): a hidden head shape drawn only into the depth buffer, so the arms behind it disappear | Snap's eyewear template: "Mask head sides: Adds a 3D mask that will improve the occlusion of the glasses especially with hair and ears"; also "Hand Occluder: Use hand segmentation to occlude the glasses when hands are in front" | COMPANY (Snap Lens Studio 4.55.1 docs) | https://developers.snap.com/lens-studio/4.55.1/references/templates/object/Try-On/eyewear-try-on, 23:59 |
| Hair cut-out by a neural network (segmentation = marking each pixel as hair or not) | Google's hair model: 512 x 512 input, IOU (overlap with the true hair area) 81.0%, 5.7 ms on iPhone XS and 19 ms on Pixel 3; small model 256 x 256, 80.2%, 1.9 ms and 6 ms; on the phone's graphics chip | PAPER (Google, 2019), arXiv 1907.06740; where it was published was not checked by me | https://ar5iv.labs.arxiv.org/html/1907.06740, 23:59 |
| Same, today's MediaPipe models | Average time on a Pixel 6 for the whole task: HairSegmenter 57.90 ms on the processor, 52.14 ms on the graphics chip; multi-class model (hair, face skin, body skin, clothes, accessories) 217.76 ms and 71.24 ms | COMPANY (Google) | https://ai.google.dev/edge/mediapipe/solutions/vision/image_segmenter, 23:59 |

JUDGEMENT:
- At 30 frames a second each frame has about 33 ms. Google's current hair model alone
  takes 52 to 58 ms on a Pixel 6, so it cannot run on every
  frame next to the face tracker on a cheap phone. It would have to run on fewer frames,
  at a smaller size, or not at all.
- Google's pages call the 478 points a face mesh and name no ear points (I did not view
  the full point map, so NOT VERIFIED). If there are none, where the ear is, and how the
  arm rests on it, must be guessed from the head shape.
- The owner's own test (`docs/02`, 4.1 and 4.2): Warby Parker draws the arm on top of
  the hair; Fittingbox hides it behind the ear and hair. So a working answer exists in a
  product; which way Fittingbox uses is not published.

### 4.2 Removing the shopper's own glasses

| Fact | Label | Source |
|---|---|---|
| Fittingbox: removal fails when "frames not being properly detected (especially rimless frames)" or when "not facing the camera directly"; it is a paid option | COMPANY | `docs/03` |
| Snap's template: "Glasses Removal: ... detects glasses in the frame and will produce a new image without them ... currently will target regular glasses (not shaded)" | COMPANY (Snap) | Snap page above |
| Perfect Corp launched "GenAI-Powered Glasses Removal" in real time (October 2026) | PRESS | `docs/02` section 4.3 |
| Research, single photos: removes glasses AND their shadows, trained on synthetic faces (438 scanned people wearing 21 artist-made 3D glasses). Its own limits: "does not perform well on images with extreme head pose or eyeglasses with colored lenses"; "A large head pose often results in extreme lens distortion". No speed given in the parts I read | PAPER, peer-reviewed (CVPR 2022), arXiv 2203.10474 | https://ar5iv.labs.arxiv.org/html/2203.10474, 23:58 |
| Research, video (Google authors, August 2026): "inference speed of 27.68 FPS"; failure cases: "incomplete removal of eyewear", "residual shadows cast by the frames", "minor iris deformation", "refraction undercorrection" (the face seen through strong lenses is not fully corrected); at near-profile views they rely more on the generator | PAPER, preprint arXiv 2608.20212 | https://arxiv.org/abs/2608.20212 and https://arxiv.org/html/2608.20212, 23:58 to 23:59 |

What the papers did not say: on which hardware the 27.68 FPS was measured. My search of
the full text found no device name. The model uses DINOv2 (a large image model), so it is
not a phone model. JUDGEMENT: real-time glasses removal on a cheap phone in a browser was
not found by me; the published real-time result is a research model on unnamed (likely
server) hardware.

### 4.3 What this means (JUDGEMENT)

- Hiding the arms: an invisible head shape is cheap and is what Snap uses; adding a
  hair mask costs 50 ms or more per frame on a Pixel 6 with Google's current model. On
  cheap phones a hair mask every frame is not affordable with the published models.
- Removing worn glasses: everyone names the same failures (rimless, tinted lenses,
  turned head, strong lenses). It is a separate hard problem. A product could instead
  ask the shopper to take glasses off, which is what Lenskart's site does (`docs/02`).

---

## 5. Realism on weak hardware

Words: PBR (physically based rendering) = drawing materials (metal, plastic, glass) by
the real rules of light, so they look right in any light. Light estimation = working out,
from the camera picture, where the room's light comes from and what colour it is.
Ray tracing = following light rays one by one; gives true reflections, but costly.

### 5.1 Estimating the room's light from the camera

| Way | Fact | Label | Source |
|---|---|---|---|
| Neural network that reads the light from the face itself (Google, 2020) | "Our lighting inference runs in real-time on a mobile device (CPU: 27.5 fps, GPU: 94.3 fps on a Google Pixel 4 smartphone)" (about 36 ms on the processor, 11 ms on the graphics chip). Trained on 70 people photographed in a "light stage" (a sphere of 331 lights). Fails when no face is found, with "a saturated pink hat", and with unnatural colour balance; "assumes distant illumination" | PAPER, arXiv 2008.02396 (where it was published was not confirmed on a page I opened) | https://arxiv.org/html/2008.02396, 2026-12-11 00:00 |
| Apple ARKit | "ARKit uses the detected face as a light probe to estimate the directional lighting environment in the scene" (iPhone app only) | COMPANY | https://developer.apple.com/documentation/arkit/ardirectionallightestimate (read as its data file), 00:00 |
| Snap eyewear template | "Light Estimation: The Dynamic Environment map generates an environment map in real time from some input—usually the Device Camera Input"; also "Blur Noise Estimation" copies the camera's blur and noise onto the glasses so they blend in | COMPANY | Snap page, section 4 |

JUDGEMENT: Google's model is not published as a free model that I found, and its training
data needs a light stage (special hardware owned by few labs). Snap's and Apple's work
only inside their own apps. A free, commercial-use light-from-face model for the web was
not found by me.

### 5.2 Shadows of the frame on the face

| Fact | Label | Source |
|---|---|---|
| Fittingbox's patent: "To render soft shadow in real-time we use the Variance Soft Shadow Mapping algorithm" (a known real-time shadow method, Yang et al. 2010); the patent also says the parts are separated "to allow a fast and reliable client-server implementation on systems with limited computational capabilities (e.g. on web clients and mobile devices)" | COMPANY (patent US10042188B2, Fittingbox) | https://patents.google.com/patent/US10042188, 00:01 |
| In Fittingbox's product, shadows are only in the paid "Premium Experience" option | COMPANY | `docs/03` |
| The owner's tests: no shadow of the frame on the face was seen in Warby Parker or Fittingbox | SEEN (owner), JUDGEMENT from stills | `docs/02` section 5 |

Not found by me: a published speed cost of frame shadows on a phone.

### 5.3 Lenses: reflections and refraction (the bending of what is seen through the lens)

| Fact | Label | Source |
|---|---|---|
| Fittingbox patent: rendering of a prescription lens "according to the refraction of the ophthalmic lens and of a depth map of the initial image" (priority 2018) | COMPANY (patent US11494989B2) | https://patents.google.com/patent/US11494989, 00:01 |
| Research system for prescription glasses that models "refraction, reflection, and shading" (Zhang et al., IEEE Computer Graphics and Applications, 2017); no speed in the news page I read | PRESS (IEEE Computer Society news about the peer-reviewed paper) | https://www.computer.org/publications/tech-news/research/optical-computer-graphics-virtual-tryon-for-eyeglasses-lenses, 00:01 |
| Snap ray tracing (true reflections): supported only on iPhone 11 to 16 and flagship Android (Samsung S20 to S25, Pixel 6 to 9, OnePlus 8 to 13); "Camera Kit Web: not supported"; Camera Kit Mobile "Supported on iOS only"; "increased performance cost" | COMPANY | https://developers.snap.com/lens-studio/features/graphics/raytracing/raytracing-guide, 00:00 |

### 5.4 What this means (JUDGEMENT)

- Shown running live on phones, by published numbers: light from the face (Google,
  Pixel 4, 11 ms on the graphics chip). Ray-traced reflections exist only on flagship
  phones, and Snap does not offer them on the web at all.
- For cheap phones and the web, realism must come from cheap tricks: a fixed set of
  reflection pictures tinted by the estimated light, a soft shadow drawn from the head
  shape, and the camera's blur and noise copied onto the frame (as Snap does). The cost
  of each on a cheap phone was not found published; it must be measured by us.
- No published, independent test of "would a viewer mistake it for a photo" was found
  for any live glasses try-on.

---

## 6. Making 3D models of frames

Every frame in the shop needs a 3D model. With thousands of frames, the time and cost per
frame decide whether the product can scale.

### 6.1 Products (what a company sells)

| Way | Fact | Label | Source |
|---|---|---|---|
| Fittingbox "Basic": AI from 2 photos | "2 pictures ... the digitization process is powered by Artificial Intelligence"; "less 1 minute to get the frame ready". Its own warning: "We cannot ensure quality rendering for thin-framed or rimless glasses, sports-style frames, or images with strong reflections or shadows"; "3D From Photo is an automatic digitization ... that create basic renderings"; exports "not available" | COMPANY | https://fittingbox.com/en/digital-frames/3d-digitization and https://fittingbox.com/en/digital-frames/3d-digitization/3d-from-photo, 00:02 |
| Fittingbox "Standard" and "Premium": frames shipped to its studios (Miami, Toulouse), shot in its patented "StudioBox" | "usually requires 3 weeks after reception of the frames"; "5.000 frames per month in average" | COMPANY | same |
| Price, all three levels | "Price of digitization can vary from €9 to €250 per frame depending on the level of quality" | COMPANY | same |
| Perfect Corp | creates 3D eyewear "using three product images" (February 2021); "AI-powered 2D Image to 3D Virtual SKU Creation" (January 2023) | NOT VERIFIED (search results only; the press releases were not opened by me) | businesswire.com releases of 2021-02-09 and 2023-01-05 |
| Auglio | "SEMI-3D" ultra-light, AI-made from product photos, and photorealistic models | COMPANY | `docs/03` |

No product page I read gives an accuracy in millimetres for its 3D frames.

### 6.2 Research

| Paper | What it does | Numbers | Label, source |
|---|---|---|---|
| "Breaking the Sub-Millimeter Barrier: Eyeframe Acquisition from Color Images" (Guzmán and Agudo, February 2026, "Accepted to CAI 2026") | Measures the lens outline of a frame (for cutting lenses) from several colour pictures taken in an "InVision system" (a fixed capture station), with frame cut-out and depth estimation | The abstract says "competitive measurements"; it gives no millimetre number in the abstract. It is for optician measurement of the lens shape, not a full 3D model for try-on | PAPER, preprint (accepted to a conference), https://arxiv.org/abs/2602.16281, 00:01 |
| "Mesh deformation-based single-view 3D reconstruction of thin eyeglasses frames with differentiable rendering" (arXiv 2408.05402; search results say it appeared in the journal Graphical Models in October 2024, NOT VERIFIED by me) | Bends a template frame to match ONE photo | Notes frame parts are "usually less than 5 mm" thick, which breaks ordinary 3D scanning. Tested on a synthetic set of "six types of eyeglasses frames with nine different sizes" and 4 real frames. Its limit: "it can only reconstruct surfaces with fixed topology"; a bridge of a different shape "cannot recover ... well". Run on an RTX 2070 graphics card | PAPER, arXiv 2408.05402 (preprint copy read), https://arxiv.org/html/2408.05402v1, 00:01 |

### 6.3 From CAD files

Not found by me: a published account of how many frame makers can supply CAD files
(their design files), in what form, or how much work it takes to turn them into try-on
models. JUDGEMENT: CAD files are exact in size but usually lack the finish (colour,
gloss, pattern) needed for realism, and many small brands may not have them; this must
be asked of makers.

### 6.4 What this means (JUDGEMENT)

- The cheap and fast way (AI from 2 photos, under a minute) is the one its own seller
  says fails on thin, rimless, sports frames and on photos with reflections: exactly the
  frames that look most fake.
- The good way costs up to €250 a frame and 3 weeks, and needs the physical frame.
- A 3D frame accurate in millimetres from ordinary product photos is NOT shown by any
  source I read. This is a real open gap, and it matters for "true size" (section 3).

---

## 7. Training our own model: datasets, licences, synthetic data

Synthetic data = training pictures made by a computer (rendered 3D faces), not photos of
real people. Their labels (where each point is) are exact, and no real person's face or
licence is involved.

### 7.1 Datasets and whether a company may use them

| Dataset | What it has | Commercial use? | Label, source, date read |
|---|---|---|---|
| 300-W (face points) | about 600 in-the-wild faces with 68 points; the standard test | NO: "The data are provided for research purposes only. Commercial use (i.e., use in training commercial algorithms) is not allowed." | COMPANY (Imperial College page), https://ibug.doc.ic.ac.uk/resources/300-W/, 00:03 |
| CelebA | 202,599 celebrity faces, 5 points, 40 tags (one tag is "eyeglasses") | NO: "available for non-commercial research purposes only"; "not to ... exploit for any commercial purposes, any portion of the images and any portion of derived data" | COMPANY (CUHK page), https://mmlab.ie.cuhk.edu.hk/projects/CelebA.html, 00:03 |
| FFHQ (NVIDIA) | 70,000 faces, "good coverage of accessories such as eyeglasses, sunglasses" | NO for the dataset: "Creative Commons BY-NC-SA 4.0" ("non-commercial purposes"); business use only through "NVIDIA Research Licensing" | COMPANY, https://github.com/NVlabs/ffhq-dataset, 00:03 |
| Microsoft Face Synthetics | 100,000 rendered faces, 512 x 512, 70 points, face-part labels | NO: "can be used for non-commercial research" | COMPANY, https://github.com/microsoft/FaceSynthetics, 00:02 |
| FLAME head model and its data | 3D head shapes | NO for FLAME 2017 to 2023 (also forbids training networks for commercial use); YES for "FLAME 2023 Open" (Creative Commons Attribution) | COMPANY, section 1.3 |
| Google GNM Head | 3D head shape model with eyes, teeth | YES: Apache 2.0, "suitable for both non-commercial and commercial applications" | COMPANY, section 1.3 |
| MeGlass (glasses on faces) | faces with and without glasses; "All the face images are selected and cleaned from MegaFace" | The repository says "MIT license", but the pictures come from MegaFace, whose own terms I did not check: NOT VERIFIED for commercial use | COMPANY (GitHub), https://github.com/cleardusk/MeGlass, 00:03 |
| Synthetic glasses-on-faces set of the CVPR 2022 removal paper | 438 scanned people, 21 artist-made 3D glasses, many lights | No licence is named on its page, so the page gives no permission for commercial use (JUDGEMENT on the page as read) | COMPANY (GitHub), https://github.com/StoryMY/take-off-eyeglasses, 00:03 |
| Google's own Face Mesh training data | "around 30K in-the-wild mobile camera photos" plus synthetic renders | Not released (the paper describes it, it is not offered) | PAPER, arXiv 1907.06724 |

JUDGEMENT: every big real-face landmark and face dataset I checked forbids commercial use.
So "train our own model" cannot be done on the usual public datasets.

### 7.2 Synthetic faces instead of real ones: does it work on real faces?

| Fact | Label | Source |
|---|---|---|
| Microsoft trained face-point and face-part models on rendered faces only. On the 300-W test (error as % of eye distance, lower is better): trained on synthetic 3.09 (common faces) and 4.86 (hard faces); the same method trained on real 300-W data 3.37 and 5.77. "training with synthetic data leads to better results, even when comparing to a model trained on real data" | PAPER, peer-reviewed (ICCV 2021), arXiv 2109.15102 | https://ar5iv.labs.arxiv.org/html/2109.15102, 00:03 |
| The catch 1: without "label adaptation" (a small extra step that maps the synthetic labels to the human-drawn style, trained on the real dataset's labels), synthetic scores were much worse: 5.61 and 8.43 | PAPER, same | same |
| The catch 2: cost. 100,000 images "took 48 hours to render using 150 NVIDIA M60 GPUs"; the faces use "a comprehensive library of hand-crafted assets" (artist-made skin, hair with "over 100,000 strands", clothes); "It requires considerable expertise and investment" | PAPER, same | same |
| Google's Face Mesh also mixed synthetic renders into training (for the depth of each point) | PAPER, arXiv 1907.06724 | section 1 |
| The 2022 glasses-removal paper trained on synthetic faces wearing 3D glasses and needed a "cross-domain" step because "the network still cannot generalize well to real images due to the gap between the synthetic and real domain" | PAPER, peer-reviewed (CVPR 2022) | https://ar5iv.labs.arxiv.org/html/2203.10474 |

### 7.3 What this means (JUDGEMENT)

- Synthetic data is the proven way round licence limits for face points: Microsoft's
  peer-reviewed result shows it can match or beat real data. But it needs a large set of
  artist-made faces, hair and lights, and a big render budget.
- A commercial-safe base exists: Google GNM Head (Apache 2.0) or FLAME 2023 Open for the
  head shape, and our own 3D frames for glasses. The skin, hair and lighting assets would
  have to be made or bought with commercial rights.
- Even with synthetic training, a small set of real, consented test faces is needed to
  measure the result honestly. Collecting that is a privacy matter (section 8).
- Not found by me: any public, commercially usable, real-face dataset with glasses,
  ears and hair labelled for occlusion.

---

## 8. Serving a billion users: device or server, cost, privacy law

Note: the session's web search limit ran out at 00:05 while this question was being
worked. After that only pages with known addresses could be read. This section is thinner
than the others because of it.

### 8.1 What must run on the shopper's device, and what on servers (JUDGEMENT, from the facts above)

- On the device: face tracking (2.5 to 7.4 ms per frame on 2019 phones, section 1), the
  drawing of the frame, and any light estimate. Sending 30 pictures a second to a server
  and back adds a network round trip to every frame and costs server time per user, so a
  live try-on for a billion people cannot depend on a server per frame. Fittingbox's own
  patent splits the work "to allow a fast and reliable client-server implementation on
  systems with limited computational capabilities" (COMPANY, section 5.2), and its help
  asks for "a minimum bandwidth of 4 Mbps" (COMPANY, `docs/03`).
- On servers: only files (the model, the program, the 3D frames), served from a CDN
  (content delivery network: many servers near the users that keep copies of files).
  Plus the catalogue of frames and any making of 3D frames (section 6).
- Not found by me: a published measurement of server-side face tracking delay for try-on.

### 8.2 Sizes to download

| Item | Size | Label | Source |
|---|---|---|---|
| MediaPipe Face Landmarker model bundle | 3.76 MB (3,758,596 bytes) | COMPANY | Hugging Face LiteRT page, section 1 |
| Google's old browser face mesh package | "~3MB of weights" | COMPANY (2020) | https://blog.tensorflow.org/2020/03/face-and-hand-tracking-in-browser-with-mediapipe-and-tensorflowjs.html, read 2026-12-10 23:51 |
| MediaPipe web runtime (the WebAssembly program) | NOT FOUND: the size check failed (see `skipped-and-why.md`) | | |
| One 3D frame | NOT FOUND published by any vendor I read. Auglio sells an "ultra-light" kind (`docs/03`), which says size matters, but gives no number | | |

### 8.3 CDN prices found

| Fact | Label | Source |
|---|---|---|
| Amazon CloudFront "flat-rate" plans per distribution: Free $0, Pro $15, Business $200, Premium $1,000 a month, "No overage charges". Monthly data allowance: Free 100 GB; the paid plans show 50 TB, Premium "configurable up to 600TB for a new flat-rate price". The page's text merges repeated table cells, so which paid plan has exactly which allowance should be checked on the page itself. The pay-as-you-go price per GB was not in the page text I got | COMPANY | https://aws.amazon.com/cloudfront/pricing/, 2026-12-11 00:05 |
| Cloudflare: CDN plans Free $0, Pro "$20/mo billed annually", Business "$200/mo billed annually". Its R2 file storage: "Object storage without egress fees" (egress = data sent out to users), storage "$0.015 / GB-month". Its container service lists "Network Egress (NA/EU) $0.025 / GB" | COMPANY | https://www.cloudflare.com/plans/, 00:05 |

JUDGEMENT, my own arithmetic, for scale only: if one billion people each download the
3.76 MB model once, that is 3.76 million GB. At $0.025 per GB (Cloudflare's container
egress price, used only as a reference) that is about $94,000, about one hundredth of a
US cent per person; with storage that charges no egress, the transfer itself is listed
at $0. Repeat visits are cheaper because the browser keeps a copy. The frame files and
the runtime are not in this sum because their sizes were not found. The real limit at
this scale is not the CDN bill; it is the first wait on a slow phone network (section 9
and Fittingbox's own 4 Mbps advice).

### 8.4 Privacy law for face data

| Fact | Label | Source |
|---|---|---|
| Illinois (BIPA): a federal court dismissed a class action against Dior's sunglasses try-on (10 February 2023, Warmack-Stillwell v. Christian Dior). The law "excludes 'information captured from a patient in a health care setting' from the statute's definition of 'biometric identifier.' 740 ILCS 14/10"; the judge found the tool "facilitates the provision of a medical device that protects vision". The claims were about notice and consent before collecting, and a public retention and destruction policy | LAWYER (Hunton Andrews Kurth, law firm blog) | https://www.hunton.com/privacy-and-cybersecurity-law-blog/illinois-federal-court-rules-that-bipa-health-care-exemption-applies-to-sunglasses-virtual-try-on-tool, 00:05 |
| Against that: on 3 September 2024 the Illinois Appellate Court, First District, ruled that Gunnar Optiks must face a BIPA suit over "virtual try-on" for nonprescription sunglasses, because a person trying them on "isn't a 'patient' in a 'health care setting'". The suit said it "captured facial geometry scans ... without their consent" | PRESS (Bloomberg Law; the rest of the article is behind a login) | https://news.bloomberglaw.com/litigation/illinois-privacy-law-doesnt-apply-to-nonprescription-eyewear, 00:09 |
| Warby Parker asks for consent before its try-on: "use face-scanning tools ... to capture facial data points ... We do not store this data" | SEEN (owner's screenshot) | `docs/02` section 4.1 |
| India, Digital Personal Data Protection Act 2023 | NOT CHECKED from the law's text: the government page gave "404 Page not found", and searching was no longer possible | `skipped-and-why.md` |
| Whether processing only on the device (nothing sent, nothing stored) takes a try-on outside BIPA | NOT VERIFIED: none of the pages I could read answers it. The Illinois cases above were about tools said to "capture" face geometry; whether a scan that never leaves the phone counts as captured or collected was not found by me in a court's or lawyer's words | |

JUDGEMENT: the US eyewear case law is split (a federal court for the seller, a state
appeals court against it for nonprescription sunglasses). The safe design is consent
first (as Warby Parker does), processing on the device, nothing stored, and a written
retention and destruction policy. That reduces risk; whether it removes it is a lawyer's
question that this research could not settle.

---

## 9. Measured delay, camera to screen

End-to-end delay = the time from the moment light hits the camera to the moment the
picture with the glasses is on the screen. It is what "feels live" depends on.

### 9.1 What was found

| Fact | Label | Source |
|---|---|---|
| Not found by me: any published, independent measurement of camera-to-screen delay for a glasses try-on, in a browser or an app. The web search limit ran out before this question could be searched properly (see `skipped-and-why.md`), so this is a weak "not found" | | |
| `docs/02` section 9 records a search summary saying a 2026 MDPI review states that no independent measurement of the full delay exists. That review was NOT opened (only a search summary), so it is NOT VERIFIED | NOT VERIFIED | `docs/02` |
| Fittingbox: fits the frame on a face "in less than 400 milliseconds" (the start, not each frame) | COMPANY (vendor's claim) | `docs/02` section 4.2 |
| LiveMirror (clothes, not glasses; Nov 2026): a live mirror with a diffusion model on "one 16 GB consumer GPU": "The display runs at camera rate (25 FPS at 720p) while a new try-on arrives every 370-490 ms"; each shown frame is a warp of the latest generated one; the paper gives "a stage-by-stage latency budget" (not read by me in full) | PAPER, preprint, arXiv 2611.30461 | https://arxiv.org/abs/2611.30461, 2026-12-11 00:11 |

### 9.2 Times of single stages, as published (each on its own device; they do not add up to a measured total)

| Stage | Time | Device | Label, source |
|---|---|---|---|
| Face finding (BlazeFace short range) | 2.94 ms on the processor, 7.41 ms on the graphics chip | Pixel 6 | COMPANY, https://ai.google.dev/edge/mediapipe/solutions/vision/face_detector, 00:11 |
| Face points, 468 (first version) | 2.5 ms; 7.4 ms | iPhone XS; Pixel 3 (graphics chip) | PAPER, section 1 |
| Face shape numbers, 3DDFA_V2 | 1 to 2 ms, plus 15 ms face finding on a 720p picture | MacBook Pro, i5-8259U, no graphics card | COMPANY (author's GitHub), section 1 |
| Hair cut-out | 52.14 to 57.90 ms | Pixel 6 | COMPANY, section 4 |
| Light from the face | 10.6 ms (94.3 fps) graphics chip; 36 ms (27.5 fps) processor | Pixel 4 | PAPER, section 5 |
| Glasses removal (research) | 27.68 FPS (about 36 ms) | not named in the paper text I searched | PAPER, section 4 |

How Google keeps delay low in its own tools: in live mode the task "Automatically drops
incoming frames when busy so results stay current with low latency" (COMPANY, MediaPipe
guides, read 2026-12-10 23:48 and 2026-12-11 00:11).

### 9.3 How we could measure it ourselves (a method, not a result)

The browser gives per-frame times to a web page: `requestVideoFrameCallback` reports
`expectedDisplayTime` ("the time when the browser expects the frame to be visible") and,
for camera video, `captureTime` ("the time when the frame was captured") (COMPANY, MDN,
https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/requestVideoFrameCallback,
00:11). JUDGEMENT: the difference gives the part of the delay inside the browser. The
camera's own delay before `captureTime`, and the screen's delay after display, are not
in it; a high-speed phone video of a flashing light next to the screen would be needed
for the whole chain. Not tried.

### 9.4 What this means (JUDGEMENT)

- At 30 frames a second, each frame has 33 ms. Face finding plus face points fit easily
  on a 2019 to 2021 phone (under 10 ms published). Hair cut-out alone (52 ms on a Pixel 6)
  does not fit. Light estimation fits only on the graphics chip.
- "Fast enough to feel live" has no published number for glasses try-on that I found.
  Whoever measures and publishes it first, on cheap phones, has evidence nobody else has.

---

## What I could not check, and why

| What | Why | Effect |
|---|---|---|
| Google's Face Mesh V2 model card itself (the PDF) | The page script cannot read PDFs and WebFetch got no text from it | Face Mesh V2 accuracy and the "80 degrees" limit come from the Hugging Face summary, marked second-hand |
| Warby Parker's PD tool and whether it uses Face ID | warbyparker.com refused (403) | NOT VERIFIED |
| More peer-reviewed papers on PubMed Central and Springer | Both put up a bot check after a few pages | Fewer medical-journal sources on depth-camera accuracy |
| Illinois BIPA law text on ilga.gov | Connection timed out | Law firm page quoting it used |
| India's DPDP Act text | Government page empty, then "404 Page not found" | The Indian law is not covered here |
| GDPR text | eur-lex returned an empty page | Not covered |
| Bunny CDN prices, Ogletree law page, jsDelivr data | Network errors (SSL, certificate, name not found) | Fewer price and law sources |
| Questions 8 and 9 searched less than the others | The session's web search limit (shared by all agents) ran out at 2026-12-11 00:05 | Sections 8 and 9 rest on pages with known addresses; "not found" there is weaker than elsewhere |
| Speed tables in Google's 2020 TensorFlow.js blog posts | The tables are pictures, not text | Only the speed-up ranges are given |
| The per-GB pay-as-you-go price of AWS CloudFront | Not in the page text I got | Only the flat plans are given |
| Any hands-on test | This agent was for reading only | Every speed here is someone else's number on someone else's device |

Every row in `docs/research/skipped-and-why.md` dated 2026-12-10 23:49 to 2026-12-11
00:10 that says "for r4" is from this work.
