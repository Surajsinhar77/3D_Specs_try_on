# r13d: Taking the glasses off and on by hand gesture in live try-on: the case against, and where it fits

Started 2026-12-11 11:24 (clock). Researcher r13d. Research only: no download, no install, no login.

The idea, in the owner's words (2026-12-11, 11:20): "user can remove the eye glass on realtime
using the hand gesture so that he she can feel real he can remove, put just like normal we are
doing when we are physical taking the glass in the store how we are testing ... at the end real and
fast is matter, how fast everything synchronize and how real it feel".

My part is the owner's rule 3: argue against the idea first, with evidence, then judge where it
fits. Three other researchers cover the market (r13a), the technique (r13b) and user value (r13c).

Labels: COMPANY (a company's own page), PAPER, PRESS, POST, LAW (a statute's own text),
FROM DOCS/07 (a row of `docs/07-LIVE-3D-GLASSES-TRY-ON-RESEARCH-REPORT.md`, which says how each
row was checked), JUDGEMENT (mine; it names the statements it rests on).

## 1. The strongest arguments against

**1.1** No pain found in our research asks for this. The shopper and seller pains in docs/07
section 2 are about size, glasses wearers, live versus photo, realism, the law, vendor lock-in, the
3D catalogue and slow loading. Not one is "I cannot take the virtual frame off and put it on"
- **Evidence:** docs/07 rows 2.1 to 2.4 (wrong size), 2.5 and 2.6 (glasses wearers cannot see the
  screen), 2.8 (live-only), 2.9 (not like a photo), 2.10 (class actions), 2.11 and 2.12 (vendor
  lock-in), 2.13 (catalogue), 2.15 (slow loading, old phones). Row 2.28 sums them up
- **Source:** `docs/07-LIVE-3D-GLASSES-TRY-ON-RESEARCH-REPORT.md` section 2 (read 2026-12-11
  11:22)
- **Label:** FROM DOCS/07, and JUDGEMENT that none of these is fixed by a gesture. I did not search
  shopper posts for "take off virtual glasses"; r13c covers shoppers

**1.2** It fixes none of the weak points that our own tests measured. Each learning in docs/07
section 10 is untouched by a gesture: start-up (10.1), frame rate (10.2), fast moves (10.3), turns
(10.4), weak devices (10.5), true size (10.6), glasses wearers (10.7), realism (10.8), consent
(10.9). The owner's goal is "real and fast"; the gesture adds work on the "fast" side
- **Evidence:** docs/07 rows 10.1 to 10.9 and the owner's words "at the end real and fast is
  matter"
- **Source:** docs/07 section 10; the owner's message of 2026-12-11 11:20
- **Label:** JUDGEMENT, resting on rows 10.1 to 10.9

**1.3** A hand in front of the face is exactly what makes face trackers lose the face. One vendor
even tells shoppers to wave a hand over the camera to force its fit to start again. A "take off"
move puts the hand over the eyes and the nose bridge, the very points the frame hangs on
- **Evidence:** Acep TryLive's start page, tip 4: "Wave your hand in front of the camera if the
  fitting is incorrect" (so the hand breaks the current fit). A face-analysis paper: "the
  performance of existing approaches is challenged by facial occlusions" (Hand2Face, 2017). Our
  worst measured failure is of the same kind: when Fittingbox loses the face it is gone 2.9 to 3.4 s
  (docs/07 row 4.15)
- **Source:** `docs/research/r5-hands-on-every-product.md` section 17 (TryLive, tested 2026-12-11
  02:38); https://arxiv.org/abs/1708.00370 (read 11:26, saved
  `work/pages/arxiv.org/r13d-hand2face-abstract.txt`); docs/07 row 4.15
