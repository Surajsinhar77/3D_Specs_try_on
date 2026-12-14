# r12a: What the builders of try-on wrote down about their own struggles

Researcher r12a. Started 2026-12-11 10:57 (clock). Deadline 12:00.

The owner's question (2026-12-11, 10:53): "till now in this world very few people make this then
definitely there are some challenges where people making time to fix, so this thing i need to
beforehand understand when i am going to design the system".

What this file covers: what the makers of try-on products recorded themselves: their changelogs and
release notes (read as a list of what they had to fix), their help-centre troubleshooting pages,
their own blogs, talks and interviews, and the "problem" text of their patents. Developer
communities (GitHub issues, Stack Overflow, surveys) are covered by researcher r12b, not here.

Labels: COMPANY = the maker's own page; PATENT = a patent's own text; PRESS = a journalist's article
quoting the maker; POST = a social post; JUDGEMENT = my own reading. A company's claim about itself
is only its claim. Where a point is already in the main report,
`docs/07-LIVE-3D-GLASSES-TRY-ON-RESEARCH-REPORT.md` (written "docs/07" below; formerly
`docs/07-RD-REPORT.md`), the block says so and adds only what is new. "Row N.M" means that report's
statement N.M.

Status: finished (time at the end). Section 0 counts Fittingbox's changelog; then 65 blocks under
12 kinds of struggle (counted by script), then "What this means for our design", then "Not found /
not checked".

In short (the builders' own words, details in the blocks):

- Fittingbox's 3-year changelog is mostly work around the engine: the shop's page, the consent
  screen, devices and browsers, missing 3D frames, translations (block 0).
- Size: Fittingbox pulled its automatic size after 14 days (3.1); its own measuring tool is within
  1 mm for 7 people in 10 (3.5); Warby Parker's patents say "average" heads give wrong results (3.6).
- Fit: frames "floating off" or "sinking into" the face (Amazon's patent, 2.4); where a frame sits
  depends on that frame and that nose (Warby Parker, 2.3).
- 3D frames: about 3 weeks per batch at Fittingbox, thin and rimless frames not handled by photo
  methods, shops' models at the wrong size, "frame not available" fixed a dozen times (6.1 to 6.6).
- Realism: clear frames, tinted lenses and thin metal were hard, and hard to make fast on phones
  (5.6 to 5.8).
- Devices: new iPhone systems, Safari, memory leaks, black screens and in-app browsers keep breaking
  try-ons (7.3 to 7.11); Banuba's changelog has 77 lines with "crash" (7.9).
- Removing the shopper's own glasses is the most-fixed feature at Fittingbox (8.1).

## 0. Fittingbox's own changelog, counted

- **Evidence:** the changelog of "Virtual Try-On Advanced" lists 228 entries in 79 versions, from
  version 10.0.0 (7 November 2023) to 11.0.14 (12 November 2026). 69 entries say "fix" or "fixed".
  Grouped by a keyword script (rough rules written before the run; each entry in one group only):
  interface names listed in the v10.0.0 rewrite 40; the shop screen around the try-on (frame
  carousel, buttons, 3D viewer) 32; fitting into the shop's own page (API, callbacks, console
  messages) 31; the consent screen 19; devices, browsers and cameras 18; translations 16; glasses
  removal 13; a 3D frame missing or not found 12; rendering (lenses, shadows, textures) 11; other
  10; face tracking and detection 8; loading and network 7; analytics and monitoring 6; true size 4;
  placement on the face 1
- **Source:** https://fittingbox.com/en/resources/help-center/changelogs (read 2026-12-10 23:39 by an
  earlier agent; re-read by me 2026-12-11 10:58 from the saved copy
  `work/pages/fittingbox.com/fittingbox-help-changelogs.txt`); script
  `scripts/r12a_group_fittingbox_changelog.py`
- **Who and when:** Fittingbox, November 2023 to November 2026
- **Label:** COMPANY (the entries); the grouping is mine
- **JUDGEMENT:** over three years most of the written-down work went into what sits around the
  tracking engine: the shop's page, the consent screen, devices and browsers, frames with no 3D
  model, and translations. The engine itself shows few lines ("Update of the VTO internal engine"
  is one line), so the changelog may not describe engine work in detail.

## 1. Face tracking

**1.1** Fittingbox had to rebuild its face tracking to follow big head turns
- **Evidence:** "We upgraded our face tracking engine which now uses a denser and adaptive gridpoint
  to better follow the movements of the user's face, especially for important horizontal rotation."
- **Source:** https://fittingbox.com/en/resources/help-center/release-notes, version 10.0.0 (read
  2026-12-10 23:39; saved `work/pages/fittingbox.com/fittingbox-help-release-notes.txt`)
- **Who and when:** Fittingbox, 6 November 2023
- **Label:** COMPANY

**1.2** Losing the face and finding it again took three changes in about three months
- **Evidence:** 7 Dec 2023: "Adjustment on the delay of the recovering process when the tracking of
  the face is lost" (release note: "should slightly reduce the waiting time in most cases"). 25 Jan
  2024: "Adjustment of the number of retry when the user face tracking is lost". 12 Mar 2024: a new
  `restartVto` "to restart the VTO after it aborted, for instance when the detection protocole
  failed"; the release note adds that it invites the shopper to restart "when it failed, for
  instance after they've been inactive for too long"
- **Source:** changelogs and release-notes pages, versions 10.1.0, 10.2.1, 10.4.0 (saved copies as
  in block 0 and 1.1)
- **Who and when:** Fittingbox, December 2023 to March 2024
- **Label:** COMPANY. Our own measurement (docs/07 row 4.15): Fittingbox still loses the glasses for
  2.9 to 3.4 s on a fast head shake

**1.3** Finding the face at the start needed on-screen guidance for the shopper
- **Evidence:** July 2025: "New positioning guide for VTO live experience ... This guide will help
  users position themselves in order to improve both speed and reliability of detection". April
  2024: a `detectionFailed` signal "when the user is not detected in the camera stream". December
  2026 (version 11.5): "Improved detection processing helps reduce waiting before shoppers can start"
- **Source:** release-notes page, versions 10.10.3 and 11.5.0; changelogs page, version 10.5.3
- **Who and when:** Fittingbox, April 2024 to December 2026
- **Label:** COMPANY

**1.4** The tracking output is always noisy, and smoothing it fights speed
- **Evidence:** WebAR.rocks (free face tracker from the makers of Jeeliz): "The output of the neural
  network is always noisy, so we need to stabilize it using a floating average to avoid shaking
  artifacts ... If k==0.0, the detection is bad and we favor responsivity against stabilization. It
  happens when the user is moving quickly, rotating the head or when the detection is bad." A change
  of May 2023: "Improve stabilization by improving NN input image downsampling". The Jeeliz glasses
  README on a client: "They are still using a deprecated version of the viewer so the tracking
  jitters a bit"
- **Source:** https://github.com/WebAR-rocks/WebAR.rocks.face (README) and its commit feed
  .../commits/master.atom (read 2026-12-10 23:55; re-read by me 11:01 from saved copies
  `work/pages/github.com/r1-gh-webarrocks-face.txt`, `r1-gh-webarrocks-face-commits.txt`);
  https://github.com/jeeliz/jeelizGlassesVTOWidget (saved `r1-gh-jeeliz-vto-widget.txt`)
- **Who and when:** WebAR.rocks and Jeeliz (the same makers, per docs/07 row 8.9), README as read
  December 2026; commit 1 May 2023 (author "xavierjs")
- **Label:** COMPANY

**1.5** A kit maker publishes where its tracking gives up: a 60-degree head turn
- **Evidence:** DeepAR's performance page defines "Max angle - Angle between face and a camera before
  the tracking is lost" and gives 60 degrees on every device and platform listed, and a "Max
  distance" of 150 to 180 cm. All test devices are recent high-end ones (iPhone 13 Pro, Galaxy S23,
  Pixel 8, Galaxy S21+, MacBook Pro 2020)
- **Source:** https://docs.deepar.ai/deepar-sdk/specification/performance (read 2026-12-10 23:43;
  re-read by me 11:02 from `work/pages/docs.deepar.ai/r2-deepar-performance.txt`)
- **Who and when:** DeepAR (London), page as read December 2026
- **Label:** COMPANY

