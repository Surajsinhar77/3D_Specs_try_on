# r13a: Does "take the virtual glasses on and off with your hand" already exist?

Researcher r13a. Started 2026-12-11 11:23 (clock). Deadline 12:10.

The owner's idea (2026-12-11, 11:20): "user can remove the eye glass on realtime using the hand
gesture so that he she can feel real he can remove, put just like normal we are doing when we are
physical taking the glass in the store".

This file checks only one thing: does it already exist (products, papers, patents, demos)?
Labels: COMPANY (the company's own page, a claim), PAPER, PATENT, PRESS, POST, JUDGEMENT (our
reading; it names the statements it rests on). "Not found by me" means my searches did not find
it; it does not mean it does not exist.

All five questions done; the short answer is at the end ("Answer in short").

## 1. Glasses try-on products: does any let the hand put the frame on, take it off, or touch it?

**1.1** Snap's free Lens Studio "Eyewear Try-On" template draws the hand in front of the virtual
glasses when a hand passes in front of them. This is the hand hiding the frame correctly. It is
not putting the frame on or taking it off.
- **Evidence:** "Hand Occluder: Use hand segmentation to occlude the glasses when hands are in
  front of the glasses, to increase the realism of the experience."
- **Source:** https://developers.snap.com/lens-studio/features/try-on/eyewear-try-on (read
  2026-12-11 11:24; saved `work/pages/developers.snap.com/snap-eyewear-try-on-template.txt`,
  line 122)
- **Label:** COMPANY. It is a template that a lens maker switches on; it runs inside the Snapchat
  app (and Snap's Camera Kit). I did not test it.

**1.2** The same Snap template has a "product visualization" mode in which the shopper turns the
frame around on screen "similar to holding it in their hands". That is a 3D viewer moved by
touch, not by the real hand in the camera.
- **Evidence:** "This mode allows users to rotate and get a better view of the product similar to
  holding it in their hands."
- **Source:** same page and copy as 1.1, line 111
- **Label:** COMPANY

**1.3** Snap Lens Studio also ships hand tracking, hand gestures, and a ready example "Grab
Object with Hand": when the hand makes a "grab", the object follows the hand. Put together with
the eyewear template (1.1), a lens maker has the parts for "grab the glasses off the face" today.
I did not find a published lens or try-on that does it.
- **Evidence:** "Grab Object with Hand - How you can use hand gestures to create a complex
  effect"; "This example lets you grab an object (for example, the Frog with a helipad) in the
  scene"; "The Grab Trigger (SingleGestureTrigger.js) which sends out a behavior trigger when the
  action 'Grab' is detected." A tutorial (fritz.ai, snippet) said Lens Studio then tracked only one
  hand.
- **Source:** https://developers.snap.com/lens-studio/features/ar-tracking/hand/hand-tracking-templates/3d-hand-interactions
  (read 2026-12-11 11:32; saved `work/pages/developers.snap.com/snap-3d-hand-interactions.txt`,
  lines 103, 150 to 152); https://fritz.ai/creating-snapchat-lens/ (search snippet only)
- **Label:** COMPANY (the parts exist) + JUDGEMENT (that they can be joined for glasses; no example
  found by me)

**1.4** Store "AR mirrors" with eyewear already use hand gestures, but only as a touchless remote
control (to move through the menu, change product). Banuba says its mirror does eyewear with
"gesture control". Perfect Corp announced in 2020 a no-touch in-store try-on with "eight simple
hand gestures" (that release was about makeup).
- **Evidence:** Banuba: "letting shoppers try on makeup, jewelry, eyewear, headwear, and watches
  with gesture control, mask detection, and multi-face tracking." Perfect Corp (search snippet of
  the press): "navigate the virtual try-on experience with eight simple hand gestures without
  having to touch a screen".
