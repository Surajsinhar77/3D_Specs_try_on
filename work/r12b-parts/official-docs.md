# r12b part: official platform documents that set hard limits (section 3 of the brief)

Fork of r12b. Started 2026-12-11 10:58 (read from the clock). Stop by 11:42.
Only what the official pages say. Each page opened with `scripts/fetch_page.py`; saved copies
are in `work/pages/<site>/`.

**5.d1** On iPhone, the live camera picture must be marked "playsinline", or the video jumps to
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

**5.d2** Inside an Android app's web view (the web window inside an app), the camera is refused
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

**5.d3** Inside an iPhone app's web view, video plays full screen unless the app's makers switched
inline playing on; the try-on page cannot switch it on itself
- **Evidence:** Apple's page for WKWebViewConfiguration.allowsInlineMediaPlayback (WKWebView = the
  web window an iPhone app embeds): "A Boolean value that indicates whether HTML5 videos play inline
  or use the native full-screen controller." "When adding a video element to an HTML document on
  iPhone, you must also include the playsinline attribute." "The default value of this property is
  false for iPhone and true for iPad." So on iPhone both the page (playsinline, 5.d1) and the app
  (this setting) must allow it
- **Source:** https://developer.apple.com/documentation/webkit/wkwebviewconfiguration/allowsinlinemediaplayback
  read as its data file
  https://developer.apple.com/tutorials/data/documentation/webkit/wkwebviewconfiguration/allowsinlinemediaplayback.json
  (2026-12-11 11:01; saved
  `work/pages/developer.apple.com/apple-wkwebview-allowsinlinemediaplayback.html` and `.txt`)
- **Label:** COMPANY (the last sentence is JUDGEMENT)

**5.d4** Inside an iPhone app's web view, the app decides whether the page may use the camera; the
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

**4.d1** The browser can take the 3D drawing away from the page at any time (a "lost context"), and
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

**5.d5** Safari gives the camera only to pages on HTTPS, and (as written in 2017) only to a frame
inside a page when every frame up to the top page comes from the same secure site
- **Evidence:** WebKit, "A Closer Look Into WebRTC" (Safari 11, iOS 11): "Websites that wish to
  access capture devices need to meet two constraints. First, the document requesting the camera and
  microphone needs to come from a HTTPS domain." "Second, when a sub-frame requests a media capture
  device, the chain of frames leading to the main frame needs to come from the same secure origin."
  Whether later Safari versions relaxed the second rule (for example through the iframe "allow"
  attribute, 5.d7) was not checked by me
- **Source:** https://webkit.org/blog/7763/a-closer-look-into-webrtc/ (2026-12-11 11:03; saved
  `work/pages/webkit.org/webkit-closer-look-into-webrtc-7763.html` and `.txt`, text lines 44 to 47)
- **Label:** COMPANY

**5.d6** Safari lets only one tab use the camera at a time; when the shopper opens the camera in
another tab, the try-on's camera goes silent (black) without stopping
- **Evidence:** Same WebKit page: "to avoid unexpected capture, WebKit only allows one tab to
  capture video or audio at a time. Tabs already using capture devices will see their
  MediaStreamTracks silenced and receive the mute event when a new tab gains access." And when the
  user pauses the camera from Safari's icon: "WebKit will send silent audio and black video frames,
  and your website can present appropriate UI by listening for the mute and unmute events". So a
  try-on must watch for "mute" and tell the shopper, or it shows a frozen or black face (JUDGEMENT)
- **Source:** same page and saved copy, text lines 114 to 118
- **Label:** COMPANY (the last sentence is JUDGEMENT)

**5.d7** Safari's camera picture is 640x480 unless the page asks for more
- **Evidence:** Same WebKit page: "Let's say the 640×480 default resolution of the capture video
  track is not good enough. Continuing with the previous example, changing it dynamically can be
  done as follows: videoSender.track.applyConstraints({width: 1280, height: 720});". (The project's
  row 4.17: TryOnMe refused to start on a 640x480 camera; a try-on must work at 640x480 and ask for
  more only as a wish, not a demand. JUDGEMENT)
- **Source:** same page and saved copy, text line 105
- **Label:** COMPANY (the bracket is JUDGEMENT)

**5.d8** A try-on placed inside a shop's page as an iframe (a page from another site shown inside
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

**5.d9** On iPhone, opening the camera a second time (for example to change the picture size or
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

**6.d1** On iPhone in Low Power Mode, Safari draws a page at most 30 times a second, on purpose;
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

**5.d10** On iPhone a web page is killed and reloaded when it passes a memory limit that "varies by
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

**5.d11** Every browser on an iPhone is Safari's engine inside (outside the EU and Japan), so
Chrome on iPhone has Safari's camera and memory limits too
- **Evidence:** Apple's App Review Guidelines, 2.5.6: "Apps that browse the web must use the
  appropriate WebKit framework and WebKit JavaScript. You may apply for an entitlement to use an
  alternative web browser engine in your app. Learn more about these entitlements for the EU and
  Japan." So the blocks 5.d1, 5.d5 to 5.d7, 5.d9, 5.d10, 5.d12 and 6.d1 apply to Chrome, Firefox,
  Instagram's and every other app's web window on an iPhone, except where the EU or Japan rule is
  used (JUDGEMENT)
- **Source:** https://developer.apple.com/app-store/review/guidelines/ (2026-12-11 11:05; saved
  `work/pages/developer.apple.com/apple-app-review-guidelines.html` and `.txt`, text line 243)