- **Label:** COMPANY (TryLive's tip), PAPER, FROM DOCS/07. That a take-off move breaks OUR tracker
  is JUDGEMENT: not tested

**1.4** It adds a large download. Google's free hand model is more than twice the size of its face
model, and on its own it breaks our start-up target of "under 5 MB by the first glasses"
- **Evidence:** File sizes read from Google's model server (header only, nothing downloaded): hand
  model `hand_landmarker.task` 7,819,105 bytes (7.8 MB); face model `face_landmarker.task`
  3,758,596 bytes (3.8 MB); gesture model `gesture_recognizer.task` 8,373,440 bytes (8.4 MB). Our
  target: under 5 MB by the first glasses (docs/07 row 10.1); Fittingbox needed 14.9 MB (row 8.24)
- **Source:** storage.googleapis.com/mediapipe-models/... (HEAD requests 2026-12-11 about 11:27;
  saved `work/pages/storage.googleapis.com/r13d-model-sizes-headers.txt`); docs/07 row 10.1
- **Label:** COMPANY (Google's server), FROM DOCS/07. JUDGEMENT: it can be loaded after the first
  glasses show, or only when the shopper asks for it; then start-up is not hurt, but it is still
  more to download on a slow network (row 9.6: 95 s for Fittingbox on simulated Slow 4G)

**1.5** It adds work to every camera picture. On a Pixel 6 (a 2021 Google phone, not a cheap one)
the hand model alone takes 12 to 17 ms; at 30 pictures a second the whole budget for one picture is
33 ms, and the face model and the drawing must fit in it too
- **Evidence:** Google's page: "On-device benchmark · Pixel 6 HandLandmarker (Full, FP16) CPU
  17.12ms GPU 12.27ms". 1000 ms / 30 = 33 ms. For scale, Google's hair mask took 52 to 58 ms on the
  same phone (docs/05, row 6 of its table). Fittingbox fell to 7.5 pictures a second at Chrome's 6x
  slowdown (docs/07 row 8.30). No try-on has been measured on a real cheap phone (row 12.1)
- **Source:** https://ai.google.dev/edge/mediapipe/solutions/vision/hand_landmarker (read 11:25,
  saved `work/pages/ai.google.dev/r13d-mediapipe-hand-landmarker.txt`, line 189 to 191);
  `docs/05-CLAIM-CHECK.md` line 606; docs/07 rows 8.30, 12.1
- **Label:** COMPANY (Google's benchmark), FROM DOCS/07. JUDGEMENT: on a cheap phone, hand tracking
  on every picture would likely cut the frame rate below our 30 a second target (10.2), unless the
  hand model runs only now and then (for example only when a hand is near the face). Not measured

**1.6** "Feeling real" is not proven to sell glasses. Our research found no independent controlled
test that try-on itself raises sales, so a feature whose case is "feels more real" rests on an
unproven chain (gesture, then feeling, then sales)
- **Evidence:** docs/07 rows 2.17 (the only A/B test was reported by the vendor), 2.27 (no
  independent controlled test found), 11.9 (the trap of assuming try-on raises sales)
- **Source:** docs/07 rows named
- **Label:** FROM DOCS/07

**1.7** Part of AR's effect on shoppers is novelty, and novelty wears off with use. A "wow" gesture
is mostly novelty
- **Evidence:** Yim, Chu and Sauer (2017), with sunglasses and watches: AR beat a normal website "by
  generating greater novelty, immersion, enjoyment, and usefulness, resulting in positive attitudes
  toward medium and purchase intention" (lab study; purchase intention, not purchases). A 2024 study
  in the Journal of Business Research (Söderström and others) tested "if the proposed effects are
  subject to erosion over repeated use": vividness had "a stronger effect on affective responses for
  first-time users compared to habitual users"
- **Source:** https://econpapers.repec.org/RePEc:eee:joinma:v:39:y:2017:i:c:p:89-103 (read 11:27,
  saved `work/pages/econpapers.repec.org/r13d-yim-2017-abstract.txt`); the 2024 study ONLY from a
  search-result summary: its pages (ideas.repec.org, sintef.no) did not open from this PC
- **Label:** PAPER (Yim: abstract read). The 2024 study: PAPER, but NOT OPENED, search summary only

**1.8** Playful AR features did not save the big platforms' try-on business. Snap's own template
already draws the hand in front of the glasses "to increase the realism", and Snap has hand
gestures in its tools, yet Snap closed its paid try-on unit for retailers, calling web AR
"less-engaging"; Meta shut all brand-made AR effects
- **Evidence:** Snap's template: "Hand Occluder: Use hand segmentation to occlude the glasses when
  hands are in front of the glasses, to increase the realism of the experience." Snap's memo: web AR
  "is both technically complex and less-engaging for our customers" (docs/07 row 4.1). Meta Spark
  shut on 14 Jan 2025 (row 4.3). Snap's hand gestures in Lens Studio: r13a statement 1.3
- **Source:** `docs/research/r12a-builders-own-records.md` statement 4.1 (Snap template, saved
  `work/pages/developers.snap.com/r4-snap-eyewear-template-4.55.txt`); docs/07 rows 4.1, 4.3;
  `docs/research/r13a-gesture-tryon-market-check.md` 1.3
- **Label:** COMPANY and FROM DOCS/07. JUDGEMENT: this does not prove gestures are useless; it
  shows that having hand features was not what decided whether retailers paid

**1.9** The store comparison is weaker than it looks. In a store a shopper takes a frame off to
see the bare face and to pick up the next frame. Online, both are one tap, with no chance of a
wrong trigger. A gesture adds a new way to fail: the frame jumps off when the shopper only
scratches the nose or pushes back hair
- **Evidence:** The owner's NEXA project (webcam hand gestures): false triggers came "from ordinary
  hand movements around the real gesture", and NEXA "treated a false trigger as far worse than a
  missed gesture" (r13c statements 1.7, 1.8). In NEXA, room light, a slow computer and the picture
  edge each stopped gestures (r13c 1.1 to 1.3)
- **Source:** `docs/research/r13c-gesture-tryon-user-value-and-nexa-lessons.md` Part 1 (read
  11:27, being written by r13c)
- **Label:** JUDGEMENT, resting on r13c's NEXA statements (r13c's evidence, not mine)