- **Source:** https://www.banuba.com/blog/all-about-ar-mirror-technology (read 2026-12-11 11:26;
  saved `work/pages/www.banuba.com/banuba-ar-mirror-blog.txt`, lines 233, 243);
  https://us.fashionnetwork.com/news/Perfect-corp-launches-non-touch-in-store-ar-makeup-try-on-features,1239685.html
  (could not open: the site's name did not resolve from this PC; search snippet only)
- **Label:** COMPANY (Banuba, opened) + PRESS (Perfect Corp, snippet only)

**1.5** Banuba's hand-tracking product page talks of gestures that "trigger AR experience or
control interfaces", and of rings. It does not say the hand puts glasses on.
- **Evidence:** "With gesture recognition, your users can trigger AR experience or control
  interfaces with gestures." "Engage customers with virtual rings realistically placed on their
  hands".
- **Source:** https://banuba.com/technology/hand-tracking-and-gesture-recognition (read
  2026-12-11 11:25; saved `work/pages/banuba.com/banuba-hand-tracking.txt`, lines 239, 245)
- **Label:** COMPANY

**1.6** An old patent (Ming Chuan University, Taiwan, filed 2013, granted 2014 as US 8,919,955,
now lapsed for unpaid fees) uses the shopper's hand in the camera to pick a frame from an on-screen
list. The hand only selects; the glasses then follow the face. The hand does not put them on or
take them off.
- **Evidence:** "sets the highest point of the hand area 811 as a select point 813"; "After the
  select point 813 selects one of the glasses models 4 in the select area 71" (hand found by skin
  colour, then binarised)
- **Source:** https://patents.google.com/patent/US8919955B2/en (read with the assistant's web
  reader 2026-12-11 11:24; not saved)
- **Label:** PATENT

**1.7** Eyewear try-on vendors' own pages that I searched (Fittingbox, DeepAR, Camweara, GlamAR,
Banuba glasses page, Perfect Corp eyewear) did not show a "put on / take off with the hand"
feature, nor a claim that the hand in front of the frame is drawn correctly (except Snap, 1.1).
Camweara, GlamAR, Perfect Corp, Banuba and BytePlus have hand tracking, but for rings, watches and
bracelets.
- **Evidence:** searches "Fittingbox hand occlusion", "DeepAR OR Camweara OR GlamAR glasses
  try-on hand gesture control", "Banuba glasses ... hand occlusion" returned no such feature. Then
  the glasses pages themselves were opened and searched for "hand", "gesture", "occlu": Fittingbox
  (only "handle"), Banuba (only "Hand Tracking" in the site menu), Camweara, GlamAR, DeepAR and
  Jeeliz (no match at all).
- **Source:** web searches 2026-12-11 11:24 to 11:27; pages read 2026-12-11 11:32, saved
  `work/pages/fittingbox.com/fittingbox-advanced-website-r13a.txt`,
  `work/pages/www.banuba.com/banuba-glasses-vto-r13a.txt`,
  `work/pages/camweara.com/camweara-eyewear-r13a.txt`,
  `work/pages/www.glamar.io/glamar-glasses-r13a.txt`, `work/pages/deepar.ai/deepar-vto-r13a.txt`,
  `work/pages/jeeliz.com/jeeliz-home-r13a.txt`
- **Label:** JUDGEMENT, "not found by me". Only one page per vendor was searched; their demos were
  not run for this question. KiXR's site did not resolve from this PC; Perfect Corp's site gave an
  SSL error; Auglio's glasses page was not opened.

**1.8** Headsets: Apple Vision Pro and Meta Quest cover the face, so the wearer cannot see their own
face with glasses. I found no eyewear try-on that uses them for this. Meta's Ray-Ban/Oakley
"AI glasses" have an online virtual try-on (a help page on its privacy exists); nothing found about
hands.
- **Evidence:** search found only Apple's sale pages and two small iPhone photo try-on apps; Meta
  help page title "Understand AI glasses virtual try-on privacy".
- **Source:** web searches 2026-12-11 11:26; https://www.meta.com/help/ai-glasses/964762425143667/
  (title only)
- **Label:** JUDGEMENT, "not found by me"

