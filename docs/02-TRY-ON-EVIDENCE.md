# Try-on: what is known, with the evidence for each point

As of 2026-12-10, 22:35. Written from the chat of 2026-12-10 between the owner and Claude.
The path that led to try-on is in `docs/01-HOW-WE-GOT-HERE.md`.

Nothing here was built or measured by us. The owner tested three websites by hand and
took screenshots. Everything else comes from web searches, and is labelled.

## How to read this file

Every point carries a label, so that nothing is taken for more than it is.

| Label | Meaning |
|---|---|
| SEEN | The owner saw it himself. The screenshot is in `evidence/screenshots/2026-12-10/` |
| COMPANY | The company's own page, store listing, patent or filing says so |
| PRESS | A news or trade article says so |
| BLOG | A blog, a vendor's comparison page or a list article says so. Weak |
| OWNER | The owner said so |
| JUDGEMENT | Claude's reading of the evidence. Not a fact |
| NOT VERIFIED | Nobody has checked it yet |

The web facts came through search summaries. The pages themselves were mostly not opened
and read in full. Open the page before relying on any single figure.

## 1. What try-on is

Try-on (full name: virtual try-on) means seeing how a pair of glasses looks on your own
face without physically wearing it. In a shop you pick up a frame and look in the mirror.
Online you cannot, so try-on replaces the mirror: the buyer judges shape, colour and size
before ordering.

## 2. What Lenskart asked for

Source: a LinkedIn post by Ramneek Khurana of Lenskart, one day old on 2026-12-10.
SEEN: `linkedin_02_ramneek-post-four-problems.png`. The full text:

> Dec 19, Bengaluru. 150 engineers will build at Lenskart on real problems we need solved:
>
> - Smart-glasses AI that can observe and remind
> - Try-on real enough to pass as a photo, fast enough to feel live
> - An agent that closes the books on day one of the quarter
> - An assistant that tells our store and plant teams the next best action, before a wrong step happens
>
> This is not a vibe-coding hackathon.
>
> If you've built and run production systems at scale, this is for you.
>
> The best teams pitch to founders and investment team, with a real path to production and
> incubation. If you stand out and don't win, we'll still want to talk.

The line this project is about is the second one:
**"Try-on real enough to pass as a photo, fast enough to feel live"**.

- Who he is: the event page lists him as "Global Head of Technology", Lenskart (COMPANY:
  GrowthX event page). The title of a Lenskart blog post calls him co-founder (COMPANY).
- The event: "AI Hiring Hackathon at Lenskart", also called Vision Hack. Saturday
  19 December 2026, 9 AM to 7 PM, Lenskart office, Halasuru, Bengaluru. An 8-hour build.
  150 builders are picked from applications. Prizes up to Rs 1.5 lakh and B by Lenskart
  smart glasses, and a pitch to Peyush Bansal and Lenskart's investment team (COMPANY:
  GrowthX event page). Details in `docs/01`, section 2.1.
- Comments under the post (SEEN: `linkedin_01_comments-on-ramneek-post.png`): one
  co-founder asks how to get the Lenskart AI glasses hardware; one student describes a
  treasury prototype he built for an EY case on made-up data, and says he would build the
  "close the books" problem on the day (corrected 2026-12-11 after the checker). Nobody in
  the screenshot speaks about try-on.

What he means exactly by "pass as a photo" and "feel live" is NOT VERIFIED. Only Lenskart
can say which gap it sees.

## 3. What Lenskart has today

### 3.1 The website (owner's test)

SEEN on 2026-12-10, 16:55 to 16:58, at lenskart.com/eyeglasses.html, Chrome on the
owner's laptop.

| Step | What the screen shows | Screenshot |
|---|---|---|
| 1 | Asks for the camera. Title "SETUP 3D TRY ON". Instruction: "FACE A LIGHT SOURCE, ALIGN YOUR FACE, TAKE OFF YOUR GLASSES, AND TUCK YOUR HAIR BEHIND YOUR EARS". Then "LOADING..." | `lenskart-web_01_...` |
| 2 | A tall box with the camera view and one button: "TAKE PHOTO" | `lenskart-web_02_...`, `lenskart-web_03_...` |
| 3 | The product list ("Eyeglasses, 2707 Items", switch "3D Try-on ACTIVE"). Every product tile shows the same photo of the owner with that product's frame drawn on it | `lenskart-web_04_...`, `_05_`, `_08_` |
| 4 | Some tiles show only the product picture, with no try-on: Meller New Banna Demi, Vincent Chase Bold. One tile was empty grey | `lenskart-web_06_...`, `_09_` |
| 5 | A separate viewer shows one frame alone as a 3D model that can be turned by hand | `lenskart-web_07_...` |
| 6 | A sunglass-type product (Lenskart Air Switch) is drawn with green or dark lenses | `lenskart-web_09_...` |