**1.6** Banuba's changelog: shaking (jitter), faces leaving the picture, and speed on Safari, fixed
again and again over four years
- **Evidence:** Jan 2022: "Face tracking antijitter based on optical flow algorithm". Aug 2022:
  "Improved stability of face tracking and detection"; "Crash or image freeze when a face goes out of
  the screen border". Jan 2023: "Faster face tracking for Safari". Dec 2023: "ActionUnits
  antijitter". Apr 2024: "Face tracking performance improvements (Android + Web Safari)". Mar 2026:
  "Upgraded face tracking algorithm"; "Improved 3d objects positioning on the face"
- **Source:** https://docs.banuba.com/far-sdk/tutorials/changelog/ (read 2026-12-11 11:11; saved
  `work/pages/docs.banuba.com/r12a-banuba-changelog.txt`; lines listed with
  `scripts/r12a_changelog_grep.py`)
- **Who and when:** Banuba (face AR kit maker), versions 1.3.0 (January 2022) to 1.18.0 (March 2026)
- **Label:** COMPANY

**1.7** Fittingbox's own patent: face points on webcam pictures are few and unstable, and tracking
fails without a recovery mode
- **Evidence:** "for face images, the detected face points have a very poor spatial distribution and
  their number is low and unstable that leads failures in the tracking process"; edge finders fail
  because "distance to camera, focus, parts of the face ... can affect the scale magnitude of the
  edges and lead to miss detection and poor localization of contours"; its answer: "a tracking
  recovery mode that allows a try-on experience without visible failure in try-on". Its problem
  statement: current solutions "lack realism or interactivity. Moreover, they mostly require many
  data and much time for calculation"
- **Source:** US10042188 B2, https://patents.google.com/patent/US10042188B2 (read 2026-12-10 by an
  earlier agent; re-read by me 11:05 from
  `work/pages/patents.google.com/us10042188-realtime-physical-tryon.txt`, sections "PRIOR ART" and
  "Step 500")
- **Who and when:** Fittingbox (inventors Choukroun, Guenard, Le Gallou, Dehais), priority date
  23 February 2015
- **Label:** PATENT

## 2. Placement and fit

**2.1** The default place of the frame on the nose was not right for everyone
- **Evidence:** 1 Jul 2025: "Added new frame positioning option: display glasses lower on the face."
  December 2026: "Improved initial frame positioning helps shoppers visualise how glasses sit on
  their face from the first display."
- **Source:** changelogs page, version 10.10.0; release-notes page, version 11.5.0
- **Who and when:** Fittingbox, July 2025 and December 2026
- **Label:** COMPANY. Why the option was needed is not stated

**2.2** Warby Parker pulled its first web try-on; getting the fit right "required a bunch of
revisions", and each frame needed 3D artists
- **Evidence:** "attempted to implement a virtual try-on feature on its website, but pulled the
  feature shortly after it debuted"; "Virtual objects can't be overlaid "close to" the user's face,
  but rather match up with all their facial curves, and the placement of the ears, eyes and nose."
  Its e-commerce director: "It was really our first time building out a full AR feature as a
  company ... The first was getting fit right, which was a technical challenge that required a bunch
  of revisions. And the second thing was making sure the frame images looked as photorealistic as
  possible, which meant getting 3D artists to digital render them and lots of revisions to get it
  pixel perfect on each pair of frames." The relaunch ran only in its iPhone app, on iPhone X or
  later (Apple's ARKit and depth camera)
- **Source:** https://techcrunch.com/2019/02/04/warby-parker-dips-into-ar-with-the-launch-of-virtual-try-on
  (read 2026-12-10 23:54 by an earlier agent; re-read by me 11:11 from
  `work/pages/techcrunch.com/r2-techcrunch-warbyparker-2019.txt`)
- **Who and when:** Erin Collins, Warby Parker, 4 February 2019
- **Label:** PRESS (quoting the company). Already in docs/07 row 4.6; kept here because it is the
  clearest builder's account of fit and of per-frame 3D work. Warby Parker's own engineering post on
  its placement method (Medium) could not be opened (see the end)

**2.3** Warby Parker's patent: where a frame sits depends on that frame's front and that person's nose,
so "typical" faces give wrong results
- **Evidence:** "it is not straightforward to estimate the physical size of a user's facial features
  from an image, particularly when there is no scale reference"; "a VTO system may guess where the
  spectacles sit on the customer's face based on typical facial features of typical users. the
  particularities of how a particular pair spectacles sit on a particular user's face is a function
  of the precise shape of the spectacles' face front and the three-dimensional shape of the
  customer's nose and bridge. Accordingly, the use of typical features will give rise to unrealistic
  results in customers with features that differ from the assumed typical features." Its answer:
  "collision detection between three-dimensional models of the spectacles and of a user's face and
  head"; it also notes that acetate frames with built-in nose pads rest differently from frames with
  separate nose pads
- **Source:** US11783557 B2, https://patents.google.com/patent/US11783557B2/en (read 2026-12-11
  11:12; saved `work/pages/patents.google.com/r12a-us11783557-vto-spectacles.txt`)
- **Who and when:** Warby Parker, priority date 4 January 2019
- **Label:** PATENT

**2.4** Amazon's patent names the common fault: parts of the glasses float off the face or sink into
it
- **Evidence:** "Some eyewear services attempt to simulate the fit on the user's face prior to
  purchasing by superimposing an image of the eyewear onto an image of the user's face, but in many
  instances, this process results in portions of the eyewear floating off the user's face or sinking
  into the user's face, which is not an accurate depiction of the actual fit on the user's face."
  Auglio's list (block 5.5) starts with the same fault: "Frames that float slightly away from the
  face"
- **Source:** US11798248 B1, https://patents.google.com/patent/US11798248B1 (read 2026-12-11 by an
  earlier agent; re-read by me 11:06 from
  `work/pages/patents.google.com/us11798248-fitting-virtual-eyewear.txt`)
- **Who and when:** Amazon Technologies, filed 11 January 2022
- **Label:** PATENT

**2.5** Google treats fit as where the frame touches the head, predicted on 3D models
- **Evidence:** "the manner in which the wearable device fits or feels on the user is dependent upon
  the body/facial features of a particular user and how the structure of the wearable device
  interacts with the relevant body part"; its method predicts "a plurality of contact points between
  the first 3D model and the second 3D model" and simulates "a placement of the second 3D model on
  the first 3D model"
- **Source:** US11600051 B2, https://patents.google.com/patent/US11600051B2 (read by an earlier
  agent, r11; re-read by me 11:10 from `work/pages/patents.google.com/us11600051-contact-points.txt`)
- **Who and when:** Google, filed 23 April 2021 (for smart glasses)
- **Label:** PATENT. JUDGEMENT: the same need as block 2.4 (floating or sinking frames), solved by
  contact on 3D shapes, not by a fixed anchor point

**2.6** A vendor admits what a try-on cannot show: comfort at the nose and temples
- **Evidence:** Fynd (GlamAR): "A frame that looks like a good fit on screen could still pinch at the
  nose, feel tight at the temple"; "Some virtual try-on tools can estimate measurements such as
  pupillary distance, but getting those measurements right is a different challenge from showing how
  a frame looks on someone's face." On its two methods: "AR overlays handle movement and changing
  light well, but they need a decent camera and processor to run smoothly, and on an older phone or a
  slow connection the frame can lag or look stiff"; generative blending "stays fixed to that single
  pose rather than moving with the customer"
- **Source:** https://www.fynd.com/blog/virtual-try-on-for-eyewear-brands-conversion-fit-and-returns
  (read 2026-12-11 11:15; saved `work/pages/www.fynd.com/r12a-fynd-glamar-eyewear-fit-returns.txt`)
- **Who and when:** Fynd, the maker of GlamAR, 3 September 2026
- **Label:** COMPANY

## 3. True size

**3.1** Fittingbox's automatic true size was switched on and pulled back two weeks later
- **Evidence:** 9 Jul 2025: "Added a new size calculation to ensure the frame are displayed on the
  right scale". 23 Jul 2025: "Temporarly rolled back Automatic size guarantee feature due to
  performance issues on user detection". Until December 2026 the size feature asked for the
  shopper's gender (version 11.5 removed that step)
- **Source:** changelogs page, versions 10.10.1 and 10.10.4; release-notes page, version 11.5.0
- **Who and when:** Fittingbox, July 2025 and December 2026
- **Label:** COMPANY. Already in docs/07 row 4.4; new here: the roll-back came 14 days after the
  launch

**3.2** The shopper's pupil distance was ignored in photo mode until a fix
- **Evidence:** "Fix an issue where the pupillary distance was not taken into account in Photo mode."
- **Source:** changelogs page, version 10.3.0
- **Who and when:** Fittingbox, 19 February 2024
- **Label:** COMPANY