## 2. Try-on in other categories that already uses the hand, and face + hand together

**2.1** Hand try-on is a sold, common thing for rings, bracelets, watches and nails. Several
vendors sell it: Banuba (rings), Perfect Corp (rings, bracelets, watches; stacked in one view per
its 2023 release), Camweara (jewelry and watches, says face, hand or body), GlamAR (rings,
bracelets, watches), BytePlus (rings), Snap Lens Studio (ring and wrist templates). In all of
them the item is placed on the hand; the hand does not pick the item up.
- **Evidence:** Banuba: "Engage customers with virtual rings realistically placed on their hands";
  its site menu lists "Virtual Nail Polish Try-On" (line 91). Perfect Corp release (search snippet, 2023): shoppers "try on multiple categories - rings,
  bracelets, and watch - in stacking separately and at the same time, in one hyper-realistic AR
  view".
- **Source:** `work/pages/banuba.com/banuba-hand-tracking.txt` line 239 (read 2026-12-11 11:25);
  https://www.businesswire.com/news/home/20220131005501/en and
  https://www.businesswire.com/news/home/20230913051939/en (search snippets only, 2026-12-11);
  https://www.perfectcorp.com/business/technologies/agile-hand-tracking (could not open: SSL error
  from this PC); Camweara, GlamAR: search snippets of their Shopify listing and research page
- **Label:** COMPANY + PRESS (most of these were seen as search snippets, not opened)

**2.2** Face + hand together, with the hand touching a face-worn item, already exists in one
place: Snap's free Lens Studio "Earring Try-On" template. The earrings hang on the tracked ear,
swing with physics, and the hand can touch them and hide them correctly. This is the closest thing
I found to the owner's idea, but it is earrings, it is a template inside Snapchat, and the hand
does not take the earring off.
- **Evidence:** "Hand physics and occlusion: Adding the ability to touch the earrings and occlude
  them using the hands. This is achieved by importing the Hand Physics Custom Component from the
  Assets Library."
- **Source:** https://developers.snap.com/lens-studio/features/try-on/earring-try-on (read
  2026-12-11 11:27; saved `work/pages/developers.snap.com/snap-earring-try-on-template.txt`,
  lines 106 to 107)
- **Label:** COMPANY. Not tested by me.

**2.3** Outside Snap, I found no try-on product page that says face tracking and hand tracking run
in the same view with the hand acting on a face item. BytePlus documents earrings (face) and rings
(hand) as separate abilities; Banuba lists face tracking for earrings and hand tracking for rings
without saying they run together.
- **Evidence:** search snippets: BytePlus "to try on multiple earrings, you have to add more than
  one earring tracking capability"; Banuba jewelry page lists both trackers separately.
- **Source:** https://docs.byteplus.com/en/docs/byteplus-ar/ar-try-on-features (could not open:
  name did not resolve from this PC); https://banuba.com/virtual-try-on-jewelry (snippet)
- **Label:** JUDGEMENT, "not found by me"

## 3. Research papers: hand with virtual objects, hand near the face

**3.1** Grabbing a virtual object with the bare hand, with the hand drawn correctly in front of or
behind it, from an ordinary camera, has been done in research: GrabAR (Tang, Hu, Fu, Cohen-Or;
UIST 2020). It is about objects in the room, not things worn on the face.
- **Evidence:** "Existing augmented reality (AR) applications often ignore occlusion between real
  hands and virtual objects"; "we embed the trained network in a prototyping AR system that
  supports hand grabbing of various virtual objects ... we can use bare hand to grab virtual
  objects and directly manipulate them."
- **Source:** https://arxiv.org/abs/1912.10637 (read 2026-12-11 11:28; saved
  `work/pages/arxiv.org/arxiv-1912.10637-grabar.txt`, line 16)
- **Label:** PAPER