**1.10** It does not help glasses wearers, the group with the clearest unsolved pain. The natural
move "take off my real glasses" is the very moment they can no longer see the screen. And live
removal of real glasses is already the hardest, most failure-prone step; a hand over the face during
it adds risk
- **Evidence:** "If they take their glasses off, the screen turns blurry" (Perfect Corp, docs/07
  row 2.5). Every removal maker names failure cases (4.14); Fittingbox's removal at Specsavers
  showed a smeared double face for seconds (4.19); docs/07 calls live removal first a trap (11.8)
- **Source:** docs/07 rows 2.5, 4.14, 4.19, 11.8
- **Label:** FROM DOCS/07, and JUDGEMENT on what it means for the gesture

**1.11** On a phone, one hand holds the phone. The gesture must then be done one-handed, close to
the lens, often half out of the picture, while the phone shakes
- **Evidence:** r13c Part 5 ("The phone case: one hand holds the phone"); NEXA lost the hand "near
  the edge of the picture, and it stayed lost" (r13c 1.3)
- **Source:** `docs/research/r13c-gesture-tryon-user-value-and-nexa-lessons.md`
- **Label:** JUDGEMENT, resting on r13c

**1.12** It adds a second body part to the biometric risk. The Illinois law that already brings
class actions against glasses try-on (docs/07 row 2.10) names "hand ... geometry" next to "face
geometry". Details in section 5
- **Evidence:** "'Biometric identifier' means a retina or iris scan, fingerprint, voiceprint, or
  scan of hand or face geometry" (740 ILCS 14/10)
- **Source:** see 5.1
- **Label:** LAW (search-result text; the state site did not open from this PC)

## 2. The strongest arguments for