**3.3** Retailers' help pages tell shoppers the size is right only if they type in their pupil
distance
- **Evidence:** Zenni (Fittingbox inside): "To guarantee that your glasses are accurately scaled to
  your face, please enter your Pupillary Distance (PD)"; its PD tool asks the shopper to "hold a
  credit card-sized card against your forehead". Clearly (EssilorLuxottica): "Choosing 'Try without
  PD' will give you an idea of the style, but won't show an accurate representation of the size."
- **Source:** Zenni help page on virtual try-on (read 2026-12-10 by an earlier agent; re-read by me
  11:03 from `work/pages/www.zennioptical.com/r1-zenni-help-vto.txt`); Clearly "Virtual Try On"
  how-to and FAQ (saved `work/pages/www.clearly.ca/r3-clearly-vto-howto.txt`)
- **Who and when:** Zenni and Clearly, pages as read December 2026
- **Label:** COMPANY

**3.4** Measuring pupil distance from a webcam: "work in theory but do not guarantee the required
precision in practice"
- **Evidence:** Fittingbox's patent: "Other methods for their part work in theory but do not
  guarantee the required precision in practice"; its own method is meant to work "even if the
  cameras are cameras of large field aperture, such as webcams or mobile cameras, and the quality of
  the images is not good: low resolution and high image compression", with "a credit card for
  example" or the face itself as the scale; it claims "a precision of 0.5 mm"
- **Source:** US10201273 B2, https://patents.google.com/patent/US10201273B2 (read by an earlier
  agent; re-read by me 11:05 from
  `work/pages/patents.google.com/r4-gpatents-us10201273-ocular-measurements.txt`)
- **Who and when:** Fittingbox, priority date 16 July 2013
- **Label:** PATENT (the 0.5 mm is its claim)

**3.5** Fittingbox's own pupil-distance tool: within 1 mm for 7 people in 10, two scans differ, and
its help lists "Card not found", "Iris not found", "Face not found"
- **Evidence:** "±1 mm for 7 measure out of 10", "±2 mm for 96% cases" ("uncontroled people
  study"). "some marginal deviation between two scans is expected, due to different card holding
  position or eyes gazing. Deviation could also be observed if the environmentals conditions change."
  For left and right values separately: "Today monocular PD is slightly different with a common
  accuracy of 2mm. Fittingbox is currently improving the accuracy". Its troubleshooting list has
  "I have this error : "Card not found"", ""Iris not found"", ""Face not found"", "My phone goes into
  standby mode during the experiment" and "Why is my camera not working?"
- **Source:** https://fittingbox.com/en/resources/help-center/pd-measurement (category page),
  .../ufc-is-pd-value-accurate, .../ufc-why-am-i-getting-different-pd-result-when-i-do-the-experiment-twice,
  .../fc-is-the-precision-the-same-with-and-without-glasses (all read 2026-12-11 11:13 to 11:14;
  saved `work/pages/fittingbox.com/r12a-fb-help-pd-measurement.txt`, `r12a-fb-help-pd-accurate.txt`,
  `r12a-fb-help-pd-different-twice.txt`, `r12a-fb-help-pd-with-glasses.txt`)
- **Who and when:** Fittingbox, help pages as read December 2026 (no date on the pages)
- **Label:** COMPANY (the accuracy figures are its own study; how it was run is not given).
  JUDGEMENT: even the leader's measuring tool misses by 1 to 2 mm and gives a different value on a
  second try, so a product must show its own error range rather than a single "true" number

**3.6** Warby Parker's patent: glasses, unlike face filters, leave no room for error, and an
"average head" gives wrong sizes
- **Evidence:** "the cartoonish, or unrealistic, nature of the virtual objects allows significant
  leeway in the accuracy of the size, shape, orientation, and placement of the virtual objects";
  "existing AR systems such as Virtual try-on (VTO) systems, provide inaccurate and unrealistic sizing
  and fit of accessories (such as spectacles)". "Some VTO systems may assume that the user's head is
  an average size ... However, an assumption of this type would generate unrealistic results for
  users who have heads that are smaller or larger than average"; wrong size and position lead to
  "frustration and revenue loss". Its answer: the shopper wears "a reference spectacle frame provided
  to the customer beforehand" (a real frame of known size) as the ruler
- **Source:** EP4136563 B1, https://patents.google.com/patent/EP4136563B1/en (read 2026-12-11 11:10;
  saved `work/pages/patents.google.com/r12a-ep4136563-reference-frames.txt`)
- **Who and when:** Warby Parker, priority date 15 April 2020
- **Label:** PATENT

**3.7** Google: tracking the iris on phones is hard (light, hair, squinting), and size from the iris
carries up to about 10% error in distance
- **Evidence:** "Iris tracking is a challenging task to solve on mobile devices, due to limited
  computing resources, variable light conditions and the presence of occlusions, such as hair or
  people squinting." "Our iris-tracking model is able to determine the metric distance of a subject
  to the camera with less than 10% error, without requiring any specialized hardware", relying on
  the iris being "roughly constant at 11.7±0.5 mm" across people
- **Source:** Google Research blog, "MediaPipe Iris" (read by an earlier agent; re-read by me 11:08
  from `work/pages/research.google/r4-google-blog-mediapipe-iris.txt`)
- **Who and when:** Google, 6 August 2020
- **Label:** COMPANY. JUDGEMENT: ±0.5 mm on an 11.7 mm iris is about ±4% before any tracking error,
  so iris-only size is an estimate, not a measurement (see docs/07 row 11.3 and r6)

## 4. Occlusion (arms, hair, ears)

**4.1** Snap's own eyewear template needs extra parts to hide the glasses behind hair, ears and
hands
- **Evidence:** "Mask head sides: Adds a 3D mask that will improve the occlusion of the glasses
  especially with hair and ears." "Hand Occluder: Use hand segmentation to occlude the glasses when
  hands are in front of the glasses, to increase the realism of the experience."
- **Source:** https://developers.snap.com/lens-studio/4.55.1/references/templates/object/Try-On/eyewear-try-on
  and https://developers.snap.com/lens-studio/features/try-on/eyewear-try-on (read 2026-12-10/11;
  re-read by me 11:01 from `work/pages/developers.snap.com/r4-snap-eyewear-template-4.55.txt`,
  `r2-snap-eyewear-tryon.txt`)
- **Who and when:** Snap, Lens Studio template, versions 4.55 and 5.x
- **Label:** COMPANY. A related vendor choice, to hide the arm ends because they sit wrong behind
  the ears on "different head shapes", is in docs/07 row 4.13 (Zakeke)

**4.2** Meta's research lab: without 3D, glasses and face do not hide each other correctly when the
head moves
- **Evidence:** "modeling the geometric and appearance interactions of glasses and the face of
  virtual representations of humans is challenging"; image-based methods: "lack of 3D information
  including contact and occlusion leads to limited fidelity and incoherent results in motion and
  changing views"; on a relighting method without 3D: it "has difficulty rendering non-local light
  transport effects such as shadows cast by eyeglasses"; glasses materials "exhibit significant
  transmissive effects"
- **Source:** MEGANE: Morphable Eyeglass and Avatar Network, arXiv 2302.04868 (read by an earlier
  agent; re-read by me 11:16 from
  `work/pages/ar5iv.labs.arxiv.org/arxiv-2302.04868-megane-eyeglass-avatar.txt`)
- **Who and when:** Meta Reality Labs Research, February 2023 (arXiv number 2302)
- **Label:** COMPANY (a research paper by a builder's lab, not a product record)

## 5. Rendering and realism (lenses, light, shadows, thin metal frames)

**5.1** Shadows of the frame on the face took three rounds of work, and are sold only as an extra
- **Evidence:** Oct 2024: "Add cast shadows simulation in the VTO (only for Premium Experience
  licenses)". Dec 2024: "We've fine-tuned the computation of the recently added cast shadows,
  ensuring improved realism and performance". Jan 2025: "Fix the missing shadow issue in Premium
  Experience mode"
- **Source:** changelogs page, versions 10.8.0 and 10.9.4; release-notes page, version 10.9.0
- **Who and when:** Fittingbox, October 2024 to January 2025
- **Label:** COMPANY