- **Label:** COMPANY (the last sentence is JUDGEMENT)

**5.d12** On iPhone (iOS 15), taking a screenshot while the camera was on turned the camera picture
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

**5.d13** Safari had a separate limit on the memory of all drawing surfaces (canvases) of a page;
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

**1.d1** A face model run on a phone's graphics chip in the browser may compute with half-precision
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

**6.d2** The first run of a model in the browser's graphics path is slow, because its small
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

**6.d3** On a laptop on battery, Chrome's Energy Saver lowers the screen's refresh rate, so a
try-on gets fewer drawing turns a second and must not count on 60
- **Evidence:** Chrome for Developers, "What developers need to know about Chrome's Memory and Energy
  Saver modes" (Chrome 108): "When Energy Saver mode is enabled, Chrome conserves battery power by
  reducing the display refresh rate, affecting scrolling and animation fidelity and video frame
  rates." "if your site uses requestAnimationFrame() loops and assumes that exactly 16.67
  milliseconds will have elapsed between callbacks, your animations will run twice as slow when
  Energy Saver mode is enabled." "There is no dedicated web API to measure display refresh rate".
  The same page on Memory Saver: tab discards "are almost identical to page reloads", so a try-on
  left in a background tab may be thrown away and must start again cleanly. Together with 6.d1
  (iPhone Low Power Mode, 30 a second), speed tests must name the power mode (JUDGEMENT)
- **Source:** https://developer.chrome.com/blog/memory-and-energy-saver-mode (2026-12-11 11:07;
  saved `work/pages/developer.chrome.com/chrome-memory-energy-saver.html` and `.txt`, text lines
  114, 171 to 180)
- **Label:** COMPANY (the last sentence is JUDGEMENT)

**1.d2** Google's own face-mesh model (the free one most web try-ons can use) is written down by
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

**7.d1** Google publishes how far its face points are off, as a share of the eye distance: 2.62%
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

**5.d14** Even where the browser has WebGPU, Chrome may switch it off for a given graphics chip,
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

**7.d2** Safari has a built-in fake camera for tests, so camera code can be tested without a face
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

**5.d15** The try-on's files (model, code, frame models) are downloaded again for every shop site:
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

**5.d16** Safari deletes a site's stored files (including a model kept in the browser's storage)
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

**5.d17** Most people refuse a permission prompt that appears before they did anything, and a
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

**6.d4** Phones keep full speed only for a short time, then slow down when hot; Android tells apps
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

**5.d18** On computers whose graphics chip Chrome does not accept, 3D drawing in the page will soon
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

## Skipped (part of section 3), with the reason

- MDN getUserMedia page (secure context, error names such as NotAllowedError, NotReadableError,
  OverconstrainedError, "ideal" and "exact" settings): not read. `fetch_page.py` failed twice at
  10:59 and 11:00 with "getaddrinfo failed" (the name lookup failed on this PC), although PowerShell
  resolved the name at 10:59. Error names therefore come from no official page in this part.
- W3C Media Capture and Streams specification: the editor's copy at w3c.github.io failed the name
  lookup (11:01); the w3.org/TR copy is disallowed by w3.org's robots.txt (11:02). Not read.
- Khronos WebGL wiki "HandlingContextLost": disallowed by khronos.org's robots.txt (10:59). The
  WebGL specification at registry.khronos.org was read instead (block 4.d1).
- Apple's archived "Safari Web Content Guide" (old iOS resource limits) and "Device-Specific
  Considerations" (several video streams on iPhone): name lookup failed at 11:04 and again at
  11:10. Not read.
- Google's Face Landmarker guide at ai.google.dev (for its notes on the face's metric size and the
  assumed camera): name lookup failed at 11:12 and 11:12:57. Not read.
- MediaPipe's face mesh documentation on GitHub (metric 3D space, canonical face): name lookup
  failed at 11:13 and 11:14. Not read.
- three.js manual (transparency) and docs (Material.colorWrite, for the invisible occluder head):
  both old addresses answered HTTP 404 with a redirect script to pages built in the browser
  (11:09); not read. The four empty copies (two pages, each .html and .txt) were deleted.
- A current number for the iPhone web page memory limit from Apple or WebKit: not found by me (one
  search at 11:05 found only bug reports and forum posts; block 5.d10).
- Whether Safari still blocks the camera inside a frame from another site (block 5.d5 is from 2017),
  and whether the canvas limit fix (5.d13) is in all current iPhones: not checked.
- Chrome's official limit on how many WebGL drawings one page may hold, and the "permission blocked
  after three dismissals" rule: not looked up (no time).
- The MediaPipe model card PDF was first read with `fetch_page.py`, which saved it as unreadable
  text (6.3 MB and 5.2 MB); those two copies were deleted and the PDF was read with the new
  `scripts/fetch_pdf_text.py` (PDF and its text kept).


Part finished 2026-12-11 11:16 (read from the clock).