**2.1** One peer-reviewed study says AR helps shoppers because it gives "simulated physical
control", which creates a feeling of being there ("spatial presence"), and that feeling predicts
how comfortable shoppers feel with their decision. Handling the frame by hand is a direct form of
physical control, so this is the best academic support for the owner's idea
- **Evidence:** Hilken and others (2017): "AR-based service augmentation enhances customer value
  perceptions by simultaneously providing simulated physical control and environmental embedding.
  The resulting authentic situated experience, manifested in a feeling of spatial presence,
  functions as a mediator and also predicts customer decision comfort." Also: "the positive effect
  on decision comfort is attenuated by customers' privacy concerns"
- **Source:** Journal of the Academy of Marketing Science 45(6), abstract at
  https://ideas.repec.org/a/spr/joamsc/v45y2017i6d10.1007_s11747-017-0541-x.html (read 11:28,
  saved `work/pages/ideas.repec.org/r13d-hilken-2017-abstract.txt`). Full text behind a paywall
- **Label:** PAPER (abstract only). Caution: the abstract does not say what "physical control"
  meant in the study (whether hand gestures or just the product following the head), nor which
  product; I did not check. It measures "decision comfort", not sales. And its own privacy caution
  points against adding hand tracking (1.12)

**2.2** Interactivity raises immersion in AR, and immersion raises how useful and enjoyable
shoppers find it, in a study that used sunglasses
- **Evidence:** Yim and others (2017): "immersion mediates the relationship between
  interactivity/vividness and two outcome variables — usefulness and enjoyment in the AR condition"
- **Source:** abstract, address and saved copy in 1.7
- **Label:** PAPER (abstract only). It does not test gestures; "interactivity" there is AR in
  general

**2.3** The hand IS a realism problem, even without any gesture feature. When a shopper touches the
face, pushes back hair or adjusts the frame (natural moves in a mirror), a try-on that does not know
where the hand is draws the frame over the fingers. Snap treats hiding the glasses behind the hand
as a realism part
- **Evidence:** Snap: "Hand Occluder: Use hand segmentation to occlude the glasses when hands are in
  front of the glasses, to increase the realism of the experience." Not found on the eyewear
  vendors' pages that r13a searched (r13a 1.7)
- **Source:** r13a statements 1.1 and 1.7 (saved
  `work/pages/developers.snap.com/snap-eyewear-try-on-template.txt`, line 122)
- **Label:** COMPANY, and JUDGEMENT that a hand drawn behind the frame breaks the "real" feeling
  the owner wants. Not tested on any product by me

**2.4** A visible, felt difference can win a chain in a side-by-side test. Specsavers picked
Fittingbox after testing its glasses-removal tool side by side. A smooth "take it off, put it on"
could be such a demo moment
- **Evidence:** Specsavers' director: "we tested the performance side by side, not only with the
  previous performance of the old tool but also against the other markets" (docs/07 row 5.1)
- **Source:** docs/07 row 5.1
- **Label:** FROM DOCS/07. That a gesture would win such a test is JUDGEMENT with no evidence: what
  Specsavers chose for was a fix to a real pain (blurry screen for glasses wearers), not a gesture

**2.5** In a store, on a mirror or tablet, a touchless control has a real use, and vendors already
sell hand-gesture control there
- **Evidence:** Banuba's AR mirror does eyewear "with gesture control" (r13a 1.4). Perfect Corp
  added "eight simple hand gestures" for no-touch in-store try-on on 31 Aug 2020, framed as hygiene
  during COVID (makeup, not glasses)
- **Source:** r13a statement 1.4 (Banuba saved `work/pages/www.banuba.com/banuba-ar-mirror-blog.txt`);
  Perfect Corp: businesswire.com release 20200831005266 refused this reader (HTTP 403; the empty
  refusal copy was deleted), so only search-result summaries were read
- **Label:** COMPANY (Banuba), PRESS (Perfect Corp, search summary only). JUDGEMENT: this supports
  gestures as a remote control on a store screen (docs/07 option 9.4), not as "taking the glasses
  off the face"

**2.6** Nobody among the eyewear specialists was found to offer it, so it would be a visible
difference in a demo
- **Evidence:** r13a 1.7: Fittingbox, DeepAR, Camweara, GlamAR, Banuba and Perfect Corp eyewear
  pages showed no "put on / take off with the hand" feature