**5.2** Lenses needed repeated fixes: reflections too strong, colours and tinted (photochromic)
lenses not behaving
- **Evidence:** Nov 2024: "Fix an issue where lens reflections are too strong"; "Fix an issue where
  lens color do not reset properly". Aug 2025: "photochromatic lenses behavior issue where exposure
  level was reset when switching to another photochromatic lens". Dec 2025: "photochromic lenses
  could not be set to ExposureLevel 0"
- **Source:** changelogs page, versions 10.8.1, 10.11.2, 10.11.8
- **Who and when:** Fittingbox, November 2024 to December 2025
- **Label:** COMPANY

**5.3** Fittingbox added a switch to show lower-quality 3D frames to some clients
- **Evidence:** "Added an option that can be activated on user management to be able to display
  lower quality frames in 3D Viewer for the targeted clients"
- **Source:** changelogs page, version 11.0.7
- **Who and when:** Fittingbox, 17 June 2026
- **Label:** COMPANY. Why: not stated. JUDGEMENT: full-quality 3D frames are heavy for some
  clients' shoppers

**5.4** Different shops want opposite looks from the same engine
- **Evidence:** the Jeeliz README lists its clients: for Lensway, "Following Lensway design
  guidelines, the rendering is very simplified (no lenses, no shadows, no too shiny reflections)";
  for Jean Paul Gaultier, "As a luxury brand, Jean Paul Gaultier is very attached to the realism of
  the rendering"; Pardon! "need a high-quality graphic rendering to show the quality of the
  materials ... especially for the engraved wooden branches"
- **Source:** https://github.com/jeeliz/jeelizGlassesVTOWidget (read 2026-12-10 23:55; re-read by me
  11:01 from `work/pages/github.com/r1-gh-jeeliz-vto-widget.txt`)
- **Who and when:** Jeeliz, README as read December 2026 (the repository is marked "legacy")
- **Label:** COMPANY

**5.5** A vendor's own list of what makes a try-on "feel off" even when the tracking is right
- **Evidence:** Auglio, "The Realism Problem" (20 Apr 2026): "Frames that float slightly away from
  the face. Proportions that sit just a little too large or too small. Lighting that does not match
  the room they are in. A subtle distortion at the temples or the nose bridge." And: "A try-on can be
  technically correct in every measurable way and still produce an image the shopper does not
  trust. The frame coordinates are right. The tracking is stable. The render is clean."
- **Source:** Auglio blog (read 2026-12-10 by an earlier agent; re-read by me 11:03 from
  `work/pages/auglio.com/r3-auglio-realism.txt`)
- **Who and when:** Auglio (a try-on vendor), 20 April 2026
- **Label:** COMPANY (a vendor writing about the field; it also sells a fix)

**5.6** Clear (crystal) frames and tinted lenses: the usual drawing method looks false, and the
better one was hard to make fast on phones
- **Evidence:** Fittingbox's Computer Graphics Manager: "One of the significant challenges we've
  encountered is rendering transparent surfaces in a realistic manner. It is the case for crystal
  frames and tinted lenses. Usually, transparent surfaces are drawn using a technique called Alpha
  Blending, which is easy to compute but unfortunately not very realistic." Frames made of several
  layers need drawing order per pixel ("Depth Peeling"). "One of the main challenges we faced was to
  make this fast for all the devices we target, especially on the mobile web platform." Still open:
  frosted ("diffuse") materials, "We're currently working on improving this feature". His team: 5
  engineers; he has been at Fittingbox 15 years. Its 2015 patent says the same of lenses: "Standard
  methods based on alpha-blending will generally fail to produce realistic results"
- **Source:** https://fittingbox.com/en/resources/blog/expert-talks-realistic-rendering-in-virtual-try-on
  (read 2026-12-11 11:05; saved `work/pages/fittingbox.com/r12a-fb-expert-talks-rendering.txt`);
  US10042188 (block 1.7)
- **Who and when:** Christophe Dehais, Fittingbox, 4 April 2024
- **Label:** COMPANY and PATENT

**5.7** Light and reflections on thin metal parts make or break the look
- **Evidence:** Fittingbox's StudioLab Manager: "The special thing about frames is that the
  reflection you see really stands out. On a same frame, there can be different materials with thin
  parts. As lighting creates volume, reflection effects are essential for metallic materials and
  lenses." "Depending on the environment and its lighting, the same material can have different
  variations." "We had to simulate multiple light sources, as if there were several suns."
- **Source:** https://fittingbox.com/en/resources/blog/expert-talks-lighting-virtual-try-on (read
  2026-12-11 11:05; saved `work/pages/fittingbox.com/r12a-fb-expert-talks-lighting.txt`)
- **Who and when:** Xavier Rivory, Fittingbox, 9 September 2022
- **Label:** COMPANY. JUDGEMENT: this is lighting in a fixed studio scene for the 3D frame; matching
  the shopper's own room light is a further step (docs/07 row 10.17)

**5.8** Lenses change how the eyes look, and no system rendered every lens type well
- **Evidence:** Fittingbox's patent on lenses: "the final aspect of a worn eyeglass frame is
  particularly influenced by the appearance of the lenses ... they can change the appearance of the
  eyes of the wearer, and even hide them completely." "None of the current systems makes it possible
  to respond simultaneously to all of the required needs, namely to propose a technique that makes
  it possible to obtain a realistic rendering of the lenses regardless of the optical
  characteristics chosen by the individual."
- **Source:** US11494989 B2, https://patents.google.com/patent/US11494989B2 (read by an earlier
  agent; re-read by me 11:06 from
  `work/pages/patents.google.com/r4-gpatents-us11494989-refraction.txt`)
- **Who and when:** Fittingbox, priority date 30 May 2017 as listed on the page
- **Label:** PATENT

## 6. 3D frame making (the catalogue)

**6.1** Shops keep asking for frames that have no 3D model; "frame not available" took a dozen
changes
- **Evidence:** Nov 2023: a new check that "informs in real-time if a frame is available for VTO,
  hence if the digital asset exists" (batches of up to 100 frames), and frame codes unified so shops
  "don't need to compute a match with our identifiers". Then, from May 2024 to August 2026, 12
  changelog entries about the "frame not available" message, an "unknown frame", an empty "frame id",
  and finally (Aug 2026) "Added callbacks to identify "frame not found" errors"
- **Source:** release-notes page, version 10.0.0; changelogs page, versions 10.6.0 to 11.0.10
  (group "3D frame missing or not found" in the script's output)
- **Who and when:** Fittingbox, November 2023 to August 2026
- **Label:** COMPANY

**6.2** Jeeliz gave up its hand-made 3D frame widget for 3D made from the product page's pictures
- **Evidence:** "WARNING: This repository (Jeeliz VTO widget) is for our legacy solution. For our new
  AI powered solution presented on jeeliz.com, where glasses 3D models are done from pictures
  extracted from the product page, you don't need to integrate Jeeliz VTO widget."
- **Source:** https://github.com/jeeliz/jeelizGlassesVTOWidget (saved
  `work/pages/github.com/r1-gh-jeeliz-vto-widget.txt`)
- **Who and when:** Jeeliz, README as read December 2026
- **Label:** COMPANY. JUDGEMENT: making a 3D model for every frame was the step its clients could
  not keep up with. The new way has its own demand on the shop: "A picture of the glasses taken from
  the front. They should be unfolded (the temples are parallel)" and "A picture of the glasses taken
  from the side (A 3/4 view also works)" (jeeliz.com, saved `work/pages/jeeliz.com/r1-jeeliz-home.txt`)

**6.3** Shops' own 3D frames arrive at the wrong size and must be placed by hand, frame by frame
- **Evidence:** Zakeke's help centre: "it's paramount that the 3D model uploaded inside the VTO has
  real dimensions, avoiding model size mismatching"; it offers a "Scaling and Positioning tool", and
  "if results are not satisfactory, your can also use an external 3D modeling software". Then "its
  necessary to fine tune the models to better display them on your customers faces": the shop opens
  its camera and uses "the provided arrows in the scene to precisely position the object", with "+
  and -" buttons for size
- **Source:** Zakeke help, "Virtual Try-On for 3D Models", updated 17 Nov 2026 (read 2026-12-10
  23:48 by an earlier agent; re-read by me 11:04 from
  `work/pages/zakeke.zendesk.com/r2-zakeke-help-vto-3d.txt`)
- **Who and when:** Zakeke (a general product-customiser platform), page updated November 2026
- **Label:** COMPANY. Snap's eyewear template asks the same of the maker: "Adjust your new model
  transform so it is positioned and scaled correctly on the face occluder" (saved
  `work/pages/developers.snap.com/r4-snap-eyewear-template-4.55.txt`)