JUDGEMENT:
- It is not live video. It takes one still photo and draws frames on it. The pose in the
  tiles is identical in every screenshot over two minutes.
- It asks the person to take their glasses off first. A person who needs glasses then
  sees the screen less well.
- It puts your photo into every tile of the list, so many frames are compared at once.
  The two live products in section 4 show one frame at a time.
- The frame looks like a drawing placed on a photo.

### 3.2 The phone app

- COMPANY (Google Play and App Store listings, opened by the checker on 2026-12-10): "3D Try
  On - Try on different eyeglasses and sunglasses in the comfort of your own home,
  virtually. Click and upload your image from your mobile camera". That describes a photo.
- COMPANY (Lenskart's own technology page, lenskart.com/corporate/ourtech, opened by the
  checker and by agent r2 on 2026-12-10): "Our virtual try-on uses AR to let you see how
  frames look on your face in real time". So Lenskart's own pages say both. Corrected
  2026-12-11: until then this file said only the listing was Lenskart's.
- BLOG, as the checker found them: only Twimbit says "in real-time", and it starts with "take
  a selfie"; MarkHub says "live or photographed"; the BytePlus page no longer shows anything
  about Lenskart; Upraised would not open.
- PRESS (Inc42, 2017, per the checker): Ditto, the technology Lenskart used from 2016,
  recorded the face from several angles and the shopper swiped the image to turn the head:
  a recorded turn, not live video.
- NOT VERIFIED: nobody here has opened the app on a phone. Whether the app is live, a
  photo, or a recorded turn of the head is open; only a test on a phone settles it.

User complaints about the app's try-on (BLOG and store reviews; several are years old):
- frames come out "gigantic or tiny", the arms float above the ears (Play Store);
- "3D try doesn't work on many phones", and where it does the picture is very poor (MouthShut);
- the face scan takes long and sometimes will not load; one user tried 10 times (App Store, Play Store);
- "1 in 5 people ordered the wrong frame size" (a UX case study on Medium; small study);
- frames arrive too small, too loose or too tight (Trustpilot).

### 3.3 Lenskart's own statement about its method

COMPANY (Lenskart engineering blog, "Frame Size within seconds"): with a single static
photo, the face-width result can be inaccurate when the light is low or the user is not
facing the camera.

### 3.4 How much it is used

- PRESS/BLOG citing the IPO papers: in the year to March 2025 Lenskart ran 38.59 million
  virtual try-ons and 37.87 million face and frame-size measurements in India through its
  mobile apps.
- BLOG citing the prospectus: frame recommendation and virtual try-on with size are "the
  most used features on its apps".
- BLOG (low authority): one in four app users use the feature; 10,000+ styles. OUT OF
  DATE (checker, 2026-12-10): "one in four" is Ramneek Khurana's figure from October 2021,
  during a two-week IPL advertising push (exchange4media). Nothing newer found.

### 3.5 Where Lenskart's try-on came from

- PRESS (Medianama, Inc42, Entrackr, 2017): Lenskart was a customer of Ditto, a US
  company with patented 3D try-on, from 2016, on both website and app. In September 2017
  Lenskart bought a minority stake in Ditto for 1 million dollars (Rs 6.5 crore). Ditto's
  technology showed the customer in eyewear "in 180 degree angles".
- Wikipedia: Ditto was bought by 1-800 Contacts in October 2021, and by Fittingbox in
  October 2023.
- A Lenskart Singapore page still has "ditto" in its address
  (lenskart.sg/ditto/sunglasses.html, title "Sunglasses 3D Try on"). Seen in search
  results; the page was not opened.
- BLOG (low authority): the feature "later evolved into a proprietary AI-driven
  capability"; another says it was built in-house.