**3.2** Tracking a hand that touches the face, in 3D, from one ordinary camera, is a young research
topic. Decaf (Max Planck Institute, SIGGRAPH Asia 2023) calls itself the first method; DICE (2024,
revised 2025) is the next one and is much faster but still needs a top desktop graphics card.
Neither is about glasses.
- **Evidence:** Decaf: "the first method ... that allows tracking human hands interacting with
  human faces in 3D from single monocular RGB videos." DICE: "our method operates at an
  interactive rate (20 fps) on an Nvidia 4090 GPU, whereas Decaf requires more than 15 seconds
  for a single image."
- **Source:** https://arxiv.org/abs/2309.16670 and https://arxiv.org/abs/2406.17988 (read
  2026-12-11 11:27; saved `work/pages/arxiv.org/arxiv-2309.16670-decaf.txt` and
  `arxiv-2406.17988-dice.txt`)
- **Label:** PAPER

**3.3** Hands in front of the body are still a known weak point even in the newest clothing
try-on research (photo try-on with diffusion models), which is why a 2024 paper was written only
about it.
- **Evidence:** "emerging approaches still struggle to effectively address the issue of hand
  occlusion (i.e., clothing regions occluded by the hand part), leading to a notable degradation of
  the try-on performance."
- **Source:** https://arxiv.org/abs/2408.12340 (VTON-HandFit; read 2026-12-11 11:28; saved
  `work/pages/arxiv.org/arxiv-2408.12340-vton-handfit.txt`, line 16)
- **Label:** PAPER

**3.4** Other near work seen only as search results (not opened): FaceSight (Tsinghua; an extra
camera on AR glasses to see hand-to-face gestures); a 2023 paper on light hand segmentation from
MediaPipe hand points for phones without graphics acceleration; a 2023 hand-object occlusion paper
that needs depth.
- **Evidence:** search result titles and snippets
- **Source:** https://pi.cs.tsinghua.edu.cn/lab/papers/FaceSight.pdf;
  https://uvadoc.uva.es/bitstream/handle/10324/61780/Lightweight-real%e2%80%91time-hand-segmentation.pdf;
  https://pure.bit.edu.cn/en/publications/real-time-hand-object-occlusion-for-augmented-reality-using-hand-/
  (search 2026-12-11 11:27)
- **Label:** PAPER (snippets only)

**3.5** A 2026 study of hand-gesture try-on on big public screens (clothing on a 3D body, not
glasses) found that what tires people in gesture control is the delay between the hand and the
picture, not the arm movement. With a low-delay pipeline, gestures were as usable as a touch
screen and felt more immersive. This supports the owner's words "how fast everything
synchronize": the delay decides if gestures feel good. It is a preprint (not yet peer reviewed),
20 and 25 people.
- **Evidence:** "interaction fatigue is primarily driven by visuomotor latency rather than the
  physical act of gesturing; our optimized low-latency gesture pipeline achieved usability
  comparable to touchscreens while delivering superior immersion and hygiene."
- **Source:** https://arxiv.org/abs/2608.23345 (Guo, Li, Lv; submitted 24 Aug 2026; read
  2026-12-11 11:33; saved `work/pages/arxiv.org/arxiv-2608.23345-beyond-the-mirror.txt`, line 16)
- **Label:** PAPER (preprint)

**3.6** I found no paper on putting virtual glasses on, or taking them off, with the hand, and no
paper on a hand in front of virtual glasses in try-on. Four searches aimed at this were run.
- **Evidence:** searches "paper hand-object interaction virtual accessory try-on grasp wear
  glasses", "eyeglasses virtual try-on paper hand occlusion fingers", "paper augmented reality face
  filter robust to hand occlusion", "take off virtual glasses AR hand ... user study" returned none.
- **Source:** web searches 2026-12-11 11:26 to 11:33
- **Label:** JUDGEMENT, "not found by me"

## 4. Patents on hand gestures in try-on