**6.4** Vendors themselves name hand-made 3D frames as the slow step
- **Evidence:** Camweara: "Creating 3D models manually for every frame delays your go-to-market
  speed." Banuba: "Three photographs per frame ... a new collection live in under 48 hours"
- **Source:** `work/pages/camweara.com/r2-camweara-eyewear.txt` (Camweara eyewear page, read
  2026-12-10); `work/pages/www.banuba.com/r2-banuba-how-to-build-glasses.txt`
  (https://www.banuba.com/blog/how-to-build-virtual-glasses-try-on, read 2026-12-10 23:39)
- **Who and when:** Camweara and Banuba, pages as read December 2026
- **Label:** COMPANY (both sell the cure they describe). Fynd (maker of GlamAR), 3 Sep 2026: "For
  brands with large or frequently changing ranges, this takes time, since each new frame needs its
  own asset before it can appear in virtual try-on, and the size and shape have to match the real
  frame closely" (https://www.fynd.com/blog/virtual-try-on-for-eyewear-brands-conversion-fit-and-returns,
  read 2026-12-11 11:15; saved `work/pages/www.fynd.com/r12a-fynd-glamar-eyewear-fit-returns.txt`)

**6.5** At Fittingbox, making a 3D frame is a studio pipeline with its own tool builders
- **Evidence:** two modelling methods (NURBS in the design program Rhino, and polygon modelling), own
  add-ons for Blender and own front-ends for Rhino, then "meshing", "UV mapping", and "our graphic
  artists team takes the lead to add textures and final visual details"; "Depending on the visual
  quality required, we adjust the mesh resolution accordingly." Their aim: "to acquire greater
  expertise in tasks that are becoming increasingly complicated, so that we can solve them more
  quickly". The StudioLab manager came from "3D technologies for 15 years in automotive and aircraft
  design". Its 2015 patent: frames come "from any source (3D manual modeling, 3D scanner)" and must
  first be brought to "the same reference frame and configuration"
- **Source:** https://fittingbox.com/en/resources/blog/expert-talks-different-modelisation-processes-for-a-perfect-geometry
  (11 Nov 2025) and .../expert-talks-specific-modeling-of-frames (20 Mar 2025) (both read 2026-12-11
  11:05; saved `work/pages/fittingbox.com/r12a-fb-expert-talks-modelisation.txt`,
  `r12a-fb-expert-talks-specific-modeling.txt`); lighting talk (block 5.7); US10042188 (block 1.7)
- **Who and when:** Jocelin Maurel and Maxime Chambefort, Fittingbox, March and November 2025
- **Also:** Amazon tells sellers to upload 3D models only "if your models meet our technical and
  quality requirements", and otherwise to find "providers who specialize in" 3D product models, or to
  scan the product with its seller app (https://sell.amazon.com/tools/3d-ar, read 2026-12-11 00:02;
  saved `work/pages/sell.amazon.com/r2-amazon-sell-3d-ar.txt`)
- **Label:** COMPANY and PATENT. JUDGEMENT: 3D frames are a craft business of their own; a rival
  (Auglio) reports 195,000+ Fittingbox frames (docs/03), so this is years of studio work a newcomer
  does not have

**6.6** Fittingbox's own numbers for making 3D frames: about 3 weeks, about 5,000 a month, and
thin or rimless frames not served by its photo method
- **Evidence:** "For Standard or Premium Digitization, it usually requires 3 weeks after reception of
  the frames to create their digital twins. We provide a scalable production of 5.000 frames per
  month in average." Its 3D-from-two-photos service: "We cannot ensure quality rendering for
  thin-framed or rimless glasses, sports-style frames, or images with strong reflections or
  shadows"; "You can only view the 3D rendering, but exports are not available."
- **Source:** https://fittingbox.com/en/digital-frames/3d-digitization and
  .../3d-digitization/3d-from-photo (read 2026-12-11 00:02 by an earlier agent; re-read by me 11:10
  from `work/pages/fittingbox.com/r4-fittingbox-3d-digitization.txt`, `r4-fittingbox-3d-from-photo.txt`)
- **Who and when:** Fittingbox, pages as read December 2026
- **Label:** COMPANY. The price (€9 to €250 a frame) and the rimless note are already in docs/07; new
  here: the 3-week wait, the 5,000-a-month rate, and that photo-made 3D frames cannot be exported

## 7. Loading, devices and browsers

**7.1** The wait at the start: cut, then hidden behind a loading screen, then cut again
- **Evidence:** Nov 2023: "Our internal engine has been improved to cut down the starting time".
  Sep 2024: "Optimize and reduce the size of the libraries". Dec 2024: new events including
  "initialization time". Jul 2025: a loading screen to "Set expectations regarding wait time" and
  "Reduce user uncertainty and abandonment". Dec 2026: "reduce waiting before shoppers can start"
- **Source:** release-notes page, versions 10.0.0, 10.10.3, 11.5.0; changelogs page, versions
  10.7.1, 10.9.1
- **Who and when:** Fittingbox, November 2023 to December 2026
- **Label:** COMPANY

**7.2** Slow networks needed their own messages and limits
- **Evidence:** Nov 2023: "A specific alert message will be added when high latency is affecting the
  user experience"; "The threshold for the "Poor connection" pop-up to be displayed has been raised
  to 2000ms". Dec 2024: "Fix loader behavior on frame switching with low connexion"
- **Source:** release-notes page, version 10.0.0; changelogs page, versions 10.0.3, 10.9.1
- **Who and when:** Fittingbox, November 2023 and December 2024
- **Label:** COMPANY. Its help centre asks for at least 4 Mbps (docs/07 row 2.15)

**7.3** Every new iPhone system needed work ahead of time, and old ones were dropped
- **Evidence:** Sep 2024: "Adapt of the core engine for upcoming major iOS 18 release". Mar 2025:
  "Preventative fix for the new iOS version". Mar 2024: "Officially remove the support of all iOS 14
  versions which run into a WebAssembly-related issue"; iPad system versions "not properly parsed"
  against the list of supported devices. Dec 2024: "Fix a black screen issue on IOS devices using
  chrome as a browser". Oct 2024: the consent notice "cropped in some iOS Safari cases"
- **Source:** changelogs page, versions 10.7.4, 10.9.9, 10.4.0, 10.4.1, 10.9.1, 10.8.0
- **Who and when:** Fittingbox, March 2024 to March 2025
- **Label:** COMPANY

**7.4** Black screens came back in three forms
- **Evidence:** Sep 2024: "the VTO was not scaled properly and appeared as a black screen". Dec 2024:
  black screen on iPhones in Chrome. May 2026: "VTO canvas turned black when the VTO div size was
  changed"
- **Source:** changelogs page, versions 10.7.3, 10.9.1, 11.0.3
- **Who and when:** Fittingbox, September 2024 to May 2026
- **Label:** COMPANY

**7.5** Cameras: the wrong camera, an external camera, a camera not let go, no camera
- **Evidence:** Feb 2024: "Add a constraint to make sure that the front-facing (user-facing) camera
  is used". Sep 2025: "Improved VTO Camera behavior for users using an external camera with a
  laptop"; Jan 2026: "Fixed issue with with fallback to photo mode when the device had an external
  camera". Nov 2023: "the camera handle was not released when using the integrated pop-up mode".
  Jan 2024: "Feedback when no camera is available"
- **Source:** changelogs page, versions 10.3.0, 10.11.4, 10.11.9, 10.0.3, 10.2.0
- **Who and when:** Fittingbox, November 2023 to January 2026
- **Label:** COMPANY

**7.6** The try-on takes the whole graphics chip, and the shop page around it slows down
- **Evidence:** Jeeliz: "We do as many detection loops per rendering till we reach a maximum value
  (7). If we cannot reach this value, the GPU will be running at 100% ... So it is normal that the
  GPU is running at 100%. But it may be annoying for other parts of the application because DOM can
  be slow to update and CSS animations can be laggy." Its answer is a call to slow the try-on down
  (`switch_slow`)
- **Source:** https://github.com/jeeliz/jeelizGlassesVTOWidget (saved
  `work/pages/github.com/r1-gh-jeeliz-vto-widget.txt`)
- **Who and when:** Jeeliz, README as read December 2026
- **Label:** COMPANY