- NOT VERIFIED: whether today's Lenskart try-on is its own technology or still built on
  Ditto's, which Fittingbox now owns.

### 3.6 What Lenskart's management said that bears on this

- PRESS (results call of August 2026, BSE filing): engineering talent is the company's
  biggest concern as it scales technology and operations.

## 4. What others have

### 4.1 Warby Parker website (owner's test)

SEEN on 2026-12-10, 17:42 to 17:45, at warbyparker.com/eyeglasses/alden/pine/vto, Chrome
on the same laptop.

- The site asks for the camera, then for consent. Its consent text (SEEN,
  `warbyparker_02_consent-text.png`): "By checking this box, you agree to let Warby Parker
  use face-scanning tools (e.g., Virtual Try-On) that leverage your camera's 2D
  measurement technology to capture facial data points. This lets us use augmented reality
  to place frames on your face to scale and in realistic position, and to determine your
  face shape and size. We do not store this data."
- It runs on live video. The frame stays on the face with the head turned to each side,
  looking down and looking up (`warbyparker_04_` to `_08_`).
- One frame at a time, with colour and width choices and a "Refit" button.
- Frames tried: Alden (Pine, 395 dollars, tagged "Intelligent Eyewear") and Samson
  (crystal, 145 dollars).

JUDGEMENT, from still pictures:
- The clear Samson frame looks fairly convincing from the front (`warbyparker_09_`).
- No lenses: the openings look empty, with no glass shine, reflection or tint.
- No shadow of the frame on the nose or cheeks.
- The frame's brightness does not follow the room. In the darker screenshot the face goes
  dark and the frame stays about as bright (`warbyparker_11_`).
- Looking up, the frame rides onto the eyebrows (`warbyparker_08_`).
- In the side view the arm is drawn on top of the hair (`warbyparker_05_`, `_06_`).
- Delay and smoothness cannot be judged from stills.

### 4.2 Fittingbox demo (owner's test)

SEEN on 2026-12-10, 18:11 to 18:12, at fittingbox.com, Chrome on the same laptop.
Frame "Pantos, Blink", with 6 frame colours, sizes Medium and Large, and 8 lens colours.

OWNER: "this company had much better then previous".

JUDGEMENT, from still pictures:
- Live video; the frame follows the head in front, side, three-quarter and looking-up views.
- In the side view the arm passes behind the ear and hair (`fittingbox_04_side.png`).
- Looking up, the frame stays on the eyes (`fittingbox_06_looking-up.png`).
- A faint shine shows on the lens in the front view (`fittingbox_03_front.png`).
- Still short of a real photo: no shadow of the frame on the face is visible, and the
  frame's brightness does not fully follow the room light.
- Delay and smoothness cannot be judged from stills.

What the sources say about Fittingbox (a French company):
- COMPANY: works "in real time for a live try-on session while other solutions require a
  photo for a recorded experience". Live video mode and photo mode.
- COMPANY: fits the frame on a face "in less than 400 milliseconds"; rebuilds the face in
  3D and tracks it in real time.