**4.1** Snap holds a granted US patent on changing AR effects on a worn clothing item by the
person's gesture in the video (US 11,670,059 B2, "Controlling interactive fashion based on body
gestures", filed 2021-09-01, granted 2023-06-06). Its examples are a shirt: colour or animation on
the shirt changes with where the hands are. It is about effects on clothing, not putting a face
item on or off.
- **Evidence:** abstract: "detecting a gesture performed by the person in the video; and modifying
  the one or more augmented reality elements that have been applied to the fashion item worn by the
  person based on the gesture performed by the person." Example: "adjusting a color of the shirt or
  background based on a position of a user's hand relative to the shirt".
- **Source:** https://patents.google.com/patent/US11670059B2/en (read 2026-12-11 11:29; saved
  `work/pages/patents.google.com/patent-US11670059B2-snap-gesture-fashion.txt`, lines 44 to 97,
  222 to 223)
- **Label:** PATENT

**4.2** Snap also holds a granted patent on finding the real glasses a person wears, erasing them
from the video, and putting virtual glasses in their place (US 11,954,762 B2, "Object replacement
system", filed 2022-01-19, granted 2024-04-09). No hand gesture is part of it. It matters because
"take my real glasses off" is done by software here, not by the hand.
- **Evidence:** "a new image or video in which the real-world eyeglasses are removed from the
  depiction of the user and then the AR eyeglasses or sunglasses can be added"
- **Source:** https://patents.google.com/patent/US11954762B2/en (read 2026-12-11 11:29; saved
  `work/pages/patents.google.com/patent-US11954762B2-snap-object-replacement.txt`, lines 41 to 84,
  212)
- **Label:** PATENT

**4.3** Huawei holds a European patent on using the hand over the face, seen by the phone's front
camera, as an input (EP 3 847 531 B1, "Hand-over-face input sensing for interaction with a device
having a built-in camera", priority 2019-01-31, granted 2025-03-26). Google Patents marks the
family "Family has litigation". It is about controlling the phone, not try-on, but a "hand to the
face" trigger for glasses would come near it.
- **Evidence:** title; "relates ... to hand-over-face input sensing for such interaction";
  assignee Huawei Technologies Co Ltd; "Family has litigation"
- **Source:** https://patents.google.com/patent/EP3847531B1/en (read 2026-12-11 11:29; saved
  `work/pages/patents.google.com/patent-EP3847531B1-hand-over-face.txt`, lines 40 to 75, 145)
- **Label:** PATENT. Claims not read; whether a glasses gesture would fall under them is not
  judged here.

**4.4** The Ming Chuan University patent (1.6) is the only glasses try-on patent I found that uses
the hand at all; the hand only picks the frame from a list. Warby Parker has a filing on removing
real spectacles from the picture before try-on (US 2024/0005387 A1, "Systems and methods for
spectacle removal and virtual try-on"); seen only as a search result; no hand in the snippet.
- **Evidence:** see 1.6; Warby Parker: search snippet "detects and removes any existing
  spectacles using a combination of multiple modules or neural networks before superimposing a
  selected frame"
- **Source:** 1.6; https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12694442
  (search result, not opened)
- **Label:** PATENT (Warby Parker: snippet only)

**4.5** I found no patent that claims putting virtual glasses on, or taking them off, with a hand
movement. Four patent searches were run through the web search, not through a patent database's
own full-text search.
- **Evidence:** searches 2026-12-11 11:24 to 11:30 (see the queries in 1.6, 4.1 to 4.4)
- **Source:** web searches
- **Label:** JUDGEMENT, "not found by me". A proper freedom-to-operate search was not done.

## 5. Demos, hobby projects and announcements

**5.1** Small hobby projects already change the virtual glasses by a hand sign in front of a
webcam. A hackathon project (Duke Ignite, Flask + OpenCV) cycles frames while the fingers are up;
another (Parneet Sandhu, MediaPipe face + hand) places glasses and uses hand signs only for
brightness and a screenshot. These are flat pictures on the face, not 3D, and the hand does not
touch the glasses.
- **Evidence:** Duke: "Uses handing tracking and gesture recognition to allow the user to switch
  between different types of glasses by making specific hand gestures in front of the webcam:
  fingers up: keep changing glasses; fingers down: stop." Parneet: "Screenshot Capture: Capture a
  screenshot by performing a thumbs-up gesture with the left hand."
- **Source:** https://github.com/Donis666/duke-ignite-opencv (read 2026-12-11 11:31; saved
  `work/pages/github.com/github-duke-ignite-opencv.txt`, lines 141 to 153);
  https://github.com/parneet-sandhu/virtual-try-on (saved
  `work/pages/github.com/github-parneet-virtual-try-on.txt`, lines 137 to 139)