**7.7** Safari (Apple's browser) needs its own fixes, and one has no fix
- **Evidence:** Banuba: since Safari 15.3, video from a canvas is paused when the tab is hidden;
  "Unfortunately, currently there is no known workaround for this issue". "Effect animations are
  delayed in Safari ... This is a known Safari bug", fixed with an extra service-worker file. Snap:
  "When switching cameras, always stop the current MediaStreamTrack before requesting a new one.
  Failing to do so can cause unpredictable behavior, especially on mobile Safari, and may even lead
  to crashes."
- **Source:** https://docs.banuba.com/far-sdk/tutorials/development/known_issues (read 2026-12-10
  23:43; re-read by me 11:00 from `work/pages/docs.banuba.com/r2-banuba-known-issues.txt`);
  https://developers.snap.com/camera-kit/integrate-sdk/web/guides/web-considerations (read
  2026-12-11 02:40; saved `work/pages/developers.snap.com/r7-snap-camerakit-web-considerations.txt`)
- **Who and when:** Banuba, SDK 1.18.7 page as read December 2026; Snap, page as read December 2026
- **Label:** COMPANY

**7.8** Memory leaks crash the page on phones
- **Evidence:** Banuba: "Page running WebAR SDK consumes too much memory ... The most likely reason is
  a memory leak caused by a dangling Player instance"; "Page running WebAR SDK crashes: One of the
  most widespread reasons is a memory leak which drains all the device's RAM."
- **Source:** Banuba known-issues page, as in 7.7
- **Who and when:** Banuba, page as read December 2026
- **Label:** COMPANY

**7.9** Banuba's changelog is mostly crashes, memory leaks and browser breakage
- **Evidence:** in its changelog (versions 0.5.0, July 2018, to 1.18.7, November 2026) 77 lines
  contain "crash", 11 "memory leak", 13 "Safari" and 5 "freez" (counted by script). Examples:
  "WebAR: Effect crashes on iOS Safari" and "Makeup effect crashes web page on iPhone 8, iOS 15"
  (Mar 2022); "Android: Pixel 3a crashes after applying certain face filters", "Xiaomi Mi 8 Pro
  crashes" (Apr 2022); "WebAR: Memory leak and some bug fixes for Safari 16.4" (May 2023); "WebGL
  context lost" (Sep 2023); "Fixed effects freezing in the new version of Chrome" and "Crash when
  frame size is not a multiple of 16" (Aug 2024)
- **Source:** Banuba changelog, as in block 1.6
- **Who and when:** Banuba, 2018 to 2026
- **Label:** COMPANY (the counts are mine, by keyword; one line can name several fixes)

**7.10** Heat, battery and the phone's other work change the speed; kit makers test on top phones
only
- **Evidence:** DeepAR: "Many things can influence actual performance such as: room temperature,
  device battery levels, current device load, duration of usage, OS version, DeepAR rendering
  resolution and much more." "On iOS and Web the FPS is capped at 30 FPS ... for better battery
  efficiency" (its own glasses table shows "60 (capped)" for some web rows, so the page is not
  consistent). In that glasses table, in Chrome, the Pixel 8 and Galaxy S21+ reach 30 frames a
  second and the Galaxy S23 60. Test devices: iPhone 13 Pro, Galaxy S23, Pixel 8, Galaxy S21+,
  MacBook Pro 2020; no low-cost phone
- **Source:** DeepAR performance page, as in 1.5
- **Who and when:** DeepAR, page as read December 2026
- **Label:** COMPANY

**7.11** Camera shapes and busy cameras: small things that break the picture
- **Evidence:** WebAR.rocks, Nov 2025: "Set most of the demos square instead of fullscreen on desktop
  to avoid cutting top and down video margin if camera is 4:3 and screen 16:9". Snap: "Mobile
  devices do not support arbitrary aspect ratios and will return portrait or landscape video based
  on their physical orientation." Jeeliz and WebAR.rocks: "If this is a problem with the camera
  access, please first retry after closing all applications which could use your device (Skype,
  Messenger, other browser tabs and windows, ...)"
- **Source:** WebAR.rocks commit feed (block 1.4); Snap web-considerations page (block 7.7); both
  GitHub READMEs (blocks 1.4 and 7.6)
- **Who and when:** WebAR.rocks, 15 November 2025; Snap and Jeeliz, pages as read December 2026
- **Label:** COMPANY

## 8. Glasses removal

**8.1** Removing the shopper's own glasses: 13 changelog entries, 12 of them fixes, over 27 months,
one bug fixed twice
- **Evidence:** Nov 2023: removal "was trying to be processed even if the device performances were
  too low"; "the Frame Removal module was not correctly applied". Jan 2024: it "would not start even
  with valid conditions". Aug 2024: the try-on "would not properly re-start after a first session
  with Frame Removal activated". Jun 2025: removal "was not applied after switching to 3D viewer and
  then switching back again to live mode"; Aug 2025, the same again: "removal was not properly
  applied when switching from 3D viewer to live mode". Jan 2026: the signal saying whether removal is
  applied was wrong. Jul 2025: the removal positioning guide redesigned so users "understand how to
  place their face correctly"
- **Source:** changelogs page, versions 10.0.2 to 10.11.12 (group "glasses removal" in the script's
  output); release-notes page, version 10.10.3
- **Who and when:** Fittingbox, November 2023 to February 2026
- **Label:** COMPANY. The cases where removal fails, by Fittingbox's help page, are in docs/07
  row 4.14

**8.2** Removal must invent what the camera never saw
- **Evidence:** Fittingbox's co-founder and CTO: "you don't have any clue about the color of the
  temples because you don't see it on the image. With our AI algorithm, we can remove the glasses,
  but also give the right colour to some elements we didn't see"; "This is only a little piece of the
  removal technology". The work goes back to "our first patent on Machine Learning system was back
  in 2010, and was about detecting face points and eyes points very accurately"
- **Source:** https://fittingbox.com/en/resources/blog/the-power-of-artificial-intelligence (read
  2026-12-11 11:09; saved `work/pages/fittingbox.com/r12a-fb-masterclass-ai-choukroun.txt`)
- **Who and when:** Ariel Choukroun, Fittingbox, 18 October 2024
- **Label:** COMPANY. Same talk: "Fittingbox's R&D works on generated AI to digitize 3D glasses"
  (that is, 3D frames from AI were still research in October 2024)

**8.3** A large face-AR kit maker added "glasses detection" only in December 2025
- **Evidence:** Banuba's changelog, version 1.17.7 (19 Dec 2025): "Glasses detection algorithm",
  "Glasses lens segmentation algorithm", "Glasses frame color detection algorithm"; version 1.18.0
  (9 Mar 2026): "Improved glasses lens segmentation", "Improved glasses frame color detection"
- **Source:** Banuba changelog, as in block 1.6
- **Who and when:** Banuba, December 2025 and March 2026
- **Label:** COMPANY. JUDGEMENT: finding the shopper's own glasses (the first step of removing them)
  is recent work even at a kit maker with years of face tracking

**8.4** People who wear glasses are told to take them off, and then cannot see the screen well
- **Evidence:** Clearly's troubleshooting list has the step "Remove your actual glasses". EyeBuyDirect:
  "If you can't see yourself clearly, you can also record a short video of yourself and try the
  glasses on the recorded video." Auglio, a vendor: for shoppers with strong prescriptions,
  "removing their glasses is not a minor inconvenience - it is genuinely disorienting". Zenni, the
  other way: "You can even keep your current glasses on during the process"
- **Source:** `work/pages/www.clearly.ca/r3-clearly-vto-howto.txt`;
  `work/pages/www.eyebuydirect.com/r2-eyebuydirect-vto.txt`;
  `work/pages/auglio.com/r3-auglio-invisible-glasses.txt` ("The Invisible Glasses Problem");
  `work/pages/www.zennioptical.com/r1-zenni-help-vto.txt` (all read 2026-12-10 by earlier agents;
  re-read by me 11:03)
- **Who and when:** Clearly, EyeBuyDirect, Auglio, Zenni; pages as read December 2026
- **Label:** COMPANY. A maker of custom glasses wrote the same in its patent: shoppers "often have
  difficulty visualizing what they try on because they need an optical prescription in the first
  place" (US9703123, Bespoke Inc, the company behind Topology; saved
  `work/pages/patents.google.com/us9703123-topology-custom-eyewear.txt`)

## 9. Privacy and consent