- **Source:** `docs/research/r13a-gesture-tryon-market-check.md` 1.7
- **Label:** JUDGEMENT ("not found" by r13a, searches only). Against it: docs/07 row 11.2 warns
  that being different on smoothness alone did not decide who won; this may be the same

## 3. The sellers' view

**3.1** What sellers were seen choosing vendors for, in our research: a fix to a real pain (glasses
removal for prescription wearers), the size of the 3D frame library, part-ownership of the vendor,
building their own, and advertising return. No seller was seen choosing for interactivity or
gestures
- **Evidence:** docs/07 rows 5.1 (Specsavers, removal), 5.3 (195,000+ frames), 5.4 (Fielmann 20%
  stake), 5.6 to 5.8 (Warby Parker, EssilorLuxottica, Amazon build their own), 5.9 (Zenni on
  Snapchat: "42% higher return on ad spend"). docs/07 "Why these won": "The winners in the market
  did not win on tracking alone"
- **Source:** docs/07 section 5a
- **Label:** FROM DOCS/07; "no seller chose for gestures" is JUDGEMENT from what was found, not a
  search of every case study

**3.2** Sellers do pay extra for realism, as paid add-ons. Fittingbox sells shadows only in its
"Premium Experience" licence and sells paid "Premium Positioning" for the arms when the head moves.
So a realism feature can be a paid module; but none of Fittingbox's paid extras found is a gesture
- **Evidence:** docs/07 rows 2.9 and 10.8 (shadows "for Premium Experience licenses"), 13.4
  ("Premium Positioning")
- **Source:** docs/07 rows named
- **Label:** FROM DOCS/07. Whether any seller pays for these extras, and how much, is not known

**3.3** Sellers measure try-on by sales and bookings, not by how real it feels. The vendor's own
case study reports conversion and appointments; Fittingbox's marketing head said the in-store
effect is "hard to measure"
- **Evidence:** Fielmann A/B test, as reported by the vendor: sunglasses conversion "up to 3x"; users
  "twice more likely to book an appointment" (docs/07 row 2.17); "hard to measure ... because it is
  reliant on the staff" (row 2.24)
- **Source:** docs/07 rows 2.17, 2.24
- **Label:** FROM DOCS/07. JUDGEMENT: a gesture would have to show up in those numbers (conversion,
  bookings, returns) to be sold; it has no measure of its own that a buyer already uses

**3.4** Not found by me: any seller, optician or store manager asking for gestures, or for a more
"physical" try-on, in a post, case study or interview. docs/07 already notes that no seller was
asked anything (row 2.27, section 12)
- **Evidence:** the searches in this file and r13a's; docs/07 rows 2.27 and 9 ("Not known")
- **Source:** as named
- **Label:** JUDGEMENT ("not found by me"; one round of searches is not proof)

**3.5** JUDGEMENT: today the gesture is a demo feature for sellers, not a reason to pay more. It
could become a reason only for an in-store screen (touchless control, 2.5) or if a test shows it
moves conversion (3.3). Rests on 2.5, 3.1 to 3.4

## 4. Where it fits, and the smallest test

**4.1** JUDGEMENT: split the idea in two. Part A, "the hand is seen correctly" (the frame is hidden
behind fingers that pass in front of it, and the tracker does not drop the glasses when a hand
touches the face), belongs to the core product's realism and robustness work. Part B, "a gesture
takes the glasses off and puts them on", is a later add-on and a research demo, not core
- **Evidence:** Part A: the hand-over-face failure is real (1.3) and Snap calls hand occlusion a
  realism part (2.3); it serves the owner's "real" and our targets 10.3 (never lose the face) and
  10.8 (look like a photo). Part B: no pain asks for it (1.1), it fixes no measured weak point (1.2),
  costs download and frame time (1.4, 1.5), and no seller was seen paying for it (3.1 to 3.4)