- **Label:** COMPANY (here: the authors' own pages; not run by me)

**5.2** "Remove the glasses" is already sold, but for the shopper's REAL glasses, removed by
software, not by the hand: Fittingbox "Frame Removal" (says real time, "16 international
patents"), Auglio "Invisible Glasses", Even Realities' try-on for its G2, Perfect Corp "AI Glasses
Removal" (title only), and Snap's patent (4.2).
- **Evidence:** Fittingbox: "Frame Removal is a unique and powerful module of Fittingbox Virtual
  Try-On that virtually removes the glasses worn on the user's face. It replaces them with a 3D
  digitized frame in real time". Auglio: "digitally remove existing eyeglasses or frames from a
  user's face in real time". Even Realities: "automatically detect and digitally remove your
  current glasses from the preview".
- **Source:** https://fittingbox.com/en/glasses-virtual-try-on/advanced-website/frame-removal
  (read 2026-12-11 11:31; saved `work/pages/fittingbox.com/fittingbox-frame-removal-2.txt`, lines
  44 to 57); https://auglio.com/en/news/article/47-frame-removal-try-on-glasses-without-taking-yours-off
  (saved `work/pages/auglio.com/auglio-frame-removal.txt`, line 58);
  https://evenrealities.com/blogs/buyers-guide/ai-glasses-virtual-try-on (saved
  `work/pages/evenrealities.com/evenrealities-ai-glasses-try-on.txt`, lines 36 to 39);
  https://www.perfectcorp.com/business/blog/general/ai-glasses-removal-virtual-try-on (search
  result title only)
- **Label:** COMPANY

**5.3** Instagram is no longer a place where outside makers publish such effects: Meta said it
would close its Spark AR platform for third-party effects on 14 January 2025. TikTok's Effect House
has a hand tracker and face tracking; Snap Lens Studio has both (1.3, 2.2). I found no published
Snapchat, TikTok or Instagram effect in which the hand picks up glasses or takes them off.
- **Evidence:** search snippets: Meta "would shut down Meta Spark's platform of third party tools
  and content, effective Tuesday, January 14, 2025"; Effect House: "select AR Tracking/Hand
  Tracker from the dropdown list".
- **Source:** https://spark.meta.com/blog/meta-spark-announcement/ and
  https://techcrunch.com/2024/08/27/creators-are-angered-by-metas-spark-ar-shutdown-saying-theyll-be-out-of-work-with-little-notice
  (search snippets, 2026-12-11 11:30; not opened); TikTok: search snippets only
- **Label:** PRESS + COMPANY (snippets) + JUDGEMENT ("not found by me" for the effect)

**5.4** A Snap community post shows makers building "grab a virtual object with the hand" lenses
(a sword held by the hand, using Snap's hand interaction "grab" function). Nothing found about
grabbing glasses.
- **Evidence:** search snippet: a creator building a filter where a virtual sword is grabbed by
  the hand and follows the wrist, using "the hand interaction asset ... grab object function".
- **Source:** https://community.snap.com/snapar/discussion/comment/536 (search snippet,
  2026-12-11 11:30; not opened)
- **Label:** POST (snippet only)

**5.5** I found no demo video, press story or LinkedIn post of "put virtual glasses on, or take
them off, with your hand" in a try-on. Searches were made for YouTube, Reddit, LinkedIn and
general web; YouTube, Reddit and LinkedIn were not searched inside their own sites.
- **Evidence:** four searches 2026-12-11 11:29 to 11:31 returned none
- **Source:** web searches
- **Label:** JUDGEMENT, "not found by me"