**9.1** The consent screen alone took 19 changelog entries, and twice it stopped the try-on
- **Evidence:** Dec 2023: "the disclaimer was, in rare cases, not displayed, which would prevent the
  experience from starting". Jul 2024: "the VTO would not properly react to the consent notice being
  validated". Oct 2024: "cropped in some iOS Safari cases". Jan 2025: "Update of the consent notice
  (disclaimer) in all languages". Aug 2025: "a shorter version of the disclaimer displayed on smaller
  mobile screens to avoid having to scroll to see the "Accept" and "Refuse" buttons"; "Users can now
  visualize the disclaimer screen after previously refusing it". Apr 2026: a sticky bar
- **Source:** changelogs page (group "consent screen" in the script's output); release-notes page,
  versions 10.1.0 and 10.11.1
- **Who and when:** Fittingbox, December 2023 to May 2026
- **Label:** COMPANY

## 10. Integration into shops and apps

**10.1** Fittingbox broke its own interface for shops in November 2023 and again in 2024
- **Evidence:** version 10.0.0 lists 40 interface names added, renamed or replaced ("sku, replaced
  by frame", "setCss(), replaced by addCss() method") and "The VTO does not start directly after
  instantiation". Sep 2024: "defaultMode is removed". Its help centre has a page "[FAQ] What should I
  do if I'm having trouble migrating to v10?"
- **Source:** changelogs page, versions 10.0.0 and 10.7.0 (the FAQ title is in the page's related
  articles; the FAQ itself not read by me)
- **Who and when:** Fittingbox, November 2023 and September 2024
- **Label:** COMPANY

**10.2** Shops' own developers wire it up wrongly, so Fittingbox added checks and warnings
- **Evidence:** Jan 2024: an "Invalid apikey" pop-up because "it happens that invalid apikeys are
  sometimes used during testing and integration phases". Mar 2024: "a warning message in console
  when calling a method without the correct number of parameters". Mar 2025: "Fixed crash happening
  when startVto was triggered before the VTO initialization callback". Jun 2025: "new console
  feedbacks for integration check (search VtoChecklist in console searchbar)". Sep 2024 and Oct
  2025: several try-ons in one page
- **Source:** release-notes page, version 10.2.0; changelogs page, versions 10.4.0, 10.9.8, 10.9.12,
  10.7.2, 10.11.6
- **Who and when:** Fittingbox, January 2024 to October 2025
- **Label:** COMPANY

**10.3** Fittingbox moved the shop's frame list and "Add to cart" inside the try-on, then fixed that
screen many times
- **Evidence:** Mar 2026: a "Native Frame Carousel" and a "Native Add to Cart button", to "reduce
  friction between discovery, try-on, and purchase". 32 changelog entries are about this shop screen
  (carousel, buttons, 3D viewer), most of them in 2026
- **Source:** release-notes page, version 11.0.0; changelogs page (group "shop screen")
- **Who and when:** Fittingbox, March to October 2026
- **Label:** COMPANY. JUDGEMENT: shoppers left the try-on to change frame or to buy, and lost the
  try-on on the way

**10.4** Help centres are full of "the button does not show" and "the camera does not open"
- **Evidence:** Auglio's help centre has a "Troubleshooting" section with articles "Common Issues with
  Try-On Button", "Incorrect Settings Related Issues", "How to remove app block from the theme", and
  "The live mode doesn't work" (needs a secure https site and a side photo of the frame; docs/07 row
  4.12). Clearly's FAQ walks shoppers through camera permission in Chrome, Firefox and Safari, then:
  "If you're still having trouble, try restarting your device." Banuba: "Web try-on needs HTTPS/TLS
  to reach the webcam"; "a full website integration with Banuba TINT takes about two weeks"
- **Source:** `work/pages/auglio.com/r1-auglio-kb-system-requirements.txt` (its menu) and
  `r1-auglio-kb-live-mode-doesnt-work.txt`; `work/pages/www.clearly.ca/r3-clearly-vto-howto.txt`;
  `work/pages/www.banuba.com/r2-banuba-how-to-build-glasses.txt` (all read 2026-12-10; re-read by me
  11:03 to 11:04)
- **Who and when:** Auglio, Clearly, Banuba; pages as read December 2026
- **Label:** COMPANY

**10.5** Links opened inside Instagram or Facebook cannot use the camera at all
- **Evidence:** Auglio's system requirements: for the Instagram and Facebook in-app browsers, "Live
  Try-on is disabled because of camera restrictions"; the same for older Android and iPhone browser
  versions. Fittingbox says the same (docs/07 row 2.15 and docs/03). Clearly: "If you have an iOS
  phone, you'll need to use Safari to access Virtual Try On."
- **Source:** `work/pages/auglio.com/r1-auglio-kb-system-requirements.txt`;
  `work/pages/www.clearly.ca/r3-clearly-vto-howto.txt` (read 2026-12-10; re-read by me 11:03)
- **Who and when:** Auglio and Clearly, pages as read December 2026
- **Label:** COMPANY

**10.6** Builders on a social platform lost everything when the platform closed it
- **Evidence:** Meta: "we have made the decision to shut down Meta Spark's platform of third party
  tools and content, effective Tuesday, January 14, 2025. This means that the Augmented Reality (AR)
  effects built by third parties – including brands and our wider community of AR Creators – will no
  longer be available beginning on this date."
- **Source:** spark.meta.com announcement (read 2026-12-11 by an earlier agent; re-read by me 11:08
  from `work/pages/spark.meta.com/r8-meta-spark-announcement.txt`)
- **Who and when:** Meta, effective 14 January 2025 (the announcement's own date is not in the saved
  copy)
- **Label:** COMPANY. Already a trap in docs/07 row 11.1; quoted here because it is a builder's own
  record

## 11. Support and operations

**11.1** Snap closed its try-on business for retailers: web try-on was "technically complex" and
needed investment it could not make
- **Evidence:** Snap's CEO to staff: "we needed to invest incrementally to support web-based
  augmented reality which is both technically complex and less-engaging for our customers"; "the
  advent of generative AI has made it easier for companies of all sizes to create try-on experiences
  for their customers and made it harder for us to differentiate our offering"; "approximately 170
  team members will no longer work at Snap"
- **Source:** Snap newsroom, note of 27 September 2023 (read 2026-12-10 by an earlier agent; re-read
  by me 11:08 from `work/pages/newsroom.snap.com/r2-snap-ares-review.txt`)
- **Who and when:** Evan Spiegel, Snap, 27 September 2023
- **Label:** COMPANY. Already in docs/07 ("What the failures teach"); new here: about 170 people of
  that business left Snap

**11.2** Fittingbox had to add field data to find problems on shoppers' devices
- **Evidence:** Nov 2023: "Fix an issue where analytics-related events were not triggered
  properly". Apr 2024: "Tracking of internal states". Dec 2024: events for "user's country,
  initialization time" and "back office monitoring for 3D Viewer module". Dec 2026: short feedback
  surveys that "appear in fewer than 1% of sessions"
- **Source:** changelogs page, versions 10.0.3, 10.5.4, 10.9.0, 10.9.1; release-notes page, version
  11.5.0
- **Who and when:** Fittingbox, November 2023 to December 2026
- **Label:** COMPANY

**11.3** Translations were steady work: 16 entries, often fixes to the consent and removal texts
- **Evidence:** languages added in batches (Arabic, Bulgarian, Swedish, Ukrainian in Mar 2024; three
  Baltic languages in Jan 2025; Thai in May 2025; Hindi and four others in Nov 2026); fixes in
  French, Italian, Czech and Chinese; removal texts fixed in Hungarian, Japanese and Chinese
- **Source:** changelogs page (group "translations", and removal entries in group "glasses removal")
- **Who and when:** Fittingbox, March 2024 to November 2026
- **Label:** COMPANY

## 12. Testing and quality

**12.1** One bug came back after its fix, and new iPhone systems had to be tested before release
- **Evidence:** removal lost after the 3D-viewer switch: fixed 17 Jun 2025, fixed again 13 Aug 2025
  (block 8.1). "Adapt of the core engine for upcoming major iOS 18 release" (Sep 2024); "Preventative
  fix for the new iOS version" (Mar 2025). Its "Known issues" page says "We currently have no known
  issue"
- **Source:** changelogs page, versions 10.9.13, 10.11.1, 10.7.4, 10.9.9;
  https://fittingbox.com/en/resources/help-center/known-issues (read 2026-12-10 23:32; saved
  `work/pages/fittingbox.com/fittingbox-help-known-issues.txt`)
- **Who and when:** Fittingbox, 2024 to 2025
- **Label:** COMPANY; that both mean weak release testing is JUDGEMENT

**12.2** The design tool's preview does not show how the try-on will run in a real browser
- **Evidence:** Snap: "The preview window in Lens Studio does not accurately reflect how a Lens will
  perform in a Web browser. Performance varies based on factors like browser optimizations, GPU
  capabilities, and device constraints." "Test across different browsers and devices to catch
  potential performance variations." DeepAR: "Users should use these measurements as a guideline and
  test within their own applications."
- **Source:** Snap web-considerations page (block 7.7); DeepAR performance page (block 1.5)
- **Who and when:** Snap and DeepAR, pages as read December 2026
- **Label:** COMPANY

**12.3** A vendor says outright that it cannot test every browser and device any more
- **Evidence:** Auglio: "we understand that it is impossible to create applications that perform
  identically, efficiently, and effectively across all browsers and versions. In addition, testing
  every browser version and device combination is no longer feasible due to the frequent deployment
  of new versions on aggressive schedules."
- **Source:** Auglio knowledge base, "System Requirements" (read 2026-12-10 by an earlier agent;
  re-read by me 11:04 from `work/pages/auglio.com/r1-auglio-kb-system-requirements.txt`)
- **Who and when:** Auglio, page as read December 2026
- **Label:** COMPANY

**12.4** Google's MediaPipe (the free face tracker under Lenskart's website try-on, per docs/02)
release notes: nothing specific to face-tracking failures found
- **Evidence:** the releases page lists engine work (GPU, WebGPU, iOS Swift rewrite of the face
  landmarker, "Run face blendshapes on CPU when using the GPU delegate"); no entry on face-tracking
  accuracy, head turns or glasses was found by me in its text