- **Source:** statements named
- **Label:** JUDGEMENT

**4.2** JUDGEMENT: the order of work, with the gesture placed honestly. Each earlier item is a
measured gap in docs/07 section 10; the gesture is not
- (1) Consent before the camera and clear failure messages (10.9): legal risk, and cheap to do
- (2) Fast, light start: first glasses under 1.5 s, under 5 MB (10.1)
- (3) Every camera picture shown, 30 a second, little delay (10.2); and weak devices (10.5)
- (4) Never lose the face on fast moves (10.3), now INCLUDING a hand passing over the face (Part A)
- (5) True size, the same every session (10.6)
- (6) Realism by default: shadow, lens, arm-to-ear, and the hand drawn in front of the frame (10.8,
  Part A)
- (7) Glasses wearers (10.7)
- (8) Then, and only if the tests in 4.3 pass: the take-off / put-on gesture (Part B), first as an
  in-store screen mode (2.5), loaded only on demand so it cannot slow the start (1.4)
- **Evidence:** docs/07 rows 10.1 to 10.10; statements 1.3 to 1.5, 2.3, 2.5 here
- **Source:** docs/07 section 10
- **Label:** JUDGEMENT

**4.3** The smallest tests that would prove or kill it. The pass limits are written here, before any
run (NEXA rule, section 3 of `memory/nexa-4-mistakes-not-to-repeat.md`)
- **Test 1, on our rig, no people needed (kills or keeps Part A):** add a hand to the rig's
  rendered head video (`scripts/rig/`, Stage 1 makes head videos with ground truth; Stage 2 feeds
  them to Chrome as a fake camera): a hand rises, covers the eyes and nose bridge for 1 s, and
  leaves, at normal speed. Run the products already measured (Fittingbox, Warby Parker, Auglio,
  ShopAR, Jeeliz) and later ours. Measure, per run: share of pictures with the glasses missing or
  more than 5 px off while the hand covers the face; time until the glasses are back after the hand
  leaves. **Pass for our product:** glasses back within 0.3 s after the hand leaves (the same limit
  as 10.3), and the frame drawn behind the fingers, not over them, in every covered picture judged
  by eye. **Kill sign for Part B:** if our own tracker cannot pass this, a "take off" gesture,
  which covers the face on purpose, cannot work smoothly either. Caution: a rendered hand is cleaner
  than a real one (the rig's camera noise is drawn, README line 157)
- **Test 2, cost (kills Part B on cheap devices):** frame rate and picture delay with the hand
  model on and off, at Chrome's 6x slowdown and then on one real cheap Android phone. **Pass:** the
  hand model costs at most 10% of the frame rate and the rate stays at 15 a second or more at 6x
  (the 10.5 target); it is not loaded before the first glasses (start under 5 MB, 10.1)
- **Test 3, five real people (usability only, not sales):** each does "take the frame off, look,
  put it back on" with the gesture and with a plain button, order swapped between people, on a
  laptop and on a phone held in one hand; then 2 minutes of normal looking with hands moving
  naturally (touch the nose, push back hair). **Pass:** at least 4 of 5 succeed with the gesture
  on the first or second try on both devices; zero false take-offs in the 2 minutes for every
  person; at least 4 of 5 say the gesture felt more like a store than the button. **Kill:** 2 or
  more false take-offs in total, or a majority preferring the button
- **What would count as proof that it sells:** only the built-in A/B test of 10.14 (half the
  shoppers with the gesture, half without, on a live seller site), measured on conversion or
  bookings (3.3). Five people cannot show that
- **Source:** docs/07 rows 10.1, 10.3, 10.5, 10.14; `scripts/rig/README.md` (Stages 1 and 2,
  line 157)
- **Label:** JUDGEMENT (the limits are mine, set from docs/07's targets; none was run)

## 5. Patents and legal risks

**5.1** The Illinois biometric law, which already brings class actions against glasses try-on,
lists hand geometry as a biometric identifier, beside face geometry. Tracking the hand adds a
second identifier to the same consent and data-keeping duties
- **Evidence:** 740 ILCS 14/10: "'Biometric identifier' means a retina or iris scan, fingerprint,
  voiceprint, or scan of hand or face geometry." Penalties: "$1,000 per negligent violation and
  $5,000 per intentional or reckless violation"; courts in 2024 and 2026 refused the health-care
  defence for frame try-on, called "aesthetic, not medical" (docs/07 row 2.10)
- **Source:** statute text from the search results for lig.ilga.gov/legislation/ilcs/documents/074000140K10.htm
  (11:24); the state sites (lig.ilga.gov, ilga.gov) timed out from this PC, Justia refused (HTTP
  403; empty copy deleted), FindLaw did not resolve. docs/07 row 2.10 for the cases
- **Label:** LAW (search-result text, NOT opened on the state's site) and FROM DOCS/07

**5.2** Texas's biometric law has the same wording: "record of hand or face geometry", with consent
needed before capture for a commercial purpose
- **Evidence:** Tex. Bus. and Com. Code 503.001: a "biometric identifier" is "a retina or iris scan,
  fingerprint, voiceprint, or record of hand or face geometry"; a person must inform the individual
  "before capturing the biometric identifier and receives the individual's consent"; the Attorney
  General has sought "$25,000 for each allegedly unlawful capture" (Perkins Coie summary)
- **Source:** search results for https://statutes.capitol.texas.gov/Docs/BC/htm/BC.503.htm and
  texasattorneygeneral.gov (11:29); the statute page did not resolve from this PC
- **Label:** LAW (search-result text, NOT opened)

**5.3** JUDGEMENT: the legal risk of the gesture is mostly in the consent text and in where the hand
data goes. If hand points never leave the device (docs/07 row 10.11) and the consent screen names
the hand as well as the face (row 10.9), the added risk is small but not zero; whether on-device
processing is enough under the Illinois law is not known (docs/07 row 10.11). Also, one study found
that privacy worries weaken AR's good effect on decision comfort (2.1). Rests on 5.1, 5.2, 2.1, and
docs/07 rows 10.9, 10.11. I am not a lawyer; a lawyer must check this

**5.4** An old patent already used the shopper's hand in a glasses try-on, to pick a frame; it has
lapsed. So "a hand in a glasses try-on" as such is not new
- **Evidence:** US 8,919,955 (Ming Chuan University, priority 29 May 2013): "capturing a hand image
  ... defining the highest point of the hand area as a select point"; status "Expired - Fee
  Related"
- **Source:** https://patents.google.com/patent/US8919955B2/en (read 11:26, saved
  `work/pages/patents.google.com/r13d-patent-us8919955.txt`, lines 32, 43, 144); also r13a 1.6
- **Label:** PATENT (Google Patents' status is its own assumption, not a legal conclusion)

**5.5** Snap holds active US patents on hand gestures in front of a camera "mirroring device"
(a screen that shows the user, like a try-on mirror): one turns on a hands-free mode and acts on
gestures in the video, one moves through menus by where a finger points. These sit next to an
in-store gesture mode (2.5)
- **Evidence:** US 11,734,959 B2 (Snap, priority 16 Mar 2021, "Active, expires 2041-06-10"):
  "performing one or more functions on the electronic mirroring device based on detection of one or
  more gestures performed by the user in the video feed". US 12,164,699 B2 (Snap, priority 16 Mar
  2021, "Active"): "identifying a finger of a hand of the user in the video feed; determining a
  direction ... to which the finger is pointing; and accessing a first menu option"
- **Source:** https://patents.google.com/patent/US11734959B2/en and .../US12164699B2/en (read 11:32
  and 11:26, saved `work/pages/patents.google.com/r13d-patent-us11734959-snap.txt` and
  `r13d-patent-us12164699-snap.txt`)
- **Label:** PATENT. These are the summaries (abstracts); I did not read the claims, so whether a
  "take the glasses off" gesture on a web page would fall under them is NOT known

**5.6** Warby Parker holds an active US patent on removing the shopper's real glasses and putting
virtual ones on, live. This matters if the gesture is used to start glasses removal for wearers
- **Evidence:** US 12,694,442 B2 (Warby Parker Inc, priority 1 Jul 2022, "Active, expires
  2043-02-22"): detect the glasses, "segment" them, "inpaint" the area, then superimpose "a selected
  second object"
- **Source:** https://patents.google.com/patent/US12694442B2/en (read 11:32, saved
  `work/pages/patents.google.com/r13d-patent-us12694442.txt`)
- **Label:** PATENT (abstract only; claims not read)

**5.7** Not found by me: a patent that claims a hand gesture taking virtual glasses off the face or
putting them on. Two searches only; a freedom-to-operate check by a patent lawyer was not done
- **Evidence:** two web searches (11:26) returned the patents in 5.4 to 5.6 and other Snap gesture
  patents, none on taking virtual glasses off
- **Source:** web searches 2026-12-11 11:26
- **Label:** JUDGEMENT ("not found by me")

## Verdict

1. **As a core feature, the gesture does not pass the owner's tests.** No shopper or seller pain
   found asks for it, it fixes none of the weak points we measured, and it costs download and
   frame time on exactly the cheap devices the owner wants to serve (1.1, 1.2, 1.4, 1.5).
2. **Its main risk is the one the product must avoid most: losing the face.** A hand over the eyes
   and nose bridge is a known way trackers lose the face; one vendor uses a hand wave on purpose to
   reset its fit (1.3). Fittingbox's worst measured failure is a lost face (docs/07 4.15).
3. **"Feeling real" helps how sure shoppers feel, not proven sales.** One study ties "simulated
   physical control" and presence to decision comfort (2.1), but no independent test shows try-on
   raises sales (1.6), and part of AR's pull is novelty that fades with use (1.7). No seller was
   seen choosing or paying for interactivity (3.1 to 3.5).
4. **Keep the hand, drop the gesture for now.** Seeing the hand correctly (frame hidden behind
   fingers, no lost face when a hand touches the face) belongs in the core realism and robustness
   work (2.3, 4.1, 4.2 item 4 and 6). The take-off / put-on gesture is a later add-on and a research
   demo, first as a touchless mode for an in-store screen, loaded only on demand, and only after
   the three tests in 4.3 pass (2.5, 4.2 item 8, 4.3).
5. **Legal and patents are manageable, not empty.** Illinois and Texas list hand geometry beside
   face geometry, so consent must name the hand and the data must stay on the device (5.1 to 5.3).
   Snap holds active patents on gestures at camera mirrors and Warby Parker on live glasses removal
   (5.5, 5.6); no patent on a take-off gesture was found by me, and no lawyer's check was done
   (5.7).

## Not found / not checked

- Not found by me: any shopper post asking to take virtual glasses off or put them on by hand; any
  seller or optician asking for gestures or a more "physical" try-on (3.4).
- Not found by me: a patent that claims a gesture taking virtual glasses off the face (5.7). The
  claims of the Snap and Warby Parker patents (5.5, 5.6) were not read; no freedom-to-operate check.
- Not checked: what "simulated physical control" meant in Hilken 2017 and which product it used
  (abstract only, 2.1); the 2024 habituation study was not opened (1.7).
- Not checked: the state law texts on the states' own sites (5.1, 5.2); India's and the EU's rules
  on hand data were not looked at.
- Not measured: how our own tracker, or any product's, behaves when a real or rendered hand passes
  over the face (1.3); the frame-rate cost of hand tracking in a browser or on any cheap phone
  (1.5). Google's page gives no Pixel 6 time for its face model, so face plus hand together was not
  added up.
- Not tested: any of the three tests in 4.3. No user was asked anything.
- The other three researchers (r13a market, r13b technique, r13c user value) were still writing
  when I read their files (about 11:27); statements here that rest on them may change with their
  final versions.

FINISHED 11:34 (clock)
