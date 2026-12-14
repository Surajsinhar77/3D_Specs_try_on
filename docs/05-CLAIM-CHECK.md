# Claim check: is what the research says true?

Started 2026-12-10, 23:38. Written by the claim checker, a separate Claude whose only job is
to check the research claims with evidence it opens itself. It does not trust the
researcher, and it does not trust the sources the researcher lists. It checks the claim.

This file grows as each section is checked. Open it again to see the newest part.

## Summary (kept current)

Last updated 2026-12-11, 00:28. Done: docs/02 (whole), CLAUDE.md (the two parts asked),
docs/03 (as it stood at 23:40, plus the r1 and r2 summaries added by 00:09), docs/04
(sections 1 to 5 as they stood at 00:15), r4 (most numbers), r3 (sections A to C through
docs/04, section D directly), r1 and r2 (every claim carried into docs/03 and docs/04, plus
spot checks), scripts/rig/README.md. What is left is listed at the end of this file.

In one line: 213 claims confirmed on the page itself, 1 wrong, 17 partly right, 2 out of date.
The research is mostly honest and well sourced. Its errors are small facts (a date, a count,
"four" for three) and a few places where an inference is worded as if it were measured.
The corrections I sent up to 00:20 were applied by the researcher (I re-read the lines). The
last two (r4's patent date, the rig README's search roots) were sent at 00:27.

Counts per file (updated 00:27):

| File | CONFIRMED | WRONG | PARTLY RIGHT | OUT OF DATE | NOT FOUND BY ME | CANNOT BE CHECKED |
|---|---|---|---|---|---|---|
| docs/02 | 56 | 0 | 6 | 1 | 12 | 8 |
| CLAUDE.md (two parts) | 5 | 0 | 0 | 1 | 0 | 2 |
| docs/03 | 28 | 1 | 2 | 0 | 1 | 1 |
| docs/04 sections 1 to 3, 5, section 4 facts | 36 | 0 | 5 | 0 | 1 | 2 |
| docs/04 section 4b and new bullets | 15 | 0 | 1 | 0 | 0 | 1 |
| r1 and r2 claims carried into docs/03 and docs/04 | 17 | 0 | 1 | 0 | 0 | 0 |
| r4 (most numbers) | 29 | 0 | 1 | 0 | 0 | 0 |
| r3 section D (funding) | 8 | 0 | 0 | 0 | 0 | 0 |
| More r1 and r2 spot checks (docs/03 summaries) | 11 | 0 | 0 | 0 | 0 | 1 |
| scripts/rig/README.md | 8 | 0 | 1 | 0 | 0 | 0 |
| **Total** | **213** | **1** | **17** | **2** | **14** | **15** |

From r4 and the rig README (00:20 to 00:26):

- **r4 5.3, Fittingbox patent US11494989 "priority 2018"** (PARTLY RIGHT). Priority date 2017-05-30;
  2018-05-30 is the filing date.
- **Rig README, "C:, D: and E: were searched by name"** (PARTLY RIGHT). On C: the search covered
  only C:\Users, the two Program Files folders and C:\Python313.
- The rig's "works" claims hold: I decoded the frame code myself in all 4 × 1,050 video frames
  (all right) and in 3 of the 12 screenshots (13, 150, 259, delivered and mirrored).

From docs/04 section 4b (as it stood at 00:15):

- **Row 9, "a model trained only on synthetic faces beat real data (3.09 against 3.37)"** (PARTLY
  RIGHT). The 3.09 needs "label adaptation", a small network fitted to the real dataset's point
  style. Without it the synthetic model scored 5.61 and 8.43, worse than real data (3.37 and 5.77).
- Every number in 4b was found on its page. Where 4b leans too hard on them: row 3 (the 2.5 and
  7.4 ms are 2019 flagship phones, in an app, on the graphics chip, not a browser on a cheap phone);
  row 5 (4.3% is a distance error with a known focal length; "2.6 mm on the pupil distance" is
  arithmetic, and the 0.51 mm apps are iPhone apps, not the iris method); row 7 (Google's 10.6 ms
  light model is not released); row 8 (27.68 FPS on unnamed hardware); row 10 (€9 to €250 spans all
  quality levels; "most frames" from two photos is not shown); row 11 (MDN says captureTime "may be
  available"; must be tested in Chrome); row 1 (3.76 MB is the model only); row 2 (no evidence yet
  for one engine in native apps).

From the r1 and r2 claims carried into docs/03 and docs/04:

- **"At GlassOn a person checks each model"** (PARTLY RIGHT). GlassOn charges "+1$ for each request
  for a 3D model adjustment made by a human designer"; it does not say a person checks every
  model. One shop's review says it waited 3 days for such a fix.
- Everything else in the coordinator's list holds, including Specsavers' side-by-side test,
  Fittingbox's average-PD default, Snap's Face-ID-only true size, Perfect Corp's 139 to 113,
  Camweara's $990 a year, Auglio's $35 per model and Lenskart's site loading MediaPipe.

From docs/04 (as it stood at about 00:05):

- **B2 and section 5, "no controlled test found" / "nobody has proven try-on raises sales"**
  (PARTLY RIGHT). Fittingbox's own case page says Fielmann ran "A/B testing" on "5 Million
  visited pages": sunglasses conversion "up to 3x", and users "twice more likely to book an
  appointment". Vendor-reported, method not public; but it is a claimed controlled test, so
  "none found" should become "one, reported only by the vendor".
- **B6, "Four were dismissed from 2020 to 2023"** (PARTLY RIGHT). Three full dismissals (Vo 2020,
  Svoboda v. Frames for America 2022, Dior 2023). Biometric Update calls them "all three
  decisions". A fourth only if Marino's partial trial-court ruling is counted.
- **B5, "3D try doesn't work on many phones"** (PARTLY RIGHT). That Lenskart quote could not be
  opened by me (MouthShut). B5 rests on Fittingbox's own pages only.
- **Section 5, Ditto "$3 million and $5 million"** (PARTLY RIGHT). The $3 million (2012, August
  Capital) is confirmed; the $5 million was not checked by me.
- A6 (the GlassesUSA review) could not be re-read: App Store answered "too many requests".
- Small: "aesthetic, not medical" are the Seventh Circuit's words (2026), not the Illinois court's.
  The "average pupil distance" default is on Fittingbox's Luna try-on page, not its offer page.

From docs/03 (as it stood at 23:40):

- **GlassOn "price not public"** (WRONG). GlassOn's own Shopify listing shows a free Starter
  plan (10 models, 2 months), then about $49 and about $199 a month.
- **Fittingbox "Web only"** (PARTLY RIGHT). Its help centre has an iOS developer kit.
- **"November 2023" face-tracking recovery change** (PARTLY RIGHT). It is in version 10.1.0,
  dated 7 December 2023.
- Warning: the market report used for names (Verified Market Reports) says the market was
  "$21.8 Billion in 2026". Not believable for this niche; do not use its numbers.

No claim in docs/02 was found false outright. Most facts about companies hold. The weak
spots are: a few things said with more weight than the evidence carries, one missing company
source that changes a conclusion, and twelve claims I could not open the source for.

### Wrong, partly right and out of date, with the correction

From docs/02:

1. **Section 3.2, "the store listing says photo, the guides say live"** (PARTLY RIGHT). Lenskart's own
   technology page says "Our virtual try-on uses AR to let you see how frames look on your face
   in real time" (lenskart.com/corporate/ourtech). So Lenskart itself says both. Only a phone
   test can tell how the app works.
2. **Section 3.2, the BLOG guides say "real-time", move your head** (PARTLY RIGHT). Only Twimbit
   says "in real-time", and it starts with "take a selfie". MarkHub says "live or photographed".
   BytePlus's link now shows nothing about Lenskart. Upraised could not be opened.
3. **Section 3.4, "one in four app users use the feature"** (OUT OF DATE). It is Ramneek
   Khurana's figure from October 2021, during a two-week IPL ad push (exchange4media). Nothing newer found.
4. **Section 5, "live try-on runs ... on a laptop without a GPU"** (PARTLY RIGHT). The laptop has
   no separate GPU, but its Intel UHD graphics is a GPU and the browser uses it. Say "without a
   separate GPU".
5. **Section 7, Fittingbox Shopify prices** (PARTLY RIGHT). $59 / $99 / $199 for 10 / 50 / 200
   products is right. The $299 plan was not found. The three sources I opened agree on the limits,
   so "sources disagree" is not right. Missing: each plan also caps unique users a month at
   500 / 1,500 / 3,500.
6. **Section 8, KiXR is "a general 3D and metaverse company"** (PARTLY RIGHT). Its own eyewear page
   claims "70,000+ 3D eyewear models" and "50Mn+ VTO sessions in eyewear alone", based in
   Bengaluru. Vendor claims, unchecked, but they matter for hypothesis point 3 and were left out.
7. **Section 2, a student "describes a finished prototype for the close the books problem"**
   (PARTLY RIGHT, small). The prototype was built for an EY case on made-up data; he links it to
   the day-one close.

Also worth knowing (not counted as errors):

- **Section 6, "The live half ... is already done"** overstates. docs/02 itself says delay cannot be
  judged from stills. "Live video works" is shown; "fast enough to feel live" is not.
- **Section 4.4**: Snap's own guide says ray tracing is "not supported" in Camera Kit for the web
  and works in apps "on iOS only". That answers part of an open point.