## Answer in short

**Does it exist?** Not found by me. I found no glasses try-on, on the web or in an app, where the
shopper takes the virtual frame off the face, or puts it on, with the hand, and the frame moves
with the hand. No paper, patent, demo video or press story of it either. (JUDGEMENT; rests on 1.7,
3.6, 4.5, 5.5. These are searches, not proof that it does not exist anywhere.)

**Who is closest?**
- Snap (Snapchat, Lens Studio) has every part, but not joined for glasses: the eyewear template
  draws the hand in front of the frame (1.1); the earring template lets the hand touch the
  earring and hide it, face and hand at the same time (2.2); a "Grab Object with Hand" example
  makes an object follow the hand after a grab (1.3); Snap also patented erasing real glasses
  (4.2) and gesture-driven effects on worn clothes (4.1). Snap could build the owner's feature
  fastest. It runs inside the Snapchat app or Snap's kit, not as a plain web page (1.1).
- Store AR mirrors (Banuba, Perfect Corp) use hand gestures only as a no-touch remote control,
  to move through the menu (1.4).
- Hobby webcam projects change a flat 2D frame by a hand sign (5.1); a 2013 patent picks the frame
  with the hand from a list (1.6).
- "Remove the glasses" is sold today only for the shopper's REAL glasses, erased by software, not
  by the hand: Fittingbox Frame Removal, Auglio, Even Realities (5.2).
- Research: grabbing virtual objects with correct hand overlap (GrabAR, 3.1); 3D tracking of a hand
  touching the face (Decaf, DICE, 3.2), which still needs a top desktop graphics card (DICE: 20
  pictures a second on an Nvidia 4090).

**What would be new if we do it?** (JUDGEMENT; rests on the statements named)
1. The take-off and put-on itself: the 3D frame leaves the face with the fingers, stays in the
   hand, and goes back to the right fit on the nose and ears. Not found anywhere (1.7, 5.5).
2. The hand drawn correctly in front of and behind the frame, live, in a plain web page on a
   cheap phone or laptop. Only Snap's template claims the "in front" part, inside Snapchat (1.1);
   none of the eyewear specialists' pages I opened claims it (1.7).
3. The speed: a 2026 study says gestures feel good or bad mainly by the delay between hand and
   picture (3.5). That matches the owner's "how fast everything synchronize".

**Watch out (for the owner's decision, not a finding about the market):**
- Snap holds the parts and patents near this (4.1, 4.2); Huawei holds a patent on hand-over-face
  input whose family has litigation (4.3). Their claims were not read; no freedom-to-operate check
  was done.
- 3D hand-touching-face tracking is still research and heavy (3.2); making it run on a cheap
  phone is the hard part. That is for the other researchers (r13b to r13d) to judge.

## Not found / not checked

- No product was tested hands-on for this question; no Snapchat lens was opened (needs the app
  and an account).
- Pages that could not be opened from this PC: Perfect Corp (SSL error), 8th Wall (moved to
  8thwall.org, SSL error), BytePlus docs, KiXR, Fashion Network (name did not resolve). Written in
  `docs/research/skipped-and-why.md`.
- Only one page per eyewear vendor was searched for "hand", "gesture" and "occlusion" (1.7).
  Auglio's and Perfect Corp's glasses pages were not opened; KiXR not checked.
- YouTube, Reddit, LinkedIn, X and the TikTok effect library were not searched inside their own
  sites; only through the general web search.
- Patents: found only through the general web search. No full-text search in a patent database
  (Google Patents' own search, Espacenet, WIPO, China's CNIPA). One Chinese-language search, none
  in Japanese or Korean. Claims of the patents in section 4 were not read.
- Apple Vision Pro and Meta Quest: one search only (1.8).
- Whether Meta's Spark AR shutdown went ahead on 14 January 2025 was not checked after the date
  (5.3: press from August 2024 only).

FINISHED 11:34 (clock)