- **Source:** https://github.com/google-ai-edge/mediapipe/releases (read 2026-12-11 11:01; saved
  `work/pages/github.com/r12a-mediapipe-releases.txt`; only the first page of releases)
- **Who and when:** Google, releases as listed on 11 December 2026
- **Label:** COMPANY (what is listed); "nothing found" is a search of one page, not proof

## What this means for our design

All JUDGEMENT, drawn from the blocks named. Each point is a struggle the builders recorded, and what
we should plan for before writing code.

1. **Most of the work is around the engine, not in it.** Fittingbox's three years of changelog are
   mostly the shop's page, the consent screen, devices and browsers, missing 3D frames and
   translations (blocks 0, 6.1, 7.3 to 7.5, 9.1, 10.1 to 10.3, 11.3). Plan from day one: a small
   interface for shops that we never have to break (Fittingbox broke its own in 2023, block 10.1),
   built-in checks that tell a shop's developer what they wired wrong (10.2), and clear error states.
2. **Design the "face lost" path, do not tune it later.** Fittingbox changed its recovery three
   times in three months and still drops the glasses for about 3 s on a fast shake (1.2, docs/07
   4.15); its patent calls webcam face points "low and unstable" (1.7); WebAR.rocks and Banuba record
   smoothing a noisy signal, which costs speed on fast moves (1.4, 1.6); one kit gives up at a
   60-degree turn (1.5).
3. **Never take size from an average, and show how sure we are.** Warby Parker's patents say average
   heads and "typical features" give wrong results (2.3, 3.6); Fittingbox pulled its automatic size
   after 14 days and used gender until December 2026 (3.1); even its own measuring tool is within
   1 mm only 7 times in 10 and gives a different value on a second try (3.5); the iris alone is an
   estimate (3.7). Retailers fall back on "type your PD" (3.3).
4. **Place the frame by its real contact with the nose and ears, frame by frame.** The leaders moved
   from fixed anchor points to contact or collision between 3D shapes (2.3, 2.5); the common fault
   is frames floating off or sinking into the face (2.4, 5.5); shops are otherwise asked to place
   every frame by hand (6.3), and arm ends behind ears go wrong (4.1, docs/07 4.13). Comfort cannot
   be shown at all (2.6), so we should not claim it.
5. **The 3D frame catalogue is a production line of its own.** Weeks per batch, €9 to €250 a frame,
   thin and rimless frames not handled by photo methods, models arriving at the wrong size, and
   shops asking for frames that have no model (6.1 to 6.6, 2.2). Design the catalogue pipeline, the
   size check of each model and the "no 3D model yet" path together with the engine (as docs/07 11.10
   warns).
6. **Realism lives in lenses, clear plastic, thin metal and shadows, and must run on phones.**
   Fittingbox's graphics team needed "considerable research and development" for transparent frames
   and tinted lenses and says making them fast on the mobile web was a main challenge (5.6); reflections on thin metal decide the look
   (5.7); lenses change how the eyes look (5.8); shadows took three rounds (5.1); different shops want
   different looks (5.4); a lower-quality switch was later added (5.3). Plan quality levels per
   device from the start.
7. **Budget for browsers and devices as an ongoing cost.** Each iPhone system update needed advance
   work (7.3); black screens, memory leaks, camera quirks, Safari-only bugs and in-app browsers that
   block the camera recur across the makers read here (7.4 to 7.11, 10.5); the try-on can take the whole graphics
   chip and slow the shop's page (7.6). This needs a real-device test bench, testing on beta phone
   systems, and a cap on how much of the device we use (12.1 to 12.3).
8. **Do not start with removing the shopper's own glasses, but serve glasses wearers.** It is
   Fittingbox's most-fixed feature (12 fixes, one bug twice, 8.1), it has to invent hidden parts
   (8.2), and a big kit maker only added glasses detection in December 2025 (8.3). Yet wearers are
   told to take their glasses off and then cannot see well (8.4). Same as docs/07 11.8.
9. **The consent screen is part of the start, not a legal add-on.** At Fittingbox it took 19
   changes and twice stopped the try-on from starting (9.1). Design it with the start flow, for the
   smallest phone screen.
10. **Collect field data from shoppers' devices from day one, and own the platform.** Kit makers test
   on top phones only (7.10, 12.2); Fittingbox added start-up time, detection-failure signals and
   surveys over three years (11.2, 1.3); Meta and Snap closed what others had built on (10.6, 11.1).

## Not found / not checked

- **Warby Parker's own engineering post** on its placement method (medium.com, found by search):
  could not be opened from this PC (connection reset, empty page, and the web reader failed). Its
  help centre refused earlier. Its 2019 interview and two patents were used instead.
- **Perfect Corp's** own release notes and help centre: not checked; `perfectcorp.com` is blocked
  from this PC. Its own words on removal failures are already in docs/07 row 4.14.
- **DeepAR's changelog:** not found by me (the guessed address returned "Page Not Found").
- **Lenskart:** no engineering or technology blog post about building its try-on was found by me in
  two searches; only third-party articles, not used.
- **Zenni:** no builder's account of struggles found by me; only 2019 launch press.
- **Camweara and KiXR:** no help centre or troubleshooting pages found by me; only marketing pages.
- **Fittingbox interviews:** no interview with its founders about hard years found by me; its own
  "Expert Talks" and the co-founder's "Masterclass" were used. Its help article on migrating to v10
  was not read.
- **Conference talks** by builders on glasses try-on: none found by me in one search.
- **Luxottica:** its Glasses.com patent US9286715 (2012, saved as
  `work/pages/patents.google.com/r12a-us9286715-adjusting-vto.txt`) has only a general background
  ("presents additional challenges"), so no block. Other Luxottica patents not checked.
- **Amazon and Google:** no product team's own account of building glasses try-on found by me; only
  their patents, Amazon's seller page and Google's MediaPipe Iris post.
- **Snap's 2026 try-on blog:** only claims ("millimeter-scale accuracy"), no struggles.
- **Google MediaPipe:** only the first page of its releases was read; its GitHub issues are left to
  researcher r12b.
- **Not checked for any block:** whether the struggle is still open today. A changelog entry only
  says that a fix was made at that time; it does not say the problem is gone.
- A Retail TouchPoints article "What We've Learned from 20 Years of Trying Virtual Try-Ons" was read
  once through the web reader (the site refused the page script) and turned out to be about clothing
  try-on (Veesual), so it is not used.
- Skipped items are recorded in `docs/research/skipped-and-why.md` (rows marked r12a).

Scripts used: `scripts/r12a_group_fittingbox_changelog.py` (groups and counts Fittingbox's
changelog), `scripts/r12a_changelog_grep.py` (lists and counts changelog lines by word, used on
Banuba's), `scripts/r12a_patent_backgrounds.py` (prints a saved patent's background section).

FINISHED 11:17 (2026-12-11, clock read 11:17:58)