- **Labels that can be raised to COMPANY**: Fittingbox "4,000 clients" (its own FAQ says so);
  Fittingbox "by quote" (its own offer page); Perfect Corp's Shopify prices (the Shopify listing
  itself); AgileFace (Perfect Corp's US filing).
- **How Ditto worked** (Inc42, 2017): it recorded the face from several angles and you swiped the
  image to turn the head. That is a recorded turn, not live video.

From CLAUDE.md:

8. **"Nothing has been built, downloaded or installed"** (OUT OF DATE). A test rig is being written
   in `scripts/rig/` as of 23:56.

## What the verdicts mean

| Verdict | Meaning |
|---|---|
| CONFIRMED | I opened a page that says it. The deciding words are quoted, with the address and the time I read it |
| WRONG | I opened a page that says something else. The correct fact is given |
| PARTLY RIGHT | Part of it holds. The wrong part is named |
| OUT OF DATE | It was true once; a newer source says otherwise |
| NOT FOUND BY ME | I searched and found nothing either way. What I searched is listed. This is not proof that it is false |
| CANNOT BE CHECKED | A judgement or the owner's own observation. For a judgement I say whether the evidence given supports it |

How pages were read: with `scripts/fetch_page.py` (copies in `work/pages/`, names start with
`check-`, every request in `logs/fetch-log.csv`), unless a row says "WebFetch" or "WebSearch".
A search summary alone is never counted as evidence.

## Checks of docs/02-TRY-ON-EVIDENCE.md

Read 2026-12-10, 23:36 (file last changed 23:15). Checks done 23:38 to 23:55.
All times below are 2026-12-10. "Screenshot" means a file in `evidence/screenshots/2026-12-10/`,
opened on this machine only; the time is the clock in its taskbar.

### Section 2: what Lenskart asked for

| Claim | Verdict | Evidence | Note |
|---|---|---|---|
| The full text of Ramneek Khurana's LinkedIn post, four problems, "one day old" | CONFIRMED | Screenshot `linkedin_02_...`: the text matches word for word; the post shows "1d" and "Lenskart Team" | The author name is cut off in the picture ("Ramneek ...") |
| The event page lists him as "Global Head of Technology" | CONFIRMED | "Ramneek Khurana / Global Head of Technology / Lenskart". growthx.club/events/ai-hiring-hackathon-at-lenskart-59cab3, 23:38. Lenskart's own page says the same: lenskart.com/corporate, 23:39 | |
| "The title of a Lenskart blog post calls him co-founder" | NOT FOUND BY ME | blog.lenskart.com refused the reader (HTTP 403, bot check), 23:38 | Other pages do call him co-founder: "Ramneek Khurana, Co-founder of Lenskart said" (exchange4media, 17 Oct 2021, read 23:54) and irec.asia (2023). But Lenskart's own management list today gives him only "Global Head of Technology", while it marks Peyush Bansal, Neha Bansal, Amit Chaudhary and Sumeet Kapahi as co-founders (lenskart.com/corporate, 23:39) |
| Event: "AI Hiring Hackathon at Lenskart", also Vision Hack; Saturday 19 Dec 2026, 9 AM to 7 PM; Halasuru, Bengaluru; 8-hour build; 150 builders picked; prizes up to Rs 1.5 lakh and B by Lenskart smart glasses; pitch to Peyush Bansal and the investment team | CONFIRMED | "Only 150 builders are selected"; "8 hour build sprint / 9 AM to 7 PM at the Lenskart office in Bengaluru"; "Cash prizes up to 1.5 lakh and B by Lenskart smart glasses"; "Direct pitch to Peyush Bansal and the Lenskart investment team"; "Lenskart presents Vision Hack powered by GrowthX". GrowthX page, 23:38 | |
| A comment by a co-founder asks how to get the Lenskart AI glasses hardware | CONFIRMED | Screenshot `linkedin_01_...`: "Co-Founder & COO @imersive.io ... how do we get access to the LensKart AI glasses hardware?" | His company line reads "AI Sizing": possibly a lead for the list of try-on and sizing firms. Not checked |
| A student describes a finished prototype for the "close the books" problem | PARTLY RIGHT | Same screenshot: "In EY's CAFTA case, we built a treasury prototype ... that auto-matched 98% of bank lines on synthetic data" | Small point: the prototype was built for a different case (an EY case, on made-up data). He links it to the day-one close; it was not built for Lenskart's problem |
| Nobody in the screenshot speaks about try-on | CONFIRMED | Same screenshot | Only two comments are visible |

### Section 3.1: Lenskart website (owner's test)

| Claim | Verdict | Evidence | Note |
|---|---|---|---|
| Tested 16:55 to 16:58 at lenskart.com/eyeglasses.html | CONFIRMED | Screenshots `lenskart-web_01` (16:55:35) to `_09` (16:58:35) | |
| Title "SETUP 3D TRY ON"; "FACE A LIGHT SOURCE, ALIGN YOUR FACE, TAKE OFF YOUR GLASSES, AND TUCK YOUR HAIR BEHIND YOUR EARS"; "LOADING..."; one button "TAKE PHOTO" | CONFIRMED | Screenshots `_01` and `_03` | |
| "Eyeglasses, 2707 Items", switch "3D Try-on ACTIVE", the same photo in every tile | CONFIRMED | Screenshot `_04` | |
| Tiles without try-on: Meller New Banna Demi, Vincent Chase Bold; one empty grey tile | CONFIRMED | `_06` (Meller New Banna Demi shows the product picture; the John Jacobs Icons Slim tile above is blank) and `_09` (Vincent Chase Bold) | |
| A separate viewer shows one frame alone as a 3D model | CONFIRMED | `_07` (frame alone, hand cursor) | |
| Lenskart Air Switch drawn with green or dark lenses | CONFIRMED | `_09` | |
| JUDGEMENT: not live; one still photo; pose identical over two minutes | CANNOT BE CHECKED | The pose is the same in `_04` (16:56:37), `_06` (16:57:11) and `_09` (16:58:35) | The evidence supports it |
| JUDGEMENT: the frame looks like a drawing placed on a photo | CANNOT BE CHECKED | Opinion from the pictures | |

### Section 3.2: the phone app

| Claim | Verdict | Evidence | Note |
|---|---|---|---|
| Google Play listing: "3D Try On - Try on different eyeglasses and sunglasses ... virtually" and "click and upload your image from your mobile camera" | CONFIRMED | "Click and upload your image from your mobile camera, try on the eyewear you like online". play.google.com/store/apps/details?id=com.lenskart.app, 23:40. The App Store listing has the same text (apps.apple.com, 23:40) | A store description can be years old |
| The listing "describes a photo, not live video", and the third-party guides "contradict the store listing" | PARTLY RIGHT | Lenskart's own technology page says the opposite of the listing: "Our virtual try-on uses AR to let you see how frames look on your face in real time—no mirrors or physical trials needed." lenskart.com/corporate/ourtech, 23:46 | docs/02 is missing this COMPANY source. So Lenskart itself says both "upload your image" and "in real time". The split "company says photo, blogs say live" does not hold. Nothing here proves how the app works today; only a test on a phone can |
| BLOG guides (BytePlus, Twimbit, Upraised, MarkHub) say the app works "in real-time", you can move your head, 180 or 360 degree view | PARTLY RIGHT | Twimbit: "Click '3D Try On' to take a selfie ... Try on multiple glasses ... in real-time, complete with a 360-degree view" (twimbit.com, 23:44). MarkHub: "superimpose any of the 10,000+ available styles onto their live or photographed face image, view frames in 360-degree rotation" (markhub24.com, 23:44) | BytePlus's link now opens a general BytePlus product page with nothing about Lenskart (23:43). Upraised could not be opened (TLS error, both tools). Twimbit itself starts with a selfie, so it does not clearly say "live video" |
| Complaint: frames "gigantic or tiny", arms float above the ears (Play Store) | NOT FOUND BY ME | The Play page shows no such review (23:40). Search for "gigantic" / "tiny" with Lenskart: nothing | |
| Complaint: "3D try doesn't work on many phones", very poor picture (MouthShut) | NOT FOUND BY ME | MouthShut served an empty page to the reader; Chrome timed out; WebFetch got HTTP 403 (23:40 to 23:42) | |
| Complaint: the face scan takes long, will not load; one user tried 10 times (App Store, Play Store) | NOT FOUND BY ME | The App Store page shows only 3 reviews, none of these (23:43) | A search summary shows an App Store review saying the 3D feature "never worked for me even after 10 trials". That says "never worked", not "slow". I could not open that review |
| "1 in 5 people ordered the wrong frame size" (UX case study on Medium; small study) | CONFIRMED | "I interviewed 5 people on a 1:1 call ... 1 out of 5 people ordered the wrong frame size". medium.muz.li, 23:43 | It is one person out of five interviewed. It is not a rate |
| Complaint: frames arrive too small, too loose or too tight (Trustpilot) | NOT FOUND BY ME | trustpilot.com's robots.txt forbids the page; not read (23:42) | |

### Sections 3.3 to 3.6: Lenskart's method, usage, Ditto, management

| Claim | Verdict | Evidence | Note |
|---|---|---|---|
| Lenskart's blog "Frame Size within seconds": with one still photo the face-width result can be wrong in low light or when not facing the camera | NOT FOUND BY ME | blog.lenskart.com refused (HTTP 403), 23:38. Not tried again | |
| FY2025: 38.59 million virtual try-ons and 37.87 million face and frame-size measurements in India through the apps | CONFIRMED | "During FY25, the brand conducted 38.59 million virtual try-ons and 37.87 million face/frame size measurements for our customers in India through our mobile applications." indianweb2.com (on the draft prospectus, Aug 2025), 23:45 | The prospectus itself was not opened. One analyst note (per MarkHub) says "applications and websites combined" |
| BLOG citing the prospectus: try-on with size is among "the most used features on its apps" | CONFIRMED (as a blog claim) | MarkHub's face-measurement post, read through WebFetch at 23:45: "frame recommendation and virtual try-on with size are the most used features on the company's mobile applications", attributed to an IPO note | Not found in the prospectus by me; a search found no primary source |
| BLOG: one in four app users use the feature; 10,000+ styles | OUT OF DATE | "One out of every four users coming to the Lenskart App today has started using the feature of Virtual Augmented Reality" and "choose from 10,000+ styles". Ramneek Khurana, exchange4media, 17 Oct 2021, read 23:54 | It is a 2021 figure, said during a two-week IPL advertising push. It is a company quote in the press, not a low-authority blog. Nothing newer found |
| Lenskart was a Ditto customer from 2016, website and app | CONFIRMED | "Lenskart has been one of Ditto's customers since 2016 and is using its technology on both – website and app." inc42.com, 26 Sep 2017, read 23:46 | |
| Sept 2017: minority stake for 1 million dollars (Rs 6.5 crore) | CONFIRMED | Medianama 27 Sep 2017 ("minority stake ... for $1 million"); Entrackr ("$1 million (Approx Rs 6.5 crore)"), both 23:46 | |
| Ditto showed the customer "in 180 degree angles" | CONFIRMED | Peyush Bansal: "see themselves in eyewear in 180° angles with realism" (Inc42 and Entrackr, 23:46) | Inc42 also says how it worked: it "records the user's face from multiple angles ... they can swipe on the image to turn the head". That is a recorded turn of the head, not live video. Useful for open question 2 |
| Ditto bought by 1-800 Contacts in October 2021 | CONFIRMED | "DRAPER, Utah, Oct. 7, 2021 ... 1-800 Contacts ... today announced the acquisition of Ditto Technologies". prnewswire.com, 23:47 | Wikipedia refused (HTTP 429), so the claim was checked on the press releases instead |
| Ditto bought by Fittingbox in October 2023 | CONFIRMED | "Toulouse, FRANCE (October 18th, 2023) – Fittingbox announced today that it has completed the acquisition of Ditto Technologies, Inc." fittingbox.com/en/resources/blog/fittingbox-acquires-ditto, 23:47 | |
| A Lenskart Singapore page has "ditto" in its address | NOT FOUND BY ME | lenskart.sg could not be opened (SSL error, both tools), 23:43 | docs/02 already says it was not opened |
| BLOG: the feature later became Lenskart's own, built in-house | CONFIRMED (as a blog claim) | MarkHub: "Lenskart's 3D Virtual Try-On was built indigenously rather than licensed from a third-party provider" (23:44) | The fact itself is not shown. Coverage of the prospectus says "its own facial analysis and frame recommendation tool" (indianweb2.com): that is face analysis, not necessarily the try-on drawing |
| Results call of August 2026 (BSE filing): engineering talent is the biggest concern | NOT FOUND BY ME | bseindia.com refused (HTTP 403, 23:47). Searched: "Lenskart earnings call 2026 engineering talent biggest concern"; "Q1 FY27 earnings call August 2026 engineering talent". A summary of the 12 Aug 2026 call (sovrenn.com, 23:47) does not mention it | Not shown false. A search summary says an analyst note of 12 Aug 2026 lists "talent ... engineering capabilities" among risks to watch; I did not open it |

### Section 4.1: Warby Parker (owner's test)

| Claim | Verdict | Evidence | Note |
|---|---|---|---|
| Tested 17:42 to 17:45 at warbyparker.com/eyeglasses/alden/pine/vto | CONFIRMED | Screenshots `warbyparker_02` (17:43:06) to `_11` (17:45:58) | |
| The consent text, word for word | CONFIRMED | Screenshot `warbyparker_02`: the text matches | |
| Live video; the frame stays on the face turned to each side, down and up | CONFIRMED | Screenshots `_04` to `_08`: the frame sits on the face in each pose, seconds apart | Delay not measurable from pictures, as docs/02 says |
| One frame at a time; colour and width choices; "Refit" button | CONFIRMED | `_04`: colour swatches, "Available Widths: Medium", "Refit" | |
| Alden, Pine, 395 dollars, tagged "Intelligent Eyewear"; Samson, crystal, 145 dollars | CONFIRMED | `_03` (listing: "Intelligent Eyewear", Alden $395, Samson $145); `_11` ("Crystal Moss and Cola Tortoise with Polished Silver") | |
| JUDGEMENT: looking up, the frame rides onto the eyebrows (`_08`); in the side view the arm is drawn over the hair (`_05`) | CANNOT BE CHECKED | Both pictures show it | The evidence supports both |
| JUDGEMENT: no lenses; no shadow; frame brightness does not follow the room (`_11`) | CANNOT BE CHECKED | One darker picture | Weakly supported: one picture, no measurement |

### Section 4.2: Fittingbox

| Claim | Verdict | Evidence | Note |
|---|---|---|---|
| Demo at fittingbox.com 18:11 to 18:12; 6 frame colours; sizes Medium and Large; 8 lens colours | CONFIRMED | Screenshots `fittingbox_04` (18:12:21) and `_06` (18:12:59): 6 frame colours, Medium and Large, 8 lens swatches | One of the 8 lens swatches is "none" (a crossed-out circle). The frame name "Blink" is not in the two pictures I opened |
| JUDGEMENT: arm passes behind ear and hair (`_04`); frame stays on the eyes looking up (`_06`) | CANNOT BE CHECKED | Both pictures show it | Supported |
| COMPANY: works "in real time for a live try-on session while other solutions require a photo for a recorded experience"; live mode and photo mode | CONFIRMED | Same words on fittingbox.com/en/glasses-virtual-try-on, 23:48; "Fittingbox offers both real-time virtual try-on and photo virtual try-on" | Vendor claim |
| COMPANY: fits the frame "in less than 400 milliseconds"; rebuilds the face in 3D; tracks in real time | CONFIRMED | "fits the frames on the face under 400 milliseconds" (fittingbox.com/en/virtual-try-on/standard-instore, 23:48); "Users can see glasses on under 400 milliseconds" (offer-comparison page, 23:53); "Reconstructs the face in 3D" and "Real-Time Tracking" (our-technology page, 23:48) | Vendor claim. No independent measurement found. The page does not say on which device |
| COMPANY: detects that you wear glasses and erases them | CONFIRMED | "Step 1 Detection of the user's real glasses / Step 2 Virtual removing of the real glasses"; "replaces them with a 3D digitized frame in real time". fittingbox.com/.../frame-removal, 23:48 | Shown at CES 2022 per the same page |
| COMPANY: US patent 10,042,188, issued 7 August 2018, "Process and method for real-time physically accurate and realistic-looking glasses try-on"; physically based materials and lights; glasses layer combined so the image shows through the lenses; computed shadows; single image, several pictures, video or live camera | CONFIRMED | Google Patents US10042188B2, 23:49: title as quoted; "Application granted 2018-08-07"; assignee FITTINGBOX; "physically-based appearance model of the materials and lights"; "the picture or video stream should show through the translucent parts (most notably the lenses)"; "the glasses should cast shadows on the user's face"; "a single image, a bundle of pictures, a video clip or a real-time camera streams" | Justia refused (HTTP 403), so Google Patents was used |
| COMPANY: "195k+ references", "1,200+ brands"; the Shopify app needs the frame in the database or digitised | CONFIRMED | "more than 195,000+ references including more than 1,200 brands" (glasses-virtual-try-on page, 23:48); "Find them in Fittingbox Database or digitize them in a few clicks" (apps.shopify.com, 23:49) | |
| BLOG (a competitor's page): "more than 4,000 clients" | CONFIRMED | Fittingbox says it itself: "to more than 4,000 clients worldwide and 10 million users each month". fittingbox.com/en/resources/faq-eyewear-virtual-try-on-technology, 23:48 | The label can be raised to COMPANY. Also from Fittingbox (29 June 2026): "more than 160 employees"; try-on sessions "from just 10 million in 2016 to an estimated 370 million in 2026"; clients named include Specsavers, Fielmann, Zenni, Afflelou, Atol |
| Owns Ditto since October 2023 | CONFIRMED | See section 3.5 above | |

### Sections 4.3 to 4.5: Perfect Corp, Snap, others

| Claim | Verdict | Evidence | Note |
|---|---|---|---|
| Perfect Corp: live 3D try-on on camera or uploaded photo; pupil-distance detection; built for prescription wearers | CONFIRMED | Perfect Corp's own press release of 20 Oct 2026 (financialcontent.com copy, 23:51): "keeping the live try-on smooth"; "The feature also works with uploaded photos"; "PD-based frame sizing stays precise"; aimed at "people who need glasses to see" | perfectcorp.com itself could not be opened (SSL error, both tools) |
| Perfect Corp press releases of 2021 and 2023: 3D frame model from three product pictures | NOT FOUND BY ME | Business Wire refused (HTTP 403, 23:52); perfectcorp.com not reachable | A search summary quotes both releases with "three product images"; I could not open either page |
| 20 Oct 2026: "GenAI-Powered Glasses Removal", rebuilds eyes, brows, skin and lighting behind the shopper's glasses in real time | CONFIRMED | "Its generative AI model rebuilds what is behind the glasses, including the eyes, brows, skin texture, and lighting"; "Published at October 20th 2026". financialcontent.com, 23:51 | It is the company's own release, so COMPANY rather than PRESS. Fittingbox has had glasses removal since 2022 (above) |
| BLOG: its tracking is called AgileFace | CONFIRMED | Perfect Corp's own US filing (F-1, 2022): "our AgileFace® face-rendering technology"; "Powered by our proprietary AgileFace® technology ... ultra-accurate facial detection". Read from the researcher's saved copy `work/pages/www.sec.gov/r3-sec-perfectcorp-f1-2022.txt`, 23:54 | Label can be raised to COMPANY |
| Snap: "Eyewear Try-On" template; Camera Kit web and mobile; estimates the room's light in real time | CONFIRMED | "Camera Kit Web: fully supported / Camera Kit Mobile: fully supported"; "Light Estimation: The Dynamic Environment map generates an environment map in real time from ... the Device Camera Input". developers.snap.com/.../eyewear-try-on, 23:52 | |
| PRESS (about 3.8 years old): Snap announced ray-traced reflections for products including eyewear | CONFIRMED | TechCrunch, "February 15, 2023": "Snap has introduced ray tracing technology to its AR Lens Studio" (23:52). Snap's guide lists "Virtual Products (jewelry, handbags, eyewear ...)" (23:52) | campaignme.com (the cited page) refused (HTTP 403) |
| NOT VERIFIED: whether ray tracing runs in Snap's eyewear try-on | (new fact) | Snap's ray-tracing guide: "Camera Kit Web: not supported"; "Camera Kit Mobile: Partially supported. Supported on iOS only". developers.snap.com/.../raytracing-guide, 23:52 | This answers part of the open point: on the web, Snap's try-on has no ray tracing; in apps, only on iPhone |
| A Snap patent says ray tracing is heavy for phones | NOT FOUND BY ME | No patent number is given; I did not find it | |
| Section 4.5 names (Banuba, VirTry, DeepAR, Smart Mirror by ABS, Araya, Lurma Optic, Smartshopper, Titan Eye+) | not checked | They are only named, not claimed | The cited GlamAR page (glamar.io/blog/best-try-on-glasses, 23:50) no longer mentions Titan Eye+ in its text |

### Sections 5 to 7: side by side, what is missing, prices

| Claim | Verdict | Evidence | Note |
|---|---|---|---|
| "So live try-on runs in a browser on a laptop without a GPU (SEEN)" | PARTLY RIGHT | The laptop (CLAUDE.md) has "Intel UHD graphics, no separate GPU" | It has no separate GPU, but Intel UHD is a GPU (built into the processor), and browsers draw 3D with it. Say "without a separate GPU" |
| "The 'live' half of Lenskart's sentence is already done by Warby Parker and Fittingbox" | CANNOT BE CHECKED | JUDGEMENT | It overstates. docs/02 itself says "Delay and smoothness cannot be judged from stills", and nobody measured delay. "Live video works" is shown; "fast enough to feel live" is not |
| Section 6 list (lenses, shadow, light, contact) | CANNOT BE CHECKED | JUDGEMENT from stills | Supported by the pictures. Fittingbox's patent describes lens see-through and shadows, so the gap may be in the demo, not in what Fittingbox can do |
| Fittingbox Shopify app: 59 to 199 dollars a month for about 10 to 200 products; a 299-dollar plan appears in one place; sources disagree on the limits | PARTLY RIGHT | Shopify listing (23:49): Bronze ₹5,456 a month (≈ $59 at the page's rate) "Up to 10 active products / Up to 500 unique users by month"; Silver ≈ $99, 50 products, 1,500 users; Gold ≈ $199, 200 products, 3,500 users. LetsMetrix (23:49) and TryOn Virtual (23:49) give the same | Right: $59 to $199 for 10 to 200 products. Not found by me: the $299 plan. Wrong: the three sources I opened agree on the limits. Missing from docs/02: every plan also caps unique users a month (500 / 1,500 / 3,500), which matters for a big seller |
| Fittingbox enterprise and in-store: by quote only (BLOG) | CONFIRMED | Fittingbox's offer page shows no prices and says "Request a free demo, a free quote" (23:53) | Label can be raised to COMPANY |
| Perfect Corp Shopify app: 379 dollars a month for 100 products; 569 for 300 (BLOG, second-hand) | CONFIRMED | Shopify listing (23:49): Essential ₹35,050 a month (≈ $379) "100 SKUs"; Premium ₹52,621 (≈ $568) "300 SKUs" | Now first-hand. Label can be raised to COMPANY |
| SpikeSecure (Coimbatore): Rs 4 to 10 lakh, 8 to 10 weeks, browser try-on on an existing store | CONFIRMED | "Web try-on widget – ₹4–10 lakh / Browser-based try-on on your existing store ... 8–10 weeks." spikesecure.com/ar-virtual-try-on-development/eyewear/, 23:50 | |
| Cartoon Mango (Bengaluru): Rs 10 to 25 lakh for a basic one-category try-on | NOT FOUND BY ME | cartoonmango.com could not be opened (SSL error, both tools), 23:50 | |
| Lenskart: 2,707 eyeglasses on one list page (SEEN) | CONFIRMED | Screenshot `lenskart-web_04` | |

### Section 8: Indian companies

| Claim | Verdict | Evidence | Note |
|---|---|---|---|
| The owner opened all five sites 22:26 to 22:27 | CONFIRMED | Screenshots `india_03` (22:27:06), `india_04` (22:27:19), `india_05` (22:27:32) | |
| GlamAR: eyewear page says frames are placed on the customer's live video; pupil-distance measurement | CONFIRMED | "lets shoppers preview eyeglasses and sunglasses on their face in real time using camera-based AR"; feature list "PD Measurement". glamar.io/solutions/eyewear-virtual-try-on, 23:50 | Vendor claim |
| PRESS: GlamAR runs on Vision Express India's website; 1,000+ styles turned from 2D pictures into 3D; about 3,900 try-on sessions since launch | CONFIRMED | "converted more than 1,000 eyewear styles from existing 2D product assets into production-ready 3D models ... around 3,900+ virtual try-on interactions". digitalterminal.in and technuter.com (dated 22 Sep 2026), 23:50 | The press says "interactions", not "sessions" |
| GlamAR is a general AR platform with eyewear as one category | CONFIRMED | Its page offers skin analysis, furniture, 3D models, AR ads besides eyewear (23:50) | |
| KiXR: eyewear page claims 50+ installations and "market leader in India" | CONFIRMED | "50+ global installations, Market leader in India". kiksarvr.com/eyewear/Virtual-Try-On-For-Eyewear.html, 23:50 | |
| KiXR is "a general 3D and metaverse company" | PARTLY RIGHT | The same page claims "KiXR created 70,000+ 3D eyewear models and delivered 50Mn+ VTO sessions in eyewear alone"; "two pictures of each of your SKUs"; office in "Whitefield Bangalore" (KiKsAR Technologies Private Limited) | It does sell several categories, but it makes large eyewear claims that docs/02 leaves out. They are vendor claims, unchecked, and they bear on hypothesis point 3 |
| mirrAR home page shows Tommy Hilfiger, Kenneth Cole, Anne Klein, Tanishq; its blog has a post on eyewear try-on | CONFIRMED | Screenshot `india_03`; mirrar.in blog post dated 12 March 2025 (23:50) | |
| SpikeSecure: Coimbatore web and software agency, 50+ projects, founded 2018; offers to build eyewear try-on | CONFIRMED | Screenshot `india_04` ("50+ projects delivered", "2018 founded in Coimbatore"); service page above | |
| Cartoon Mango: "AI & Software Development Company" from Bangalore | CONFIRMED | Screenshot `india_05` (a Google result: "Cartoon Mango builds AI-powered apps ... from Bangalore") | Its own site could not be opened by me |
| "No Indian company that makes only spectacles try-on was found" | CANNOT BE CHECKED | A "not found" cannot be confirmed | KiXR's eyewear claims (above) should be checked before this is relied on |

### Section 9: research papers

| Claim | Verdict | Evidence | Note |
|---|---|---|---|
| "Facial Image Preparation for Virtual Eyeglasses Try-On: A Review" (MDPI Electronics, 2026) covers 2D overlay, 3D model, real-time AR and generative try-on; says no independent full camera-to-screen delay measurement exists | CONFIRMED | Abstract: "This review examines preparation for 2D overlay, 3D model-based, real-time augmented reality and generative try-on"; table row: "no independent complete capture-to-display latency measurement". mdpi.com/2079-9292/15/22/5282, 23:53 | |
| LiveMirror (arXiv 2611.30461, November 2026): clothes; needs 10 to 15 camera frames for one result on an RTX 4080; generates in the background; picture slightly old | CONFIRMED | "A diffusion try-on model at 384×512 takes 10–15 camera frames to produce one result on an RTX 4080"; "generation never blocks the display, every displayed frame is an optical-flow warp of the latest generated keyframe". arxiv.org, submitted 23 Nov 2026, read 23:52 and 23:53 | Garments (Indian ethnic wear). A new result every 370 to 490 ms |
| LiveVVT (2608.26714), SwiftTry (2412.10178), Tstars-Tryon 1.0 (2604.19748), Oxygen-TryOn (2607.21694): try-on for clothes and other items | CONFIRMED | Titles match on arxiv.org/abs, 23:52 to 23:53 | |
| "Text-guided Eyeglasses Manipulation with Spatial Constraints" (2304.12539); "Breaking the Sub-Millimeter Barrier: Eyeframe Acquisition from Color Images" (2602.16281) | CONFIRMED | Titles match on arxiv.org/abs, 23:53 | |
| Two ScienceDirect papers (thin eyeglasses frames from one picture; CSIR4G) | NOT FOUND BY ME | sciencedirect.com refused (HTTP 403), 23:53 | |

### Section 13: what Claude got wrong

| Claim | Verdict | Evidence | Note |
|---|---|---|---|
| "Fittingbox's patent covers those points" (lenses, light, shadow) | CONFIRMED | See the patent row in section 4.2 | |

### Links in section 14 that did not open or do not say what they are cited for

| Link | What happened |
|---|---|
| blog.lenskart.com (2 links) | HTTP 403, bot check. Not tried again |
| x.com (Udayan Walvekar post) | Could not connect (SSL error, both tools). The tracks list (AR/VR, Diffusion Models ...) in docs/01 is therefore not checked |
| appgrooves.com | The site's name does not resolve: the link looks dead |
| mouthshut.com | Empty page; Chrome timed out; WebFetch HTTP 403 |
| trustpilot.com | robots.txt forbids it |
| byteplus.com/en/topic/18458 | Opens, but shows a general BytePlus product page, nothing about Lenskart |
| upraised.co, bamigos.com, lenskart.sg, perfectcorp.com (3 links), cartoonmango.com | SSL or TLS error with both tools. The same error came from x.com, so it may be this network, not the sites |
| bseindia.com PDF | HTTP 403 |
| en.wikipedia.org/wiki/DITTO | HTTP 429 (too many requests) |
| patents.justia.com | HTTP 403 (Google Patents used instead) |
| campaignme.com | HTTP 403 (TechCrunch used instead) |
| sciencedirect.com (2 links) | HTTP 403 |
| glamar.io/blog/best-try-on-glasses | Opens, but no longer mentions Titan Eye+ |

## Checks of CLAUDE.md (only "How the area was found" and the table under "Where things stand")

Read 2026-12-10, 23:37 (the copy changed during the evening; checked as it stood at 23:58).

| Claim | Verdict | Evidence | Note |
|---|---|---|---|
| Lenskart's head of technology publicly listed try-on among the "real problems we need solved" at the 19 December 2026 hackathon; the quote | CONFIRMED | Screenshot `linkedin_02_...`; GrowthX page (23:38). See docs/02, section 2, above | |
| Lenskart acquired Tango Eye in October 2023 | CONFIRMED | "Lenskart Acquires AI-Powered Analytics Startup Tango Eye", dated "30 Oct'23"; "Lenskart was an early investor in Tango Eye and infused capital in the computer vision startup in 2020". inc42.com, 23:58 | |
| What the owner said on the evening of 2026-12-10 | CANNOT BE CHECKED | The owner's words | |
| "Nothing has been built, downloaded or installed" | OUT OF DATE | At 23:58 the folder holds `scripts/fetch_page.py` and a test rig being written in `scripts/rig/` (server.js, cdp.js, head_geometry.py and more, changed 23:46 to 23:56) | True when written; no longer true |
| Table: Lenskart website takes one still photo, not live, asks to take glasses off | CONFIRMED | Screenshots `lenskart-web_03`, `_04`, `_06`, `_09` | The app is a separate question (docs/02 3.2) |
| Table: Warby Parker (USA) live video, frame follows the head | CONFIRMED | Screenshots `warbyparker_04` to `_08` | |
| Table: Fittingbox (France) live; the arm goes behind the ear and hair; the frame stays on the eyes looking up | CONFIRMED | Screenshots `fittingbox_04`, `_06`; Fittingbox is in Toulouse, France (fittingbox.com, 23:47) | "Clearly better" is the owner's and Claude's judgement |
| None of the three would pass as a real photo | CANNOT BE CHECKED | JUDGEMENT from stills | Supported by the pictures |

## Checks of docs/03-EXISTING-PRODUCTS.md

Read 2026-12-10, 23:59 (file last changed 23:40). Checks done 23:59 to 00:02 on 2026-12-11.
Anything added to docs/03 after 23:40 is not checked here.

### Fittingbox

| Claim | Verdict | Evidence | Note |
|---|---|---|---|
| Technology named "FBX CoreAI": AI engine ("AI built specifically for eyewear"), vision engine (3D face, pupil distance and fitting height, real-time tracking), 3D engine ("sub-millimeter modeling", "reproduces light, materials, lenses and finishes", "automated digitization") | CONFIRMED | All these words are on fittingbox.com/en/about-us/our-technology (my copy, 23:48): "AI Built Specifically for Eyewear"; "Measures pupillary distance and fitting height"; "Sub-millimeter modeling"; "Reproduces light, materials, lenses and finishes"; "Automated digitization" | Vendor claims |
| Claims "real-time tracking as the user moves, while guaranteeing their anonymity"; no number for speed on that page | CONFIRMED | Same page; no "millisecond" or speed figure on it | Fittingbox's other pages do give "under 400 milliseconds" (see docs/02 checks) |
| Product page: "developed in HMTL 5", any device with a front camera; live video and a photo mode | CONFIRMED | "as it is developed in HMTL 5"; "it only needs access to the front camera/webcam"; "both real-time virtual try-on and photo virtual try-on". fittingbox.com/en/glasses-virtual-try-on, 23:48 | The typo "HMTL" is Fittingbox's own |
| "Web only" | PARTLY RIGHT | Fittingbox's help centre has an "iOS SDK" section (menu of the compatibility page, 23:59) | docs/03 itself says this further down (judgement 1). Better: "web first; an iOS kit exists" |
| Products: Standard, Advanced, Shopify app; 195,000+ frames of 1,200+ brands; other frames made in its "patented 3D studio" | CONFIRMED | "Standard or Advanced"; "App for Shopify"; "more than 195,000+ references including more than 1,200 brands"; "thanks to our patented 3D studio". Same page, 23:48 | |
| Live mode needs a licence with Live Mode enabled | CONFIRMED | "You must have a license with Live Mode enabled to access Live Experience." help-center/faq-why-is-live-experience-not-available, 23:59 | |
| iPhone with Chrome or Firefox: "Compatibility not guaranteed"; iOS 16.6 and older not supported | CONFIRMED | Compatibility table: "iOS (iPhone, iPad) / Safari / Chrome / Firefox / Compatibility not guaranteed"; "iOS 16.6 and older / All browsers / ❌". help-center/compatibility, 23:59 | The text copy does not show which column (live or photo) the words sit in. Supported iOS "as of July 2026: iOS 26, iOS 18 and iOS 17.7" |
| Links opened inside Instagram, Facebook, X or Snapchat cannot use the camera; on iPhone "Local photo only" | CONFIRMED | "If a user clicks on a shared link from an application like Twitter, Instagram or Facebook they won't be able to use their camera due to Android and iOS limitations" (vto-requirements, 23:59); "(iOS limitation) Local photo only" (compatibility) | |
| No personal support for phone-app integration; advice is a WebView | CONFIRMED | "We do not offer personalized support for VTO integration on mobile apps (iOS or Android)"; "Step 1 - Integrate a WebView" (do-you-offer-support-for-native-integration-mobile, 23:59) | |
| Minimum 4 Mbps recommended; slow connection gives "longer loading times" | CONFIRMED | "it's recommended to have a minimum bandwidth of 4 Mbps"; "may result in longer loading times" (vto-requirements, 23:59) | |
| A whole FAQ page on slow loading, a checklist ending with contacting support | CONFIRMED | "[FAQ] Why is VTO loading time too long ?"; "Please contact our customer support for further assistance" (faq-load-time-too-long, 23:59) | |
| Glasses removal fails on rimless frames or when not facing the camera; check light, low battery, power-saving mode, the device's age; removal is a licence option | CONFIRMED | "especially rimless frames) or because you are not facing the camera directly"; "Is the device on low battery ? / ... power-saving mode ? / What is the device's age ?"; "Make sure Frame Removal is activated on your license number" (faq-why-isnt-frame-removal-applied, 23:59) | |
| Shadows only with the "Premium Experience" option; they look different between front and arms | CONFIRMED | "Add cast shadows simulation in the VTO (only for Premium Experience licenses)" (changelogs, 23:59); "Shadows look different between the frames and the temples" (faq-how-do-shadows-work, 23:59) | |
| July 2025: "Temporarly rolled back Automatic size guarantee feature due to performance issues on user detection" (10.10.4); gender choice used until version 11.5 (December 2026) | CONFIRMED | Changelog: "VERSION 10.10.4 - 2025-23-07 ... Temporarly rolled back Automatic size guarantee feature due to performance issues on user detection". Release notes: "Version 11.5.0 – December 2026 ... A simpler experience, without requiring gender selection" | |
| December 2026, 11.5: "Improved detection processing helps reduce waiting ..."; "Improved initial frame positioning" | CONFIRMED | Release notes, 23:59 | |
| "November 2023: adjusted the time frame during which we try to recover the face tracking when it is temporarily lost" | PARTLY RIGHT | The words are right, but they sit under "Version 10.1.0 - December 7th, 2023" in the release notes (23:59) | December 2023, not November |
| March 2024: iOS 14 moved to not supported (WebAssembly); January 2024: callback for "low performances from the device" to "the user detection protocole failing" | CONFIRMED | Release notes: under "Version 10.4.0 - March 12th, 2024" and "Version 10.2.0 - January 5th, 2024" | |
| Known issues: "We currently have no known issue" | CONFIRMED | help-center/known-issues, 23:59 | |
| Changelog dates are mostly year-day-month ("2026-12-11" is 12 November 2026); version 11.0.4's date fits neither order | CONFIRMED | "VERSION 11.0.4-0 - 2026-12-06" sits between 4 May and 21 May 2026 releases; as 12 June or 6 December it is out of order either way | |
| Black screen on iOS Chrome (December 2024); crash if started before loading (March 2025); black canvas when its box changed size (May 2026) | CONFIRMED | Under 10.9.1 (2024-19-12), 10.9.7 (2025-12-03) and 11.0.3 (2026-04-05) in the changelog | |
| In 2026 a version every one to five weeks; Hindi added November 2026; June 2026 option "to display lower quality frames in 3D Viewer" | CONFIRMED | 2026 gaps run from 7 days (21 to 28 Jan) to 36 days (21 Jul to 26 Aug); Hindi under 11.0.14 (2026-12-11 = 12 Nov); lower-quality option under 11.0.7 (2026-17-06 = 17 Jun) | "Almost every change is about the shop screen" is a judgement; the changelog fits it |
| JUDGEMENTS 1 to 5 (web product; weak points; size not solved by tracking; best features are paid; no published measurement of speed or accuracy) | CANNOT BE CHECKED | | All five are supported by the pages above. On 5: Fittingbox's marketing does state "under 400 milliseconds"; that is a claim, not a measurement, so the judgement stands |

### Auglio, and what it says about others

| Claim | Verdict | Evidence | Note |
|---|---|---|---|
| Page "Best Virtual Try-On for Eyewear (2026)", last updated May 2026; splits the market into specialists (Auglio, Fittingbox, GlassOn), cross-category (Perfect Corp) and developer kits (Banuba) | CONFIRMED | "Last updated May 2026"; "eyewear-specialist platforms (Auglio, Fittingbox, GlassOn), cross-category platforms (Perfect Corp), and SDK / custom development platforms (Banuba)". auglio.com/en/best-virtual-try-on-eyewear-2026, 00:00 | |
| About itself: 100,000+ frames in 3D; SEMI-3D, AI-made and photorealistic models; cardless PD from the $119 plan; Shopify from $49; clients Victoria Beckham, Bupa Optical, Garrett Leight, Zoff Japan; Zoff "4x increase in conversions" | CONFIRMED (as Auglio's own claims) | "100,000+ pre-digitised frames"; "Three 3D tiers: SEMI-3D, AI-assisted, and premium photorealistic"; "Cardless Auto-PD from the $119/month Basic plan"; "Zoff Japan reported a 4× increase in conversions"; "Trusted by Victoria Beckham, Bupa Optical, Garrett Leight and Zoff Japan, with a Shopify starter plan from $49/month" | Banuba's page (December 2026) says "Auglio lists 500,000+ products in its database": the two numbers disagree. Not checked further |
| About Fittingbox: founded 2006; 195,000+ frames, 1,200+ brands; 4,000+ clients; PD sold as a separate product line | CONFIRMED | Auglio: "PD measurement is offered as part of its Optical Fit product line, separate from the standard VTO subscription". Fittingbox's own pages confirm 2006, 195,000+, 1,200+ and 4,000+ (see docs/02 checks) | The PD point is Auglio's word only |
| About GlassOn: Vietnamese early-stage startup; 3D model from two product photos; PD needs a credit card at the camera | CONFIRMED (as Auglio's claims) | Auglio says all three. GlassOn's Shopify listing names the maker "Spring Knowledge Global Joint Stock Company" (apps.shopify.com/glasson, 00:02) | Two photos and the card: GlassOn's own page not checked |
| About GlassOn: "price not public" | WRONG | GlassOn's own Shopify listing (00:02): "Starter / Free to install ... Up to 10 Glasses Models / Usage limited to 2 months"; "Growth ₹4,531.54 / month" (≈ $49); a higher plan "₹18,403.60 / month" (≈ $199) | Auglio's statement is wrong for the Shopify app. Banuba's December 2026 page agrees: "a free Starter plan, then $49 or $199 per month" |
| About Perfect Corp: one engine shared with beauty; about Banuba: a kit, the eyewear product is built by the buyer | CONFIRMED (as Auglio's claims) | "Cross-category platform covering beauty, accessories and eyewear from one engine"; Banuba: "the eyewear experience ... must be built in-house" | "So less depth for eyewear" is the researcher's reading of Auglio |

### The list of names

| Claim | Verdict | Evidence | Note |
|---|---|---|---|
| Zenni Optical's try-on is by Ditto (Zenni's own blog) | CONFIRMED | "The Zenni Virtual Try-On feature was created in partnership with technology company DITTO. It enables consumers ... to capture a short five-second video that includes a 3D 180-degree scan of their face." ca.zennioptical.com blog, 00:01 | That is a recorded video, not live. Ditto now belongs to Fittingbox, and Fittingbox lists Zenni as a client (29 June 2026) |
| Jeeliz glasses widget is marked "legacy" on GitHub | CONFIRMED | "WARNING: This repository (Jeeliz VTO widget) is for our legacy solution." github.com/jeeliz/jeelizGlassesVTOWidget, 00:00 | Jeeliz says its new product makes 3D models "from pictures extracted from the product page" |
| Topology Eyewear: custom-fit frames from an iPhone face scan (TechCrunch 2017) | CONFIRMED | "custom-fit glasses from a 3D scan of your face"; "The Topology app, available on iOS"; "taking a video selfie". techcrunch.com, 2 Oct 2017, read 00:01 | |
| Acep TryLive, TRYME, Fitting Monster, Luna named by a market report | CONFIRMED | "Key Players: Perfect Corp., Fittingbox, Luna, Visage Technologies, TRYME, Fitting Monster, Camweara, Acep Trylive". verifiedmarketreports.com, 00:01 | Warning: the same report says the market "was valued at $ 21.8 Billion in 2026". That is not believable for this niche (Fittingbox, the leader, reported about 9.7 million euros of turnover for 2022 per a search result I did not open). Do not use that report's numbers |
| TryItOn Eyewear, Lookable and others named by CB Insights | NOT FOUND BY ME | The CB Insights page text (00:01) holds none of these names; the list is probably loaded by script | |

## Checks of docs/research/

### Claims carried from r1 and r2 into docs/03 ("What r1 found", "What r2 found") and docs/04 section 4

Done first, as the coordinator asked. docs/03 read again at 00:11 (file changed 00:09).
Pages opened by me 00:11 to 00:13, unless a row says otherwise.

| Claim | Verdict | Evidence | Note |
|---|---|---|---|
| Lenskart's website try-on runs on Google's MediaPipe (`@mediapipe/face_mesh@0.4`, `@mediapipe/selfie_segmentation@0.1`) and still says "Create New Ditto" / "My Dittos" | CONFIRMED | My own copy of lenskart.com/corporate/ourtech (23:46) holds `@mediapipe/face_mesh@0.4` (4 times), `@mediapipe/selfie_segmentation@0.1` (5 times), "Create New Ditto" and "My Dittos" | The code is in the site's shared bundle, so it shows what the site loads, not on which page. Owndays not checked by me |
| Fittingbox Luna page: "Size Guarantee" from "General Pupillary Distance average statistics (default option)" | CONFIRMED | Same words, fittingbox.com/en/glasses-virtual-try-on/luna-virtual-try-on, 00:07 and 00:11 | |
| Luna page: "Premium Positioning: A more accurate positioning of the temples of the frame when the face moves"; "Premium Hosting: A faster connection thanks to hosting in Europe / Asia Pacific / North America"; "Recorded Mode" "coming soon"; "under 400 milliseconds" | CONFIRMED | All four on the same page, 00:11: "allows to see glasses on the user's face under 400 milliseconds" | Vendor claims |
| Fittingbox makes 88,000 new 3D frames a year | CONFIRMED | "Its annual production of 3D digitized frames has also grown strongly, reaching 88,000 pairs today" (Fittingbox, 29 June 2026, read 23:54) | |
| Specsavers chose Fittingbox for its removal tool after a side-by-side test | CONFIRMED | "we tested the performance side by side, not only with the previous performance of the old tool but also against the other markets"; "now Fittingbox have the removal tool ... as ... the only provider of this removal tool, then effectively Fittingbox is the right fit for us". fittingbox.com Specsavers case study, 00:11 | His words on a vendor page. "The only provider" is his claim; Perfect Corp and Snap also offer removal |
| Perfect Corp's October 2026 release lists the old method's faults: faint outline of the old frame, smudged skin, thick frames, tinted lenses, glare | CONFIRMED | "This often leaves a faint outline of the old frame, smudged skin, or a distorted eye area, and it struggles with thick frames, tinted lenses, and lens glare." financialcontent.com reprint of the 20 Oct 2026 release, 23:51 | |
| Snap's removal skips tinted glasses; Snap's true size only on Face ID iPhones; elsewhere the frame is resized to the face | CONFIRMED | "currently will target regular glasses (not shaded)"; "True Size is only supported on Apple devices that support Face ID"; "Usually, in Try-On mode, glasses automatically resize to match the user's face". developers.snap.com Lens Studio 4.55.1 eyewear template, 00:12 | That page is an older version (4.55.1) of Snap's docs |
| Head turn: 60 degrees (Perfect Corp, DeepAR), 80 (Banuba) | CONFIRMED | Perfect Corp: "turn their heads up to 60 degrees side to side and 45 degrees up and down" (20 Oct 2026 release). DeepAR glasses try-on table: "Max angle [deg] 60" on each phone (docs.deepar.ai/.../performance, 00:11). Banuba: "Angles, degree 80" (docs.banuba.com/.../technical_specification, 00:11) | Banuba's 80 is for its face tracking in general; DeepAR's 60 is for its glasses try-on |
| Frame rates 25 to 60 a second "on named phones" (Banuba, DeepAR) | CONFIRMED | DeepAR: 60 (capped) on iPhone 13 Pro, Galaxy S23, MacBook Pro; 30 on Pixel 8 and Galaxy S21+. Banuba: 25 ("Android Low"), 30 ("Android High", iOS) | Small point: Banuba gives tiers, not phone names. All DeepAR phones named are mid-to-high models; no cheap phone |
| Fynd took about a quarter for 1,000 Vision Express frames, "the real work" (its own officer) | CONFIRMED | "The real work is in building the 3D catalogue ... Converting more than a thousand Vision Express frames into production-ready 3D models within a quarter" (Ragini Varma, Fynd). digitalterminal.in and technuter.com, 23:50 | |
| Camweara 990 dollars a year | CONFIRMED | "$990/ Year"; "300 products"; "Unlimited users for jewelry, eyewear". camweara.com/pricing, 00:11 | Owner "Modaka Technologies Pvt. Ltd." (about page, 00:13). Bengaluru and the 66 Shopify reviews: not checked by me |
| KiXR claims 50 million+ eyewear sessions and names no clients | CONFIRMED (first part) | "delivered 50Mn+ VTO sessions in eyewear alone" (kiksarvr.com, 23:50) | "Names no clients": I did not look for client names |
| Perfect Corp's large customers fell from 139 to 113; it is being taken private | CONFIRMED | "The number of Key Customers ... as of June 30, 2026 was 113 compared to 139 as of June 30, 2025" (finviz.com reprint of its results, 00:11). Going private: "Agreement and Plan of Merger ... dated as of July 10, 2026, with ProjectNY"; "expected to close during the last quarter of 2026" (financialcontent.com, 00:11) | Whether the deal has closed: not checked |
| Zenni runs on Fittingbox (CODE) and still asks for a card held to the forehead | CONFIRMED | Zenni's help page code holds "fittingBox.modal..." strings; text: "hold a credit card-sized card against your forehead for reference". zennioptical.com/help/frames-fitting/virtual-try-on, 00:12 | The same page says "You can even use this feature while wearing your current glasses!" |
| Auglio: "±1.5 mm in 91% of cases" | CONFIRMED (as Auglio's claim) | auglio.com/en/products/auto-pd-measurement, 00:07 | Its own FAQ on the same page says "within ±1-2 mm" |
| 3D frames at "$35 to $39 a frame (Auglio, LessLens)" | CONFIRMED | Auglio: "Full 3D models start at $35/SKU" (apps.shopify.com/magic-mirror-fashion-optics-jewelry, 00:12); LessLens "$39 each", "$9" per colour (00:05) | Auglio's pricing page itself (auglio.com/en/pricing) does not show the $35 |
| "At GlassOn a person checks each model, and one shop waited 3 days" | PARTLY RIGHT | GlassOn's listing: "+1$ for each request for a 3D model adjustment made by a human designer" (00:02). A review in r1's saved copy (`r1-shopify-glasson.txt`): "After waiting for 3 days after the GLB model was uploaded, I finally received a response from the team" | A person fixes a model when asked ($1 each); the listing does not say a person checks every model. The 3-day review was not in the review set shown to me |

### More r1 and r2 claims in docs/03's summaries (spot checks, 00:24 to 00:26)

"CODE" means the name was found in the page's own code; I fetched each page myself and searched
the saved copy.

| Claim | Verdict | Evidence | Note |
|---|---|---|---|
| Mister Spex uses Fittingbox (CODE), earlier Ditto | CONFIRMED | misterspex.de/brillen/ code: "fittingboxApiKey", "FittingboxToggle"; also "ditto-try-on-pg", "ditto-switch" | |
| Zoff loads Auglio's script | CONFIRMED | zoff.co.jp/shop/ code: "auglio-tryon-btn", "auglio.com/ccf000b1..." | |
| Owndays (majority owned by Lenskart since 2022) loads the same script as Lenskart | CONFIRMED | owndays.com/sg/en/ code: "@mediapipe/selfie_segmentation@0.1" (2), "DITTO" (5), "LENSKART" (29). TechCrunch, 30 Jun 2022: "Lenskart acquires majority stake in eyewear brand Owndays" | `@mediapipe/face_mesh` was not in that one page; the other strings match Lenskart's |
| EssilorLuxottica runs one "Virtual Mirror" on Clearly and Glasses.com | CONFIRMED | clearly.ca/en-ca/c/virtual-mirror: "Virtual Mirror" (24), "luxottica.com/..." assets; glasses.com/gl-us: "Virtual Mirror" (2), "luxottica.com/..." assets | "One script" is a reading of the shared name and assets |
| Amazon: free to sellers, phone app only | CONFIRMED | "There is no cost for adding 3D models and augmented reality to your Amazon product listings"; "Virtual Try-On options on the Amazon shopping app ... iOS and Android". sell.amazon.com/tools/3d-ar, 00:25 | |
| Warby Parker's 2019 launch was iPhone X and later only | CONFIRMED | "built on Apple's ARKit, and the feature is only available to users on the Warby Parker iOS app on an iPhone X or later". techcrunch.com, 4 Feb 2019, read 00:25 | |
| GlamAR's owner Fynd is majority owned by Reliance | CONFIRMED | "Reliance to pick up 87.6 pc stake in Google-backed Fynd for Rs 295 Cr". yourstory.com, 5 Aug 2019, read 00:25 | 2019 figure; today's share not checked |
| Threekit no longer sells try-on | CANNOT BE CHECKED | A "no longer" claim. Consistent with: threekit.com/immersive-shopping-suite has no "try-on" text (00:25) | |
| ditto.com belongs to an unrelated company | CONFIRMED | Title "Ditto - Resilient Edge Device Connectivity". ditto.com, 00:25 | |
| Jeeliz widget's licence is commercial; Jeeliz calls it old | CONFIRMED | "Jeeliz VTO commercial software license"; "legacy solution" (github.com/jeeliz/jeelizGlassesVTOWidget, 00:00) | |
| glassarview abandoned in 2022 | CONFIRMED | Last commit "2022-11-07T19:25:18Z" (commits feed, 00:25) | |
| WebAR.rocks.face is MIT | CONFIRMED | "This code is released under MIT Software license." (github.com/WebAR-rocks/WebAR.rocks.face, 00:25) | |

### r4-how-to-build-technical-options.md (numbers, first part)

Read 2026-12-11, 00:08 (file last changed 00:04; sections 1 to 7 present). Pages opened by me
00:09 to 00:10. Every number below was found on the page itself.

| Claim (r4 section) | Verdict | Evidence | Note |
|---|---|---|---|
| 1.1 MediaPipe Face Landmarker: 478 points; "Runs in your browser with WebAssembly"; face finder 128 x 128, landmarks 256 x 256, float 16 | CONFIRMED | "478 3D facial landmarks"; "Runs in your browser with WebAssembly."; "FaceDetector: 128 x 128", "FaceLandmarker-V2: 256 x 256", "float 16". ai.google.dev/.../face_landmarker, 00:09 | |
| 1.1 Face Mesh paper (2019): full model 2.5 ms iPhone XS, 7.4 ms Pixel 3, error 3.96%; on the phone's graphics chip; 1 Euro filter for jitter; about 30K training photos | CONFIRMED | Table row "Full (256×256) 3.96% 2.5 7.4"; "The speed estimations are based on the TensorFlow Lite GPU framework"; "the 1 Euro filter"; "around 30K in-the-wild mobile camera photos". ar5iv 1907.06724, 00:09 | The lightest-model numbers (0.7, 2.6 ms; 5.29%) not read by me. The paper's 2.56% (annotators) and 1.7K test pictures match the "model card" figures r4 gives second-hand |
| 1.1 Attention Mesh "runs at over 50 FPS on a Pixel 2 phone" | CONFIRMED | Same words, arxiv.org/abs/2006.10962, 00:09 | |
| 1.1 ARCore: "a center pose, three region poses, and a 468-point 3D face mesh", "without specialized hardware" | CONFIRMED | developers.google.com/ar/develop/augmented-faces, 00:09 | |
| 1.3 3DDFA_V2: "about 1.35ms/image on CPU"; face finding "15ms for a 720p image"; i5-8259U MacBook Pro; MIT | CONFIRMED | Same words, github.com/cleardusk/3DDFA_V2, 00:09 | |
| 1.3 DECA non-commercial; Google GNM Apache 2.0 | CONFIRMED | "available for non-commercial scientific research purposes" (DECA); "Apache-2.0 license" (GNM), 00:10 | |
| 2.1 Chrome 121: WebGPU on by default only on "Android 12 and greater powered by Qualcomm and ARM GPUs" | CONFIRMED | Same words, developer.chrome.com/blog/new-in-webgpu-121, 00:09 | |
| 2.2 WASM SIMD "1.7-4.5X", threads "another 1.8-2.9X"; mobile threads "still a work-in-progress" (2020) | CONFIRMED | Same words, blog.tensorflow.org (2 Sep 2020), 00:09 | |
| 3.1 Iris 11.7 ± 0.5 mm; over 200 people; error 4.3% (sd 2.4%), 4.8% (sd 3.1%) with glasses; iPhone 11 depth sensor < 2% up to 2 m; EXIF focal length | CONFIRMED | All on research.google/blog/mediapipe-iris-..., 00:09 | The same page also says "less than 10% error" as its headline |
| 4.1 Hair model (2019): 81.0%, 5.7 ms iPhone XS, 19 ms Pixel 3; small 80.2%, 1.9 ms, 6 ms | CONFIRMED | Table in ar5iv 1907.06740, 00:09 | |
| 4.1 MediaPipe on Pixel 6: HairSegmenter 57.90 ms CPU, 52.14 ms GPU; multi-class 217.76 ms and 71.24 ms | CONFIRMED | Benchmark table, ai.google.dev/.../image_segmenter, 00:09 | |
| 4.2 Glasses removal (CVPR 2022): 438 scanned people, 21 artist-made glasses; fails on "extreme head pose or eyeglasses with colored lenses"; "cannot generalize well to real images" without a cross-domain step | CONFIRMED | Same words, ar5iv 2203.10474, 00:09 | |
| 7.1 FFHQ: 70,000 faces, eyeglasses covered, CC BY-NC-SA 4.0; Face Synthetics: 100,000 at 512 x 512, 70 points, non-commercial; MeGlass: MIT, pictures from MegaFace | CONFIRMED | github.com pages, 00:10 | |

Checked later, while checking docs/04 section 4b (00:16 to 00:18), all CONFIRMED: caniuse
shares (96.75, 97.14, 97.26, 86.74 + 3.25 partial); the MediaPipe model page (3.76 MB, Apache
2.0, Face Mesh V2 card 2.62% / 3.24% on 1,700 pictures, skin types 2.49% to 2.90%, "faces > 80°
rotated" out of scope); FLAME licence (non-commercial, forbids training commercial networks;
"FLAME 2023 Open" separate); 300-W and CelebA non-commercial; Fittingbox digitisation (2 photos,
under a minute, 3 weeks, 5.000 a month, €9 to €250); the lighting paper (70 people, 331 lights,
27.5 / 94.3 fps on a Pixel 4); the video glasses-removal preprint (27.68 FPS, Google authors);
Microsoft's synthetic-data table (3.09 / 4.86 synthetic, 3.37 / 5.77 real, 5.61 / 8.43 without
label adaptation, 48 hours on 150 M60 GPUs); MDN (shared memory headers; requestVideoFrameCallback
times); Cloudflare (R2 without egress fees, $0.015 per GB-month, $0.025 per GB container egress,
$20 and $200 plans); Android ("If this method isn't overridden, the permission is denied.").
These count as 12 more CONFIRMED rows for r4.

Checked at 00:20 to 00:21:

| Claim (r4 section) | Verdict | Evidence | Note |
|---|---|---|---|
| 1.1 Head-turn study (Sensors 2022): ONE person, 24 trials; mean errors at large angles MediaPipe 11.00 and 7.00 degrees, 3DDFA_V2 5.62 and 0.87 | CONFIRMED | "The participant was instructed..."; "In total, 24 trials were performed"; table values 5.62, 0.87, 11.00, 7.00. pmc.ncbi.nlm.nih.gov/articles/PMC9502716, 00:20 | The 30 / 35 / 58 degree limits were not read by me |
| 3.3 Fittingbox patent US10201273 (priority 2013): a credit card as gauge; "a centering error of about one centimeter"; "pixel errors represent several millimeters"; its method "guarantees a precision of 0.5 mm" | CONFIRMED | All quoted words on patents.google.com/patent/US10201273; priority date 2013-07-16 (00:20) | The 0.5 mm is the patent's own claim |
| 3.4 iPhone 14 Pro scan apps vs a clinical scanner: 1.46 to 1.66 mm; 15 people; tripod; Lego bricks for scale | CONFIRMED | "15 healthy volunteer participants"; "mounted on a tripod"; "a Lego brick was attached to the forehead"; "1.46 mm for EM3D, 1.66 mm for Polycam, and 1.61 mm for ScandyPro". mdpi.com/2077-0383/13/22/6678, 00:20 | |
| 5.3 Fittingbox patent US11494989: prescription lens drawn "according to the refraction ... and of a depth map" (priority 2018) | PARTLY RIGHT | Google Patents (00:20): "Priority date 2017-05-30"; filed 2018-05-30; assignee FITTINGBOX; the claim reads "according to the refraction of the ophthalmic lens or lenses and of a depth map of the scene" | Priority is 2017, not 2018 (2018 is the filing). The quote ends "of the scene", not "of the initial image" |
| 6.2 Thin-frame paper (Graphical Models 2024): parts "usually less than 5 mm"; "six different types" of frames, "nine different sizes"; only "fixed topology" | CONFIRMED | Same words, arxiv.org/html/2408.05402v1, 00:20 | RTX 2070 not seen in my grep |

Still not checked in r4: Clinical Optometry 2024 (3.2), ARKit and WebKit pages, Snap's
ray-tracing device list, and section 8.4 (privacy law).

### r3-pains-funding-posts.md

Read 2026-12-11, 00:05 (file finished 23:57). Most of r3's sections A, B and C were checked
through docs/04 above (same pages, opened by me). Section D (funding) checked here, 00:21 to 00:22.

| Claim | Verdict | Evidence | Note |
|---|---|---|---|
| Fielmann, 27 Nov 2018: capital increase for a 20% stake in Fittingbox, terms not disclosed; "technologically superior to all relevant alternatives" | CONFIRMED | "subscribed to a capital increase for a 20% equity ownership stake in FittingBox S.A."; "Press release from November 27, 2018"; "FittingBox provides a 3D Try-On solution that is technologically superior to all relevant alternatives". fielmann-group.com, 00:21 | |
| Ditto, 26 Apr 2012: $3 million led by August Capital | CONFIRMED | techcrunch.com, read 00:07 (see docs/04 section 5) | The $5 million (2014/2015) not checked |
| mirrAR, Nov 2023: Rs 13 crore ($1.75 million) led by Diaspark, with Indian Angel Network; clients Tanishq and Titan | CONFIRMED | "secured INR 13 Cr ($1.75 Mn) ... led by a New York-based IT company, Diaspark Inc."; "Indian Angel Network (IAN)"; "Tata-backed Tanishq and Titan". inc42.com, 00:21 | |
| PointAI, 30 Oct 2025: Rs 47 crore ($5.3 million) pre-Series A led by Yali Capital | CONFIRMED | "INR 47 Cr ($5.3 Mn) in its Pre-Series A funding round led by Yali Capital"; dated "30 Oct'25". inc42.com, 00:21 | |
| Doji, 15 May 2025: $14 million seed led by Thrive Capital | CONFIRMED | "a $14 million seed round led by Thrive Capital". techcrunch.com, 00:22 | Clothes, not eyewear |
| Zelig, Nov 2023: $15 million Series A at a $100 million valuation, "pre-revenue", led by Hilco Global | CONFIRMED | "$15 million in Series A funding that values the pre-revenue company at $100 million. Financial services firm Hilco Global led the funding round". techcrunch.com, 00:22 | Clothes, not eyewear |
| Perfect Corp listing: equity value $1,010,000,000; 2021 revenue $40.8 million (24.8 times); of 23,000,000 public shares only 1,348,797 stayed in (94.1% cashed out) | CONFIRMED | Filing: "the equity value of Perfect (being $1,010,000,000)"; "$40.8 million in 2021"; "1,348,797 Class A Ordinary Shares to Public Shareholders who did not exercise their rights to redeem"; "23,000,000". Read in r3's saved copy of the US filing (`work/pages/www.sec.gov/r3-sec-perfectcorp-f1-2022.txt`), 00:22 | My arithmetic agrees: 1,010 / 40.8 = 24.8; 1 − 1,348,797 / 23,000,000 = 94.1% |
| Walmart–Zeekit: Zeekit had raised "$16 million since 2014" | CONFIRMED | "has raised a total of $16 million since 2014". techcrunch.com, 00:05 | |

## Checks of scripts/rig/README.md (the test rig's own account of what works)

Read 2026-12-11, 00:23 (status line "00:21"). Checked by reading the files it names with two
scripts of my own, standard library only, read-only: `scripts/verifier-rig-check.py` (decodes the
frame-number code in every frame of the four `.y4m` videos straight from the raw picture bytes,
and counts the ground-truth rows) and `scripts/verifier-rig-shots.py` (a small PNG reader that
decodes the code in the stage-2 screenshots). Run 00:24 to 00:26.

| Claim | Verdict | Evidence | Note |
|---|---|---|---|
| Stage 1 works: four videos, 1,050 frames each, 640x480, 30 frames a second, 483,846,358 bytes | CONFIRMED | All four `.y4m` headers read "W640 H480 F30:1 ... C420jpeg"; each file is 483,846,358 bytes = header + exactly 1,050 whole frames, 0 bytes left over | |
| Every frame's code decodes to its own frame number (1,050 of 1,050 in each video) | CONFIRMED | My own decoder, top code strip, all 4 × 1,050 frames: 1,050 of 1,050 right in each video (also with a 2-pixel offset) | I read the top copy only, not the two side copies |
| Ground truth: one row per frame; at rest the eye mid-point at (320, 200) and eyes 70 px apart; motion turn ±45, nod ±25, tilt ±20 degrees; near/far eye distance 100 and 50 px | CONFIRMED | Each truth.csv: 1,050 rows, frames 0 to 1,049 in order; frame 0 eye mid (320.0, 200.0), eye distance 69.995 px; yaw −45 to 45, pitch −25 to 25, roll −20 to 20; "nearfar" segment eye distance 50.0 to 100.0 px | |
| samples: every 75th frame (14 per video); check pictures made | CONFIRMED | `samples/` holds 14 files in each video folder; `check/` holds 14 (15 in the front video) | |
| Stage 2 works: in the screenshots the frame number reads in both the delivered and the mirrored box; frames rose from 13 to 259 over 8.20 s (30.0 a second); shot 06 shows frame 150 | CONFIRMED | My PNG reader: shot_00 reads 13 (raw) and 13 (mirror); shot_06 reads 150 and 150; shot_11 reads 259 and 259. shots.json: shot_00 taken 634 to 890 ms, shot_11 8,834 to 9,060 ms, so (259 − 13) / 8.2 s = 30.0 a second. Chrome reported 640x480, 30 fps, "resizeMode": "none", "msToFirstFrame": 223 | I read 3 of the 12 screenshots, not all 12 |
| Stage 3 (Fittingbox) NOT done: stopped at the privacy consent screen | CONFIRMED | `results/rig/fittingbox/explore/04_consent_buttons.png` shows "You are about to use a privacy-friendly virtual try-on service provided by FITTINGBOX", "No facial recognition or identification", "No storage or sharing of your image", "I disagree" / "I agree" | The README says plainly that it does not know whether Fittingbox accepts the rendered head. That is honest. The same picture shows the frame "Pantos, Blink", which also confirms that docs/02 4.2 detail |
| Head scan licence: CC BY 3.0, copy beside the model; downloads recorded | CONFIRMED | `work/downloads/leeperrysmith/LeePerrySmith_License.txt` (369 bytes): "licensed under a Creative Commons Attribution 3.0 Unported License"; `work/downloads/RECORD.md` lists 5 files with sizes and URLs | |
| Before any download, C:, D: and E: were searched by name (207,894 folders, 104 s); three.js found on D: and used read-only; ffmpeg used from C: | PARTLY RIGHT | Log `logs/find-existing-20261210-234616.txt`: "seconds used: 104", "folders read: 207894"; 3 matches on D:. The files exist: `D:\personal project\NEXA-3\web\gl\vendor\three.module.min.js` (670,681 bytes), the ffmpeg.exe on C: (437,248 bytes) | On C: the search covered only C:\Users, C:\Program Files, C:\Program Files (x86) and C:\Python313 (the log's "roots"), not the whole drive. The README's "C:, D: and E:" is wider than what was searched |
| Scripts named in the README exist | CONFIRMED | check_video.py, check_screens.py, fake-camera-check.js, session.js, make-videos.js, stop-server.ps1 all present | I did not run them |

Not checked: the scan's point and triangle counts (9,279 / 17,684); the landmark accuracy
("about 5 to 15 px" by eye); the loop behaviour of Chrome's fake camera (the README itself says
not tested).

## Checks of docs/04-PAINS-AND-SOLUTION.md (sections 1, 2, 3, 5, and the facts in section 4)

Read 2026-12-11, about 00:05 (file last changed 00:05:49). Checked against the pages r3 cites,
opened again by me, 00:03 to 00:07. Section 4 is "what the product must do"; only its facts
about other companies were checked.

### Top of the file and section 1: shoppers

| Claim | Verdict | Evidence | Note |
|---|---|---|---|
| Trustpilot's robots.txt blocks reading | CONFIRMED | My own reader was refused the same way (23:42) | Reddit and Quora: not tried by me |
| A1: Zenni review 2025: "the virtual glasses are further down on my nose and look wider and bigger than the exact same glasses that are on my face" | CONFIRMED | Same words; review titled "Bring back photo try on because virtual doesn't work", 10/21/2025. apps.apple.com Zenni reviews, 00:03 | |
| A1: Zenni review 2023, small face: "they are so big on my face no matter what I do" | CONFIRMED | "nae nae 42": "My face and head are small. Every time I try on a pair of glasses they are so big on my face no matter what I do." Same page; Zenni replied 02/04/2023 | The page also shows 263K ratings; two complaints are not a rate (docs/04 says so) |
| A1: Clearly: without a typed pupil distance it "won't show an accurate representation of the size" | CONFIRMED | "Choosing 'Try without PD' will give you an idea of the style, but won't show an accurate representation of the size." clearly.ca/thelook/?p=24086, 00:03 | |
| A1: Fittingbox pulled its automatic size feature in July 2025 for performance problems | CONFIRMED | Changelog, version 10.10.4, 2025-23-07 (see docs/03 checks) | |
| A2: Eyebuydirect and Clearly built workarounds (record a video first) | CONFIRMED | Eyebuydirect: "If you can't see yourself clearly, you can also record a short video of yourself and try the glasses on the recorded video." (eyebuydirect.com/virtual-try-on, 00:04). Clearly: "take off your glasses, record yourself for 5 seconds" (00:03) | |
| A2: Fittingbox, Auglio and Perfect Corp offer glasses removal; Fittingbox's page lists failures: rimless frames, a turned face, poor light, old phones | CONFIRMED | Fittingbox: "especially rimless frames", "facing the camera", "Make sure the room is well lit", "What is the device's age ?" (00:00). Perfect Corp: release of 20 Oct 2026 | Auglio's removal not checked by me. Perfect Corp's release also states the pain in its own words: "If they take their glasses off, the screen turns blurry", which supports A2 more than "no first-hand post" suggests |
| A3: the picture does not look real (weak) | CANNOT BE CHECKED | A vendor's blog with unlinked quotes, plus the owner's screenshots | docs/04 already calls it weak |
| A5: one study of 44 people (Cureus 2023): better apps off by about 0.5 mm, a weaker one by 1.4 mm; one post: three tries | CONFIRMED | "in 44 subjects"; Eye Measure and Warby Parker "(0.511364 mm) compared to the PDCheck AR ... (1.375 mm)" (pmc.ncbi.nlm.nih.gov/articles/PMC10389117, 00:04). "It took me 3 tries to submit my pupillary distance picture" (Warby Parker app review, 00:03) | |
| A6: GlassesUSA review: frames fell off, arms bent too wide, a limit of two returns | NOT FOUND BY ME | The App Store page answered HTTP 429 (too many requests) at 00:03 | r3 read it at 23:41; I could not confirm |
| A7: Zenni removed photo try-on; she cannot choose for her fiancé unless "he's sitting right next to me" | CONFIRMED | "they took away the option to use photos of yourself to try on glasses virtually"; "unless he's sitting right next to me". Same Zenni page, 00:03 | |
| Vision Council, 121,288 US adults, 2022 to 2023: 85% of prescription glasses bought in person; online buyers recommend their seller more; half of online buyers say next purchase in person | CONFIRMED | "surveyed 121,288 U.S. adults between January 2022 and December 2023"; "85% of prescription eyeglasses are bought in person"; "those who bought glasses online are more likely to recommend their retailer"; "Half of those who bought glasses online said their next purchase would be in person." healio.com, 21 Mar 2024, read 00:04 | |

### Section 2: management

| Claim | Verdict | Evidence | Note |
|---|---|---|---|
| B6: BIPA gives $1,000 to $5,000 per violation | CONFIRMED | "$1,000 per negligent violation and $5,000 per intentional or reckless violation". quarles.com, 00:04 | |
| B6: "Four were dismissed from 2020 to 2023 because courts treated eyewear as health care" | PARTLY RIGHT | Biometric Update (Sep 2024, read 00:04): "Prior to Marino, all three decisions analyzing this issue had held that BIPA claims ... were barred": Vo v. VSP (25 Mar 2020), Svoboda v. Frames for America (8 Sep 2022), Warmack-Stillwell v. Dior (2023) | Three full dismissals in 2020 to 2023. A fourth only if Marino's trial-court ruling is counted, and that dismissed only the prescription-eyewear claims. Louis Vuitton's case was not dismissed. r3's own table also shows three |
| B6: an Illinois appeals court (2024) and the Seventh Circuit (Clements v. Gunnar, July 2026) said frame try-on is "aesthetic, not medical" | CONFIRMED | Marino v. Gunnar, "2024 IL App (1st) 231826 (September 2024)"; Clements: "decided July 10, 2026"; "Judge Easterbrook characterized Gunnar's virtual try-on tool as 'aesthetic, not medical'". quarles.com, 00:04 | The "aesthetic, not medical" words are the Seventh Circuit's, not the Illinois court's |
| B6: Louis Vuitton was not let off although Fittingbox ran its try-on | CONFIRMED | "Louis Vuitton argued that the third-party operator of the virtual try-on tool, FittingBox ... collects and processes consumers' facial geometry – not Louis Vuitton. The court disagreed". afslaw.com, 00:04 | |
| B6: a class of over 100,000 Amazon try-on users upheld, December 2025 | CONFIRMED | "Svoboda, et al. v. Amazon.com Inc. ... (7th Cir. Dec. 17, 2025) ... affirmed an order granting class certification"; "The class in Svoboda contained over one hundred thousand individuals". blogs.duanemorris.com, 00:04 | Amazon's tool covered makeup and eyewear |
| B7: Ditto bought by 1-800 Contacts (2021), then Fittingbox (2023); Fittingbox part-owned by Fielmann (2018), JINS (2021) and 1-800 Contacts' parent | CONFIRMED | Releases of 7 Oct 2021 and 18 Oct 2023 (see docs/02 checks): "Luna's parent company, CNT Holdings, will become a shareholder"; "The Fielmann Group and JINS have been investors and Board Members of Fittingbox since 2018 and 2021" | "The co-founders will remain the largest shareholders" (same release), so the chains are minority owners |
| B7: Walmart stopped Zeekit's service to other retailers | CONFIRMED | "Walmart will not continue to operate Zeekit's existing business. Zeekit will work with their current customers on a transition plan." techcrunch.com, 13 May 2021, read 00:05 | Zeekit is clothes, not eyewear |
| B7: Snap closed its retail try-on business in 2023 | CONFIRMED | "We have made the difficult decision to wind down our AR Enterprise business"; dated 27 September 2023; "approximately 170 team members". newsroom.snap.com, 00:05 | "Six months after launch" (r3) is not in the memo; not checked |
| B3: LessLens "$39 each" per new frame, "$9" per extra colour; Auglio: models "remain Auglio property"; access "does not necessarily mean you possess its underlying 3D models" | CONFIRMED | "More new frames: $39 each"; "Each additional color: $9" (apps.shopify.com/lesslens-virtual-try-on, 00:05). Auglio quotes word for word (auglio.com/en/news/article/112-..., 00:05) | |
| B4: Fittingbox: "We do not offer personalized support for VTO integration on mobile apps (iOS or Android)" | CONFIRMED | See docs/03 checks (23:59) | |
| B5: slow or failing on old and cheap phones: Fittingbox help pages; a Lenskart app review "3D try doesn't work on many phones" | PARTLY RIGHT | Fittingbox's pages: confirmed (docs/03 checks) | The Lenskart quote could not be opened by me (MouthShut gave an empty page and HTTP 403; see docs/02 checks). B5 then rests on vendor pages alone, with no shopper post checked |
| B1: no company filing gives a return rate; a peer-reviewed study of Warby Parker (2018): physical try-on cut returns | CONFIRMED | "Management Science, Vol. 64, No. 4, April 2018"; showrooms "improve overall operational efficiency by increasing conversion in a sampling channel and by decreasing returns". mackinstitute.wharton.upenn.edu, 00:05 | "No filing gives a rate" is a not-found; I did not search filings |
| B2: Warby Parker: customers who see glasses on their face "are more likely to convert", no number | CONFIRMED | "We find that if e-commerce, customers see a pair of glasses on their face, they are more likely to convert." allmind.ai, WRBY Q3 2023 call, 00:05 | |
| B2: Fielmann: sunglasses conversion "2x to 3x", on Fittingbox's own page | CONFIRMED | "the conversion of sunglasses purchases goes up to 2x to 3x more than without VTO" (fittingbox.com/en/resources/case-studies, 00:05) | |
| B2: "All compare users with non-users; no controlled test found" | PARTLY RIGHT | Fittingbox's Fielmann case page (00:06): "Fielmann made an A/B testing to measure the ROI of virtual try-on"; "That is what Fielmann did by testing 5 Million visited pages!"; result "up to 3x more than without VTO, depending on the countries" and users "twice more likely to book an appointment in one of our shops". Fittingbox's FAQ also points to "the A|B test conducted by Fielmann" | A controlled test is claimed. It is reported only by the vendor, and its method sits in a download I did not open. So: "one vendor-reported A/B test (Fielmann), method not public", not "none found". The same point weakens section 4's "Not found by me" for built-in tests and section 5's last bullet |

### Section 3: store managers and staff

| Claim | Verdict | Evidence | Note |
|---|---|---|---|
| C1: Vision Council, 206 US practices, first half of 2025: "72% ... persistent hiring challenges"; retention improved 8 points | CONFIRMED | "All 206 respondents"; "72% of respondents noted persistent hiring challenges throughout H1 2025"; "Staff retention actually improved by 8 percentage points compared to 2024." glance.eyesoneyecare.com, 27 Aug 2025, read 00:04 | |
| C1: Warby Parker lists hiring opticians as a business risk | CONFIRMED | "Failure to recruit and retain optometrists, opticians, and other vision care professionals for our retail stores could materially adversely affect our business". Read in the researcher's saved copy of the 2023 annual report, `work/pages/www.sec.gov/r3-sec-wrby-10k-2023.txt`, 00:07 | Not fetched by me (sec.gov) |
| C1: India: 42,000 eye-care professionals against a need of over 1.25 lakh (press) | CONFIRMED | "According to PubMed Central, India currently has only 42,000 primary eye care professionals, while the estimated requirement exceeds 1.25 lakh." hrkatha.com, 19 May 2025, read 00:04 | Press citing a paper; the paper not opened |
| C2: UK regulator's 2025 survey, 3,798 replies: 48% say sight-test time not enough for safe care; 33% feel pressure to sell glasses that earn more | CONFIRMED | "received a total of 3,798 responses"; "48 per cent of optometrist respondents ... insufficient to provide safe patient care"; "33 per cent said they felt under pressure to sell certain types of glasses or contact lenses that will earn more money for the business." optical.org, 00:04 | "Sometimes or frequently during the last 12 months", per the page |
| C3: Warby Parker built a tool to automate measurements that "previously required time consuming manual processes" | CONFIRMED | Same words, WRBY Q3 2023 call (allmind.ai, 00:05) | |
| C4: a practice owner: 1,600 frames, cash "tied up"; GlassesUSA: "~20,000 SKUs; stores can't"; ZEISS in-store try-on uses a nine-camera device | CONFIRMED | "roughly 1,600 frames"; "cash is tied up" (independentstrong.reviewob.com, 6 May 2026, read 00:06). "virtual try-on for SKUs not physically in store (we have ~20,000 SKUs; stores can't)" (noibu.com, 00:06). "uses nine cameras"; "no longer any need to keep the entire assortment physically in the store" (zeiss.com, 4 Feb 2022, read 00:06) | The second practice owner (Vision Monday, Houston) not checked by me |
| C5: hygiene, Covid-era guidance only | not checked | | |
| C6: Fittingbox's marketing head (2017): in-store results "hard to measure" because they depend on staff | CONFIRMED | "this is hard to measure when this technology is used in practice because it is reliant on the staff at the practice to utilise the tool". aop.org.uk, 29 Dec 2017, read 00:06 | Same article: "increases customer conversion rate from 40% to 60%", citing only "Research tells us" |

### Section 4: facts about other companies in the "Already done by someone?" column (spot checks)

| Claim | Verdict | Evidence | Note |
|---|---|---|---|
| Fittingbox's default size comes from an average pupil distance (its own offer page) | CONFIRMED | "You can choose to base the Size Guarantee on 3 options: General Pupillary Distance average statistics (default option)." fittingbox.com/en/glasses-virtual-try-on/luna-virtual-try-on, 00:07 | It is on the Luna try-on page, not the offer page. The same page: "Recorded mode coming soon" |
| Auglio claims ±1.5 mm in 91% of cases | CONFIRMED (as Auglio's claim) | "Our PD measurement achieves an accuracy of ±1.5 mm in 91% of cases." auglio.com/en/products/auto-pd-measurement, 00:07 | The same page's FAQ says "within ±1-2 mm of the actual value". Vendor claim, no study |
| Fittingbox makes 88,000 new frames a year | CONFIRMED (as Fittingbox's claim) | "Its annual production of 3D digitized frames has also grown strongly, reaching 88,000 pairs today, compared with fewer than 10,000 ten years ago." fittingbox.com (29 June 2026), read 23:54 | |
| LessLens $39 per frame | CONFIRMED | See B3 | "$35" for Auglio not checked |

### Section 4b: the proposed design (12 rows), checked number by number

Read 2026-12-11, 00:17 (file changed 00:15:43). Each number checked on the page r4 (or r1, r2,
r3) cites, opened by me 00:09 to 00:18. The verdict is on the facts; the last column says where
the row leans on the evidence harder than the evidence allows.

| Row | Facts used | Verdict | Evidence | Where it overstates |
|---|---|---|---|---|
| 1 | MediaPipe model 3.76 MB, Apache 2.0, runs in a browser; Lenskart's site loads it; Cloudflare R2 charges no egress; a billion downloads of 3.76 MB is about 3.76 million GB; Fittingbox asks for 4 Mbps | CONFIRMED | "face_landmarker.task, 3.76 MB (3,758,596 B)", "License: apache-2.0" (huggingface.co/litert-community/MediaPipe-FaceLandmarker, 00:17); "Object storage without egress fees", "$0.015 / GB-month" (cloudflare.com/plans, 00:18); 3.76 MB × 1,000,000,000 = 3,760,000 GB (my arithmetic agrees); 4 Mbps (Fittingbox, 23:59) | 3.76 MB is the face model only. The web runtime and each 3D frame come on top; their sizes were not found (r4 says so). The "$94,000" in r4 uses Cloudflare's container egress price only as a reference |
| 2 | WebAssembly SIMD 96.75%, WebGL 2 97.26% of browser use; WebGPU on Android only from Android 12 with Qualcomm or ARM graphics; several cores need special headers | CONFIRMED | caniuse data files: "usage_perc_y":96.75 (wasm-simd), 97.26 (webgl2); also 97.14 (wasm-threads) and 86.74 + 3.25 partial (webgpu) (raw.githubusercontent.com, 00:16). Chrome 121 post (00:09). MDN: "your document must be in a secure context and cross-origin isolated" (00:18) | The evidence covers browsers only. Nothing here shows that one engine can also run natively in Android and iOS apps; that is still a plan |
| 3 | Face points in 2.5 ms on an iPhone XS and 7.4 ms on a Pixel 3 | CONFIRMED | Face Mesh paper table, "based on the TensorFlow Lite GPU framework" (ar5iv 1907.06724, 00:09) | These are 2019 flagship phones, inside an app, on the phone's graphics chip, for the older 468-point model. They show the model is light; they are not evidence for a browser on a cheap phone (the row's own risk column says none was found) |
| 4 | In-app browsers block the camera (Fittingbox); Android denies it unless the host app allows | CONFIRMED | Fittingbox requirements page (23:59); Android: "If this method isn't overridden, the permission is denied." (developer.android.com WebChromeClient, 00:18) | |
| 5 | Iris 11.7 ± 0.5 mm; 4.3% error on over 200 people (4.8% with glasses); best iPhone apps 0.51 mm in a 44-person study | CONFIRMED | Google's iris blog (00:09); Cureus 2023 (00:04) | The 4.3% is the error in camera-to-face distance, measured with the phone's known focal length ("obtained using camera capture APIs or directly from the EXIF metadata"). Turning it into "about 2.6 mm on the pupil distance" is arithmetic, not a measurement. In a browser without the focal length, the error is unknown (the row says so). The 0.51 mm apps are iPhone apps used still; they are not evidence for the iris-only web method |
| 6 | Snap uses an invisible head shape; Google's hair mask 52 to 58 ms on a Pixel 6, more than one frame's 33 ms | CONFIRMED | "Mask head sides: Adds a 3D mask that will improve the occlusion of the glasses especially with hair and ears" (Snap 4.55.1 template, 00:12); HairSegmenter 57.90 ms CPU, 52.14 ms GPU (00:09); 1000 ms / 30 = 33 ms | |
| 7 | Light from the face in 10.6 ms on a Pixel 4's graphics chip; soft shadows in Fittingbox's patent | CONFIRMED | "CPU: 27.5 fps, GPU: 94.3 fps on a Google Pixel 4 smartphone" (arxiv 2008.02396, 00:17); 1000 / 94.3 = 10.6 ms. "To render soft shadow in real-time we use the Variance Soft Shadow Mapping algorithm" (patent US10042188B2, 23:49) | Google's light model was trained with a 331-light "light stage" on 70 people and is not offered for use (r4 found no release). It shows the job can be fast, not that we can have it |
| 8 | Eyebuydirect and Clearly use a recorded video; Zenni says "while wearing your current glasses"; a 2026 Google-authored preprint removes glasses from video at 27.68 frames a second | CONFIRMED | Eyebuydirect, Clearly (00:03 to 00:04); Zenni help page (00:12); "maintaining inference speed of 27.68 FPS", authors with "Affiliation: Google" (arxiv.org/html/2608.20212, 00:17) | The 27.68 was measured on an FFHQ test set (12,163 images), hardware not named (r4); not evidence for a phone |
| 9 | Microsoft: a model trained only on synthetic faces beat real data on 300-W (3.09 against 3.37); FLAME 2023 Open and GNM allow company use; 300-W, CelebA, FFHQ and Microsoft's set forbid it; 150 graphics cards for 48 hours | PARTLY RIGHT | Table: "Ours (real) 3.37 5.77"; "Ours (synthetic) 3.09 4.86"; "No label adaptation (synth.) 5.61 8.43"; "It took 48 hours to render using 150 NVIDIA M60 GPUs" (ar5iv 2109.15102, 00:17). FLAME: "The following license applies ONLY to the FLAME 2023 Open model" (00:17). 300-W: "Commercial use (i.e., use in training commercial algorithms) is not allowed"; CelebA: "non-commercial research purposes only" (00:17) | "Trained only on synthetic faces" is too strong. The 3.09 needs "label adaptation", a small extra network that maps the synthetic points to the human-drawn style of the real dataset. Without it the synthetic model scored 5.61 and 8.43, worse than real data |
| 10 | Fittingbox makes a 3D frame from 2 photos in under a minute and charges €9 to €250 per frame; rivals $35 to $39; Fittingbox says photos cannot ensure thin, rimless or sports frames | CONFIRMED | "less 1 minute to get the frame ready"; "Price of digitization can vary from €9 to €250 per frame depending on the level of quality" (fittingbox.com/en/digital-frames/3d-digitization, 00:17); "We cannot ensure quality rendering for thin-framed or rimless glasses, sports-style frames, or images with strong reflections or shadows" (3d-from-photo page, 00:17) | €9 to €250 spans all three quality levels; the page does not give the two-photo price alone. "From two photos for most frames" assumes most of a catalogue is not thin, rimless or sporty: not shown |
| 11 | The browser gives per-frame capture and display times, so delay can be measured | CONFIRMED | MDN, requestVideoFrameCallback: "expectedDisplayTime ... the time when the browser expects the frame to be visible"; "captureTime ... the time when the frame was captured. This applies to video frames coming from a local or remote source" (00:18) | MDN lists captureTime under "Additional metadata properties may be available ... in WebRTC applications". Whether Chrome gives it for a local camera must be tested. The camera's own delay before capture and the screen's after display are outside it (r4 says so) |
| 12 | Ditto bought by a seller; Fittingbox part-owned by chains; one vendor-reported A/B test | CONFIRMED | See docs/04 section 2 checks (B2, B7) | |
| "What is new" | MediaPipe is free and Lenskart already uses it; Fittingbox, Perfect Corp and Snap do parts of rows 5 to 8 | CONFIRMED | Apache 2.0 (above); Lenskart's code (above); Fittingbox, Perfect Corp, Snap pages (above) | |

New bullets in section 5:

| Claim | Verdict | Evidence | Note |
|---|---|---|---|
| Face tracking is free (MediaPipe, Apache 2.0) and Lenskart's website runs on it | CONFIRMED | As row 1 and the Lenskart code check | "Runs on it" is read from the page code, not from Lenskart |
| True size from an ordinary camera: about 4.3% distance error, roughly 2.6 mm on the pupil distance; Fittingbox pulled its automatic size in 2025 | CONFIRMED | As row 5; Fittingbox changelog 10.10.4 | The 2.6 mm is arithmetic, as row 5 says |
| Live removal of worn glasses has no published method running on a cheap phone | CANNOT BE CHECKED | A not-found | |
| Microsoft's synthetic route took 150 graphics cards for 48 hours | CONFIRMED | As row 9 | |

### Section 5: against the whole product

| Claim | Verdict | Evidence | Note |
|---|---|---|---|
| 85% bought in a store; online buyers satisfied on average | CONFIRMED | Healio (see section 1) | |
| Snap's memo: web try-on "both technically complex and less-engaging"; generative AI "made it harder for us to differentiate" | CONFIRMED | "web-based augmented reality which is both technically complex and less-engaging for our customers"; "the advent of generative AI has made it eas[ier] ..." newsroom.snap.com, 00:05 | The "harder for us to differentiate" ending is cut off in my text copy; its first half matches |
| Ditto venture rounds: $3 million and $5 million | PARTLY RIGHT (one of two checked) | "$3 million in funding from a group of investors led by August Capital". techcrunch.com, 26 Apr 2012, read 00:07 | The $5 million round (2014/2015) not checked by me. Note: in 2012 Ditto "lets users upload videos of themselves", and it was also selling glasses itself |
| No 2024 to 2026 venture round for an eyewear-only try-on company found | CANNOT BE CHECKED | A not-found | I could not test it: my web-search allowance ran out at 00:06 |
| Fittingbox: 195,000+ frames, 4,000+ clients (its claim), chains as part-owners | CONFIRMED | See docs/02 checks | |
| B2: nobody has proven that try-on raises sales | PARTLY RIGHT | See B2 above: a Fielmann A/B test is claimed by Fittingbox | Still not independent, and its method is not public |

## What I did not check, and why

Written 2026-12-11, 00:28.

Pages that refused or could not be opened (no other route was tried on the same site):

| Site | What happened | What stays unchecked |
|---|---|---|
| blog.lenskart.com | HTTP 403 (bot check) | Lenskart's "Frame size within seconds" statement; the blog title calling Ramneek Khurana co-founder |
| mouthshut.com | empty page; Chrome timed out; WebFetch 403 | "3D try doesn't work on many phones" (used in docs/02 3.2 and docs/04 B5) |
| trustpilot.com | robots.txt forbids | Trustpilot complaints (docs/02 3.2) |
| appgrooves.com | the name does not resolve | AppGrooves reviews (docs/02 3.2) |
| apps.apple.com (GlassesUSA reviews) | HTTP 429, too many requests | docs/04 A6 |
| bseindia.com | HTTP 403 | "engineering talent is the biggest concern" (docs/02 3.6) |
| en.wikipedia.org | HTTP 429 | (Ditto's history was checked on the press releases instead) |
| patents.justia.com, campaignme.com, businesswire.com, sciencedirect.com | HTTP 403 | Checked elsewhere where possible (Google Patents, TechCrunch); Perfect Corp's 2021 and 2023 "three pictures" releases and the two ScienceDirect papers stay unchecked |
| x.com, lenskart.sg, perfectcorp.com, upraised.co, bamigos.com, cartoonmango.com | SSL/TLS error from this PC with both readers | The Vision Hack tracks list; the Singapore "ditto" page; Perfect Corp's own pages; two BLOG guides; Cartoon Mango's prices. r2 saw the same error on other sites; it looks like a filter on this network |

Other limits:

- **My web-search allowance ran out at 00:06.** After that I could only open pages whose address
  I already had. So I could not test "not found" claims by searching (for example "no 2024 to
  2026 venture round for an eyewear-only try-on company").
- **"Not found" claims** (no Indian spectacles-only company, no controlled test, no published
  cheap-phone speed, and others) cannot be confirmed by anyone; I marked them CANNOT BE CHECKED.
- **Owner's words and screenshots**: I checked the screenshots for the facts they show. What the
  owner said cannot be checked.
- **Research files r1 and r2 in full**: I checked every r1 and r2 claim that was carried into
  docs/03 and docs/04, plus 12 more spot checks. The rest of r1 (60 KB) and r2 (66 KB) was not
  checked line by line.
- **r4**: not checked: Clinical Optometry 2024 (3.2), the ARKit and WebKit pages, Snap's
  ray-tracing device list, section 8.4 (privacy law), section 9.2 stage times.
- **docs/01** was read only for background, as asked. Its company facts that also appear in
  docs/02 were checked there.
- **Changes after my reads**: docs/02 (changed 00:17), docs/03 (00:14) and docs/04 (00:20) were
  changed by the researcher after my checks, to apply my corrections. I re-read the corrected
  lines in docs/02 (3.2, 3.4, 5, 7, 9) and docs/04 (B2, B6, 4b row 9): they now say what my
  checks found. Anything else added after my read times is not checked.
- **Rig**: I decoded the frame code in all 4,200 video frames and in 3 of 12 screenshots. I did
  not check the head scan's point counts or the landmark accuracy.

Files I made: this report; `scripts/verifier-rig-check.py` and `scripts/verifier-rig-shots.py`
(read-only checkers); page copies named `check-*` in `work/pages/` (every request is in
`logs/fetch-log.csv`). Copies that came back refused or empty were deleted at 00:27 so they are
not mistaken for pages read; the log keeps each request.