- COMPANY: detects that you are wearing glasses and erases them digitally.
- COMPANY (US patent 10,042,188, issued 7 August 2018, "Process and method for real-time
  physically accurate and realistic-looking glasses try-on"): a physically based model of
  materials and lights; the glasses are rendered as one layer and combined with the camera
  image so that the image shows through the lenses; computed shadows. Works from a single
  image, several pictures, a video clip or a live camera.
- COMPANY: "195k+ references" and "1,200+ brands" available in 3D. Its Shopify app needs
  the frame to be in the Fittingbox frames database, or to be digitised.
- COMPANY (its own FAQ, per the checker; first seen on a competitor's page): "more than
  4,000 clients".
- Wikipedia: owns Ditto since October 2023 (see 3.5).

### 4.3 Perfect Corp (YouCam)

- COMPANY: live 3D try-on on a camera feed or an uploaded photo; automatic pupil-distance
  detection; built for prescription wearers.
- COMPANY (press releases of 2021 and 2023): makes the 3D model of a frame from three
  product pictures.
- PRESS (20 October 2026): launched "GenAI-Powered Glasses Removal", which rebuilds the
  eyes, brows, skin and lighting behind a shopper's own glasses in real time.
- BLOG (a competitor's comparison): its tracking is called AgileFace.

### 4.4 Snap

- COMPANY (developer documents): an "Eyewear Try-On" template; works in Camera Kit for
  web and mobile; estimates the room's light in real time from the camera.
- PRESS (about 3.8 years old): announced ray-traced reflections for products including
  eyewear.
- COMPANY (Snap's own guide, per the checker, 2026-12-10): ray tracing is "not supported"
  in Camera Kit for the web, and works in apps "on iOS only". Whether it runs in its
  eyewear try-on on iPhone was not checked. A Snap patent says ray tracing is heavy for
  phones.

### 4.5 Others named in search results, not examined

Banuba (try-on SDK with pupil-distance measurement), VirTry, DeepAR, Smart Mirror by ABS
(in-store mirror), Araya, Lurma Optic, Luxottica's "Smartshopper" (scan a QR code, try on
by phone), Titan Eye+ (has an AI try-on; who built it is NOT VERIFIED).

## 5. The three tested products side by side

All three were tested by the owner on one laptop (Intel i7-1355U, Intel UHD graphics, no
separate GPU), in Chrome, on 2026-12-10. So live try-on runs in a browser on a laptop
without a separate GPU (SEEN); its built-in Intel graphics is still a GPU, and the browser
uses it. Rows marked J are Claude's judgement from still pictures.

| | Lenskart website | Warby Parker website | Fittingbox demo |
|---|---|---|---|
| Live video | No. One still photo | Yes | Yes |
| Frame follows the head | No | Yes | Yes |
| Before it starts | Take glasses off, face a light, tuck hair, take a photo | Tick a consent box | Line the face up in a box |
| What you see | Your photo in every product tile, many frames at once | One frame at a time | One frame at a time |
| Arm at the ear, side view (J) | does not apply | On top of the hair | Behind the ear and hair |
| Looking up (J) | does not apply | Rides onto the eyebrows | Stays on the eyes |
| Lenses (J) | Tint drawn for sunglasses | Openings look empty | Faint shine; lens colours can be chosen |
| Shadow of frame on the face (J) | None seen | None seen | None seen |
| Frame brightness follows the room (J) | Not judged | No | Not fully |

## 6. What is still missing for "pass as a photo"

JUDGEMENT from the owner's still screenshots. None of the three would be mistaken for a
real photograph of a person wearing the frame. What gives it away:

1. Lenses: little or no glass shine, reflection or bending of what is behind them.
2. Shadow: the frame casts no shadow on the nose and cheeks.
3. Light: the frame does not take on the brightness and colour of the room.
4. Contact: at the edges of movement the frame slips (Warby Parker looking up), and hair
   does not fall over the arms correctly (Warby Parker).

Warby Parker and Fittingbox show live video. Whether they are "fast enough to feel live"
is not known: their delay has not been measured (corrected 2026-12-11; this file used to
say the live half was "already done"). The "pass as a photo" half is where all three fall
short, by the owner's screenshots.

## 7. Prices found

| Product | Price | Label |
|---|---|---|
| Fittingbox, Shopify app | 59, 99 and 199 dollars a month, for 10, 50 and 200 products, and 500, 1,500 and 3,500 unique users a month. Corrected 2026-12-11 by the checker: the "299-dollar plan" was not found, and the sources agree on the limits | COMPANY (the Shopify listing) |
| Fittingbox, enterprise and in-store | By quote only | COMPANY (its offer page, per the checker) |
| Perfect Corp, Shopify app | 379 dollars a month for 100 products; 569 dollars for 300 | BLOG (second-hand) |
| SpikeSecure (Coimbatore), build to order | Rs 4 to 10 lakh, 8 to 10 weeks, browser eyewear try-on on an existing store | COMPANY |
| Cartoon Mango (Bengaluru), build to order | Rs 10 to 25 lakh for a basic one-category try-on | COMPANY |

Lenskart's size against those plans: 2,707 eyeglasses on one list page (SEEN), and 38.59
million try-ons a year (section 3.4). What a company of that size would pay Fittingbox or
Perfect Corp is NOT PUBLIC. So "the foreign products cost a lot" is plausible and not proven.

## 8. Indian companies: Claude's list was wrong

Claude listed five Indian companies as "already doing eyewear try-on". The list came from
search summaries; Claude had not opened their sites. The owner opened all five
(SEEN, 22:26 to 22:27, `india_01_` to `india_05_`) and said:

> whatever you have listead indian company is totlau wrong we want specif solution related
> ot spaces only 3d live

Claude reads "spaces" as "specs": a solution made for spectacles only, in 3D, live.

| Company | What the owner's screenshot shows | What sources say about eyewear | What it is |
|---|---|---|---|
| GlamAR, from Fynd | Home page: general "immersive shopping experiences", 3D and AR for e-commerce brands and manufacturers | COMPANY: an eyewear page says frames are placed on the customer's live video; pupil-distance measurement. PRESS: runs on the Vision Express India website; 1,000+ styles turned from 2D pictures into 3D models; about 3,900 try-on sessions since launch | A general AR platform with eyewear as one category |
| KiXR | A page about metaverse and 3D virtual stores | COMPANY: has an eyewear try-on page that claims 50+ installations and "market leader in India"; per the checker (2026-12-10) the same page also claims "70,000+ 3D eyewear models" and "50Mn+ VTO sessions in eyewear alone", based in Bengaluru. Vendor claims, not checked | A general 3D and metaverse company, with large eyewear claims of its own |
| mirrAR | Home page with clients Tommy Hilfiger, Kenneth Cole, Anne Klein, Tanishq; general AR shopping software | BLOG (its own): posts about eyewear try-on | Mainly jewellery and fashion AR |
| SpikeSecure | "Website designers & software developers in Coimbatore"; 50+ projects; founded 2018 | COMPANY: a service page offering to build eyewear try-on | A software agency. No product |
| Cartoon Mango | "AI & Software Development Company" from Bangalore | COMPANY: a guide with build prices | A software agency. No product |

What stands:
- No Indian company that makes only spectacles try-on was found.
- No Indian product has been shown to match Fittingbox.
- NOT VERIFIED: nobody here has seen GlamAR's, KiXR's or mirrAR's eyewear try-on running.
  GlamAR on the Vision Express India website is the one Indian deployment that a news
  source confirms, so it is the one thing left to look at before the owner's point 3 in
  section 10 is settled.

## 9. Research papers seen in search results

Seen as search results; none was read in full.

| Paper | What the summary says |
|---|---|
| "Facial Image Preparation for Virtual Eyeglasses Try-On: A Review" (MDPI Electronics, 2026) | Covers 2D overlay, 3D model, real-time AR and generative try-on for eyeglasses. Says no independent measurement of the full delay from camera to screen exists. CONFIRMED by the checker, who opened the review: its summary table says "Hardware-specific processing rates; no independent complete capture-to-display latency measurement" (copy: `work/pages/www.mdpi.com/check-mdpi-eyeglasses-review.txt`, line 512; checked by Claude). The same review reports one try-on at 8.6 frames a second on a 1.2 GHz Android phone with 1 GB memory (Welivita et al., line 497). (Agent r4 had wrongly marked this line not verified; restored 2026-12-11) |
| LiveMirror (arXiv 2611.30461, November 2026) | Real-time diffusion try-on for clothes. Its paper says a diffusion try-on model "takes 10–15 camera frames to produce one result on an RTX 4080" (body of the paper, `work/pages/arxiv.org/check-arxiv-html-2611.30461.txt`, line 96; checked by Claude), so it generates in the background and the picture on screen is slightly old. Its abstract agrees: a new try-on every 370 to 490 ms while the display runs at 25 frames a second, on one 16 GB graphics card. (Agent r4 had doubted the first figure, having read only the abstract; restored 2026-12-11) |
| LiveVVT (arXiv 2608.26714) | Real-time streaming diffusion video try-on, for clothes |
| SwiftTry (arXiv 2412.10178) | Fast, consistent video try-on with diffusion, for clothes |
| Tstars-Tryon 1.0 (arXiv 2604.19748), Oxygen-TryOn (arXiv 2607.21694) | Large try-on models, clothes and other items |
| "Text-guided Eyeglasses Manipulation with Spatial Constraints" (arXiv 2304.12539) | Editing eyeglasses in face pictures |
| "Breaking the Sub-Millimeter Barrier: Eyeframe Acquisition from Color Images" (arXiv 2602.16281) | Getting the shape of a frame from colour pictures |
| "Mesh deformation-based single-view 3D reconstruction of thin eyeglasses frames" (ScienceDirect, 2024) | A 3D frame model from one picture |
| CSIR4G (ScienceDirect) | Finding glasses in a photo and matching them to product pictures |

Not found in one round of searching: any paper that does photo-real try-on in real time
for eyeglasses. That is not proof that none exists.

## 10. The owner's hypothesis and where each part stands

OWNER, in his words:

> i think the lenskart guy they did not achive this and other platfrom they are giving in
> high cost that is why they are looking for the solution to make 3d live

> all are outside countery no one from india because of that may be they are looking

> lenskart that is why asking to build this because in india no one proply build like
> Fittingbox or better then this

| Part | Status | Evidence |
|---|---|---|
| 1. Lenskart has not achieved live 3D try-on | Supported for the website. Open for the phone app | Section 3.1 (SEEN); section 3.2 (Lenskart's own pages disagree: the store listings say upload a photo, its technology page says "in real time"; not tested on a phone) |
| 2. The foreign products that have it cost a lot | Plausible, not proven | Section 7: small-shop prices are public, the big-company price is by quote |
| 3. In India nobody has properly built live 3D spectacles try-on like Fittingbox or better | Needs rewording (2026-12-11): Indian firms already sell or run live glasses try-on (Camweara, KiXR, GlamAR on Vision Express India; `docs/03`, r2 summary); none shown to equal Fittingbox | Section 8: no spectacles-only Indian company found; unchecked: GlamAR on Vision Express India, and KiXR's own claim of 70,000+ 3D eyewear models and 50 million+ eyewear try-on sessions (Bengaluru; vendor claim, found by the checker) |
| 4. That is why Lenskart is asking outside engineers to build it | Not known | Only Lenskart can say. Other possible reasons: the quality bar, its scale, wanting to own the technology, cheap phones, lack of engineers (section 3.6) |

## 11. Try-on against the owner's own tests

The owner's tests are in `CLAUDE.md`. Nothing below is settled. These are the arguments
made in the chat, on both sides.

| Test | For | Against |
|---|---|---|
| Can Lenskart fix it alone by changing its own software? | Its head of technology lists it publicly as a problem "we need solved" and invites outside engineers. Its own website try-on is a still photo. It says engineers are its biggest shortage | A better try-on improves a feature Lenskart already has |
| Is it a standalone business, not a feature? | Try-on is sold as a product in its own right to many retailers (Fittingbox, Perfect Corp, Snap) | The buyers are eyewear sellers only; the big ones may build their own |
| Is it genuinely painful? | It is among the most used features of Lenskart's apps; users report wrong sizes and failures | No number shows what a poor try-on costs Lenskart |
| Have existing products failed to solve it? | None of the three tested passes as a photo (section 6) | Live try-on itself is solved; Fittingbox is already good |
| Is it commercially worth solving? | Fittingbox and others sell it worldwide | No price for a large buyer is known; the size of the market was not checked |

## 12. Open questions

Not answered by anything done so far.

1. What exactly does Lenskart mean by "pass as a photo" and "feel live", and what gap
   does it see in the products that exist?
2. Is the try-on in Lenskart's phone app live, a photo, or a recorded turn of the head?
3. Is Lenskart's present try-on its own technology, or Ditto's, which Fittingbox owns?
4. What do Fittingbox and Perfect Corp charge a company of Lenskart's size?
5. How good is GlamAR's eyewear try-on on the Vision Express India website?
6. Where is the actual problem? Places it could be, listed by Claude and tested by
   nobody: tracking the face; making the frame look real (lenses, shadow, light); making
   3D models of thousands of frames; running on cheap phones; cost.
7. How much delay do Warby Parker and Fittingbox have? Stills cannot show it.
8. Does try-on pass the owner's own reject test (section 11)?
9. Has the owner applied to the 19 December event, and was he selected? Not said in the chat.

## 13. What Claude got wrong on this topic

Listed here so that it is not repeated. The full list is in
`memory/mistakes-made-in-the-first-discussion.md`.

1. Put try-on under "Lenskart can fix it alone", although Lenskart's own head of
   technology lists it as unsolved.
2. Said nobody has live and realistic try-on together, and explained why live try-on
   cannot show lenses, light and shadow, all without a search. The owner: "no man it is
   there do google seach don't blindly say anything". Fittingbox's patent covers those points.
3. Said Lenskart's app try-on is live, from third-party guides. The store listing says photo.
4. Listed five Indian companies as eyewear try-on makers without opening their sites (section 8).

## 14. Sources

Lenskart's request and the event
- [AI Hiring Hackathon at Lenskart, GrowthX event page](https://growthx.club/events/ai-hiring-hackathon-at-lenskart-59cab3)
- [Udayan Walvekar on X: Vision Hack](https://x.com/udayan_w/status/2130184654485676232)
- [Lenskart blog: chat with Ramneek](https://blog.lenskart.com/fastest-way-to-scale-tech-e4bf906c018a?gi=5d7ac70070ef)

Lenskart's try-on today
- [Lenskart app, Google Play](https://play.google.com/store/apps/details?id=com.lenskart.app&hl=en_IN&gl=US)
- [Lenskart app, App Store](https://apps.apple.com/us/app/lenskart-eyewear/id970343205)
- [3D try not working, MouthShut](https://www.mouthshut.com/review/lenskart-pro-review-lplrmsltpnn)
- [Negative reviews of the Lenskart app, AppGrooves](https://appgrooves.com/app/lenskart-pro-with-3d-try-on-by-lenskart-solutions-pvt-ltd/negative)
- [Lenskart reviews, Trustpilot](https://www.trustpilot.com/review/lenskart.com?page=705)
- [Frame size within seconds, Lenskart blog](https://blog.lenskart.com/frame-size-within-seconds-lenskart-com-19ca8538c445?gi=114b38232ee5)
- [Improving the buying experience of Lenskart, UX case study](https://medium.muz.li/improving-the-buying-experience-of-lenskart-ui-ux-case-study-caf27762b95d?gi=7924f9a8f0e7)
- [How to try glasses on the Lenskart app, BytePlus](https://www.byteplus.com/en/topic/18458)
- [Lenskart's AI/AR try-on, Upraised](https://www.upraised.co/blog/lenskart-ai-ar-powered-try-on/)
- [Lenskart redefines eyewear with AI, Twimbit](https://twimbit.com/blogs/lenskart-redefines-eyewear-with-ai-and-digital-innovations)
- [Lenskart's 3D virtual try-on, MarkHub](https://www.markhub24.com/post/lenskart-s-3d-virtual-try-on-technology-as-a-market-making-strategy-in-indian-eyewear-retail)
- [Lenskart's AI-based face measurement, MarkHub](https://www.markhub24.com/post/lenskart-s-ai-based-face-measurement-turning-fit-uncertainty-into-a-proprietary-data-asset)
- [AR in fashion retail: how Indian brands use it](https://www.bamigos.com/blog/augmented-reality-fashion-retail-india)
- [Lenskart results call, August 2026, BSE filing](https://www.bseindia.com/xml-data/corpfiling/AttachHis/f91c38df-9f28-4652-9be6-05b0f2a46b78.pdf)

Ditto
- [Lenskart invests 1 million dollars in Ditto, Medianama](https://www.medianama.com/2017/09/223-lenskart-invests-in-ditto/)
- [Lenskart picks up minority stake in Ditto, Inc42](https://inc42.com/buzz/lenskart-ditto-3d-face-modelling/)
- [Lenskart invests Rs 6.5 crore in Ditto, Entrackr](https://entrackr.com/2017/09/lenskart-invests-rs-6-5-crore-in-ditto/)
- [DITTO, Wikipedia](https://en.wikipedia.org/wiki/DITTO)
- [Lenskart Singapore page with "ditto" in its address](https://www.lenskart.sg/ditto/sunglasses.html)

Fittingbox
- [Virtual try-on for glasses](https://fittingbox.com/en/glasses-virtual-try-on)
- [Technology](https://fittingbox.com/en/about-us/our-technology)
- [Help center](https://fittingbox.com/en/resources/help-center/introduction)
- [Offer comparison](https://fittingbox.com/en/glasses-virtual-try-on/offer-comparison)
- [Patent 10,042,188, Justia](https://patents.justia.com/patent/10042188)
- [Shopify app](https://apps.shopify.com/glasses-virtual-try-on-by-fittingbox)
- [Fittingbox pricing compared](https://tryonvirtual.com/compare/tryon-vs-fittingbox)
- [How much does virtual try-on cost, 2026](https://tryonvirtual.com/blog/virtual-try-on-pricing)
- [Fittingbox price and cost 2026](https://letsmetrix.com/app/glasses-virtual-try-on-by-fittingbox/pricing)

Perfect Corp, Snap and others
- [Perfect Corp eyewear try-on](https://www.perfectcorp.com/business/products/eye-wear)
- [Perfect Corp launches AR try-on for 3D eyewear](https://www.perfectcorp.com/business/news/detail/1620)
- [Perfect Corp launches GenAI glasses removal](https://www.financialcontent.com/article/bizwire-2026-10-20-perfect-corp-launches-genai-powered-glasses-removal-letting-glasses-wearers-try-on-new-frames-without-taking-theirs-off)
- [Best virtual glasses try-on software, Perfect Corp](https://www.perfectcorp.com/business/blog/general/best-virtual-glasses-try-on-software)
- [Best virtual eyewear try-on software: vendors compared, Banuba](https://www.banuba.com/blog/best-virtual-try-on-platforms-eyewear-brands)
- [Top virtual glasses try-on apps in 2026, Banuba](https://www.banuba.com/blog/best-virtual-glasses-try-on-apps)
- [Snap eyewear try-on, developer documents](https://developers.snap.com/lens-studio/features/try-on/eyewear-try-on)
- [Snap launches ray tracing](https://campaignme.com/snap-launches-ray-tracing/)
- [Best virtual try-on apps in 2026](https://tryonwise.com/blog/best-virtual-try-on-apps)
- [Eyeglasses fitting software tools, including Smart Mirror by ABS](https://www.optogrid.com/blog/eyewear-fitting-software-solutions/)

Indian companies
- [GlamAR eyewear virtual try-on](https://www.glamar.io/solutions/eyewear-virtual-try-on)
- [GlamAR eyewear SDK](https://www.glamar.io/solutions/sdk/eyewear-sdk)
- [GlamAR: best try-on glasses (mentions Titan Eye+)](https://www.glamar.io/blog/best-try-on-glasses)
- [Fynd brings 3D eyewear try-on to Vision Express India with GlamAR](https://digitalterminal.in/tech-companies/fynd-brings-3d-virtual-eyewear-try-on-to-vision-express-india-with-glamar)
- [Fynd powers virtual try-on at Vision Express, Technuter](https://technuter.com/e-commerce/fynd-powers-virtual-try-on-at-vision-express-with-glamar-tech.html)
- [KiXR virtual try-on for eyewear](https://www.kiksarvr.com/eyewear/Virtual-Try-On-For-Eyewear.html)
- [mirrAR on eyewear try-on](https://mirrar.in/blog/how-mirrars-virtual-try-on-is-flipping-eyewear-shopping-on-its-head/)
- [SpikeSecure glasses virtual try-on](https://spikesecure.com/ar-virtual-try-on-development/eyewear/)
- [Cartoon Mango AR virtual try-on guide](https://www.cartoonmango.com/insights/ar-virtual-try-on-retail-d2c-guide)

Research
- [Facial image preparation for virtual eyeglasses try-on: a review](https://www.mdpi.com/2079-9292/15/22/5282)
- [LiveMirror](https://arxiv.org/pdf/2611.30461)
- [LiveVVT](https://arxiv.org/abs/2608.26714)
- [SwiftTry](https://arxiv.org/abs/2412.10178)
- [Tstars-Tryon 1.0](https://arxiv.org/pdf/2604.19748)
- [Oxygen-TryOn](https://arxiv.org/pdf/2607.21694)
- [Text-guided eyeglasses manipulation](https://arxiv.org/pdf/2304.12539)
- [Eyeframe acquisition from colour images](https://arxiv.org/pdf/2602.16281)
- [Single-view 3D reconstruction of thin eyeglasses frames](https://www.sciencedirect.com/science/article/pii/S1524070324000134)
- [CSIR4G: image retrieval for glasses](https://www.sciencedirect.com/science/article/abs/pii/S002002551730333X)
