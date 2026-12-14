# Pains, and how the product will solve them

Started 2026-12-10, 23:50. Pains written 2026-12-11, 00:05, from
`docs/research/r3-pains-funding-posts.md` (finished 23:57). Section 4 says what the
product must do; section 4b (00:20) says how, as a plan from
`docs/research/r4-how-to-build-technical-options.md` (finished 00:13). Nothing in 4b is
built or tested; the hands-on tests decide each line.

Every pain below points to its entry in the r3 file (A1, B6 and so on), where the quotes,
links and dates are. Labels as in `docs/03`. The checker agent checks this file
(`docs/05-CLAIM-CHECK.md`).

## What the owner asked for

> claude you need to tell the solution also what user actually pain is there what comapnay
> management pain is there , what store amanger pain is there and how this application is
> going to solve

## The biggest gaps in the evidence (read this first)

- No shopper post from Reddit, Trustpilot or Quora was read: their robots.txt files block
  reading. LinkedIn and X need a login. The only first-hand shopper posts are App Store
  reviews (Zenni, Warby Parker, GlassesUSA).
- No post by a store manager or optician was found. Store pains come from staff surveys,
  trade press and company pages.
- Not found: how often any shopper pain happens; a published return rate for glasses bought
  online; an independent controlled test of eyewear try-on on sales or returns (one
  vendor-reported A/B test exists: Fittingbox for Fielmann, see B2); measured speed of any
  eyewear try-on on a cheap phone.

## 1. Shoppers

| Pain | Evidence | Strength | Do existing products solve it? |
|---|---|---|---|
| A1. The virtual frame looks the wrong size or sits wrong | Zenni app reviews: "the virtual glasses are further down on my nose and look wider and bigger than the exact same glasses that are on my face" (2025); a small-faced shopper: "they are so big on my face no matter what I do" (2023). Clearly's own help page: without a typed pupil distance it "won't show an accurate representation of the size" | Few posts, but specific, plus a retailer's own admission | Partly. True size needs a measured or typed pupil distance. Fittingbox pulled its automatic size feature in July 2025 for performance problems (`docs/03`) |
| A2. A glasses wearer must take them off, and then cannot see the screen | No first-hand post found. Two retailers (Eyebuydirect, Clearly) and three vendors (Fittingbox, Auglio, Perfect Corp) built workarounds: record a video first, or erase the shopper's glasses digitally | Indirect but strong: sellers do not build workarounds for problems nobody has | Partly. Fittingbox's own help page lists where its glasses removal fails: rimless frames, a turned face, poor light, old phones |
| A3. The picture does not look real, so it is not trusted | One vendor's blog (quotes without links) and the owner's own tests (no shadow, light does not match the room) | Weak | Partly. Fittingbox's patent covers light, lenses and shadow; its shadows are a paid option |
| A5. Pupil distance measured at home is wrong | One study of 44 people (Cureus 2023): the better phone apps are off by about 0.5 mm, a weaker one by 1.4 mm. One post: three tries to submit | Small study | Largely, by the better apps |
| A6. Weight, pressure and fit on the ears cannot be shown | One GlassesUSA review: frames that fell off, arms bent too wide, a limit of two returns (the checker could not re-open it: the App Store answered "too many requests") | One post | No; no screen can show this |
| A7. A live-only try-on stops people choosing for someone else | One Zenni review: photo try-on was removed, so she cannot choose glasses for her fiancé unless "he's sitting right next to me" | One post | Made worse by live-only products |
| A9. Fear of having the face scanned | Not found by me as a shopper complaint | None | n/a |

Against the shoppers' pain as a whole (STUDY, Vision Council, 121,288 US adults, 2022 to
2023): 85% of prescription glasses are still bought in person; online buyers recommend their
seller more than in-store buyers do; and half of online buyers say their next purchase will
be in person. So online buyers are not unhappy on average, and most people still buy in a
store.

## 2. Management of eyewear companies

| Pain | Evidence | Strength | Do existing products solve it? |
|---|---|---|---|
| B6. Face-scan privacy lawsuits in the USA (Illinois law, BIPA: $1,000 to $5,000 per violation) | Seven eyewear-related cases. Three were dismissed outright from 2020 to 2023 (Vo 2020, Svoboda v. Frames for America 2022, Dior 2023) because courts treated eyewear as health care (corrected after the checker: this said four). Then an Illinois appeals court (2024) held the health-care exemption does not cover non-prescription eyewear try-on, and the US Seventh Circuit (Clements v. Gunnar, July 2026) called frame try-on "aesthetic, not medical". Louis Vuitton was not let off although Fittingbox ran its try-on. A class of over 100,000 Amazon try-on users was upheld (December 2025) | Strong: court decisions reported by several law firms | Partly: consent screens. The legal risk rose in 2024 and 2026 |
| B7. The try-on vendor gets bought by a competitor, or closes | Ditto (used by Lenskart and Zenni) was bought by 1-800 Contacts, itself a glasses seller, in 2021, then by Fittingbox in 2023. Fittingbox is part-owned by the eyewear chains Fielmann (since 2018) and JINS (since 2021) and by 1-800 Contacts' parent. Walmart stopped Zeekit's service to other retailers; Snap closed its retail try-on business in 2023 | Strong: the companies' own releases | No |
| B3. Paying per 3D frame and per colour, and not owning the 3D models | LessLens on Shopify: "$39 each" per new frame, "$9" per extra colour. Auglio: models it makes "remain Auglio property"; access to a try-on "does not necessarily mean you possess its underlying 3D models" | Two vendors' own terms | No: this is how vendors work |
| B4. Putting try-on into the seller's own phone app is left to the seller | Fittingbox: "We do not offer personalized support for VTO integration on mobile apps (iOS or Android)" | Vendor's own page | No |
| B5. Slow or failing on old and cheap phones | Fittingbox's help pages (old devices, low battery, loading time). A Lenskart app review, "3D try doesn't work on many phones", is NOT VERIFIED: the checker could not open it (MouthShut) | Vendor pages only; no measured number from anyone | Partly |
| B1. Returns from wrong fit or style | No company filing gives a return rate. A peer-reviewed study of Warby Parker (2018): letting customers try frames physically cut returns | One strong study; no rate | Partly |
| B2. Nobody has independently proven that try-on raises sales | Warby Parker: customers who see glasses on their face "are more likely to convert", no number. One vendor-reported A/B test (found by the checker; this line said none): Fittingbox's Fielmann case page says "Fielmann made an A/B testing ... testing 5 Million visited pages", sunglasses conversion "up to 3x", users "twice more likely to book an appointment". Its method is in a download, not read. The other figures compare users with non-users | One vendor-reported test; no independent one found | n/a |

## 3. Store managers and staff

| Pain | Evidence | Strength | Does try-on help today? |
|---|---|---|---|
| C1. Not enough trained opticians and optometrists | Vision Council, 206 US practices, first half of 2025: "72% ... persistent hiring challenges" (staff retention improved 8 points). Warby Parker lists hiring opticians as a business risk. India (press): 42,000 eye-care professionals against a need of over 1.25 lakh | Strong for the USA; press only for India | Not directly |
| C2. Not enough time per patient; pressure to sell | UK regulator's 2025 survey, 3,798 replies: 48% of optometrists say the time for a sight test is not enough for safe care; 33% feel pressure to sell glasses that earn the business more | Strong, UK only | No |
| C3. Taking measurements by hand is slow | Warby Parker built a tool for its opticians to automate measurements that "previously required time consuming manual processes" | One company statement | Partly: digital measuring tools exist |
| C4. Too little space and stock: the frame or colour is not in the store | Two practice owners (one: 1,600 frames, cash "tied up"); GlassesUSA's product chief: "~20,000 SKUs; stores can't"; ZEISS sells in-store try-on so the whole range need not be kept | Medium; no figure for lost sales | Partly: in-store virtual catalogues (ZEISS's uses a nine-camera device: hardware) |
| C5. Hygiene of frames tried by many people | Covid-era guidance only (2020 to 2021) | Weak today | n/a |
| C6. In-store try-on mirrors: effect not measured | Fittingbox's own marketing head (2017): in-store results are "hard to measure" because they depend on staff using the tool | Vendor's own admission | n/a |

## 4. What the product must do, pain by pain

JUDGEMENT. This says what, not how; the how comes from `r4` and the hands-on tests. Each
line will be checked against what existing products already do before it is called new.

| Pain | What the product must do | Already done by someone? (to check) |
|---|---|---|
| A1, A5 | Show the true size on the face without the shopper typing a pupil distance, on an ordinary camera | Fittingbox's default size comes from an average pupil distance, not the shopper's face (its own page for Luna's former clients, r1); its automatic size was pulled in 2025. Zenni needs a card on the forehead. Auglio claims ±1.5 mm in 91% of cases. Topology needs Face ID |
| A2 | Work for people who wear glasses: remove their glasses reliably (rimless frames, thick frames, tinted lenses, glare, turned faces), or let them try without taking them off | Fittingbox, Auglio, Perfect Corp and Snap offer removal. Specsavers chose Fittingbox for its removal after a side-by-side test (r2). Zenni's help page: its try-on can be used "while wearing your current glasses". Faults admitted by the makers: Fittingbox (rimless, turned face, light, old phones); Perfect Corp's old method (outline of the old frame, smudged skin, thick frames, tinted lenses, glare); Snap skips tinted glasses. Lenskart, Owndays, EyeBuyDirect: take them off |
| A3 | Look like a photo: lenses, the room's light, a shadow on the face, the arm behind the ear and hair | Fittingbox partly, as paid options: shadows ("Premium Experience") and better arm placement when the head moves ("Premium Positioning") |
| A7 | Live, photo and recorded video, and try-on for someone else | Fittingbox has live and photo; Zenni dropped photo |
| B6 | Keep the face on the device: no face data leaves the phone or computer | Claimed by Warby Parker ("We do not store this data") and Fittingbox ("anonymity"); not checked |
| B5 and the owner's "any PC" | Run on cheap phones and old computers, keep tracking at large head turns, and publish measured speed and delay | Published: head turn to the side 60 degrees (Perfect Corp; DeepAR's glasses try-on), 80 (Banuba's general face tracking); 25 to 60 frames a second (Banuba by device tier; DeepAR on mid-range and high-end phones only). Nobody publishes delay (r2). True size works only with Face ID at Snap; on Android and web it stretches the frame |
| B4 | Native kits for Android and iOS phone apps, plus web | Fittingbox: web, an iOS kit, WebView for apps |
| B3, B7 | The seller owns its 3D frame models; making a model is cheap and fast; the vendor is not owned by a competing seller | Rivals make frames from one or two photos at $35 to $39 each (Auglio, LessLens); GlassOn charges "+1$" for each adjustment by a human designer (one shop's review: a 3-day wait); Auglio keeps ownership; Fittingbox makes 88,000 new frames a year and is part-owned by chains |
| B2 | Built-in controlled tests (half the shoppers with try-on, half without) so a seller can prove the effect | Not found by me |
| C1, C3, C4 | In the store: the shopper narrows frames alone, sees frames not in stock, and gets measured, so a scarce optician spends fewer minutes per customer | ZEISS (with a hardware device), Fittingbox in-store, Frames Data's gallery |
| The owner's "a billion users" | Work done on the user's device, so servers only send files and do not grow with every user | to be checked in `r4` |

## 4b. How: the proposed design (written 2026-12-11, 00:20)

JUDGEMENT: a plan, not a result. Nothing here is built or tested. The evidence for each
choice is in `docs/research/r4-how-to-build-technical-options.md` (r4); every number is
someone else's, measured on their device, and the checker is still checking r4's numbers.
Each line names the test that will prove or kill it on our own test setup.

| # | Design choice | Answers | Evidence it can work (r4 unless named) | Risk, and the test that decides |
|---|---|---|---|---|
| 1 | Everything per frame runs on the shopper's own device: phone, computer or store tablet. Servers only send files (the program, the 3D frames) from a content network | "A billion users"; B6 privacy; low delay | Google's MediaPipe face tracker is 3.76 MB, Apache 2.0 (company use allowed), runs in a browser; Lenskart's website already loads it (r2). Cloudflare R2 storage charges no fee for data sent out; one billion downloads of a 3.76 MB model is about 3.76 million GB (r4's arithmetic). The 3.76 MB is the face model only: the program around it and the 3D frames come on top (checker) | The first wait on a slow network: Fittingbox asks for 4 Mbps. Test: download size and time to the first frame with glasses, on a throttled network |
| 2 | One engine for the web and for native Android and iOS kits, so a seller's phone app gets it natively, not in a wrapped web page | B4; Fittingbox gives web, an iOS kit, and no personal support for apps | WebAssembly with SIMD reaches 96.75% of browser use and WebGL 2 97.26% (caniuse data). This evidence is about browsers only: nothing yet shows one engine running natively inside phone apps (checker) | Google turns on WebGPU on Android only from Android 12 with Qualcomm or ARM graphics, so WebGPU cannot be the base. Using several processor cores in a browser needs special headers on the seller's site. Test: frame rate with one core and with several |
| 3 | A speed ladder: measure the device in the first second, then choose the tracking size and the effects; on a weak device, drop effects before dropping frames; never fail outright | B5; "any PC"; Fittingbox's old-device and battery failures | Google's paper: face points in 2.5 ms on an iPhone XS and 7.4 ms on a Pixel 3. These were 2019 flagship phones, inside an app, on the graphics chip, with the older 468-point model: not a browser and not a cheap phone (checker). The 2026 review reports one try-on at 8.6 frames a second on a 1.2 GHz Android phone with 1 GB memory (`docs/02` section 9) | No published speed for a cheap Android phone in a browser. Test: our setup with Chrome slowed 4x and 6x |
| 4 | When the camera is blocked (inside Instagram or Facebook, or no permission), fall back to a photo or a short recorded video, in the same frames and size; keep "try for someone else" | A7; Fittingbox's in-app and old-iPhone gaps | Fittingbox's own pages: in-app browsers block the camera; Android denies it unless the host app allows it (r4) | None technical; a product choice |
| 5 | True size by default, with no card and no typed pupil distance: scale the face from the iris, which is 11.7 ± 0.5 mm in most people; show how sure the measure is; use a card or the iPhone depth camera only to refine | A1, A5; Fittingbox's default is an average pupil distance | Google measured a 4.3% mean error in the camera-to-face distance with the iris method, on over 200 people (4.8% with glasses on), with the camera's focal length known from the camera's own data. Separately, the best iPhone apps were 0.51 mm off on pupil distance in a 44-person study (r3); those apps measure from a still picture, not with the iris method (checker) | "About 2.6 mm on the pupil distance" is r4's arithmetic from the 4.3%, not a measurement: too coarse for lens centring if true, maybe enough for "does this frame fit my face". Unknown: whether a web page can get the camera's focal length, which the method needs. Test: our rendered head has a known size |
| 6 | The arms of the frame hide behind the ears and hair: an invisible head shape for the ears, and a hair mask refreshed every few frames, not every frame | A3; Warby Parker drew arms over hair (owner's screenshots) | Snap's template uses an invisible head shape | Google's hair mask takes 52 to 58 ms on a Pixel 6, more than one frame's 33 ms, so it cannot run every frame. Test: arm visibility at each head turn |
| 7 | Realism where the device allows: light estimated from the face, a soft shadow of the frame, lens tint and reflection; cheaper versions on weak devices | A3; "pass as a photo" | Light from the face: 10.6 ms on a Pixel 4's graphics chip (Google's paper). That model was trained with a 331-light capture rig and is not released (checker). Soft shadows are described in Fittingbox's patent | No free light model that a company may use was found. Not found: any independent test of whether a live try-on passes as a photo. Test: side-by-side stills against real photos, judged blind |
| 8 | Glasses wearers: three ways, in order of risk: (a) a recorded video taken with glasses off, then watched with them on; (b) "try over your glasses" with the new frame drawn over the old; (c) live removal of the worn glasses | A2; removal is what won Specsavers (r2) | (a) is what Eyebuydirect and Clearly do; Zenni says its try-on works "while wearing your current glasses". A 2026 Google-authored preprint removes glasses at 27.68 frames a second, measured on a set of 12,163 still face images (FFHQ), not live video (checker) | (c) is the hardest: every source fails on rimless frames, tinted lenses, strong lenses and turned heads; the preprint's hardware is not named; nothing found runs on a cheap phone. So (a) and (b) first, (c) as research |
| 9 | Our own model: train on synthetic (rendered) faces with exact labels, plus head models that allow company use | "We will train our model"; licences | Microsoft (ICCV 2021): a model trained on synthetic faces, plus "label adaptation" (a small network fitted to the real dataset's way of placing points), beat real data on the standard 300-W test (3.09 against 3.37 error). Without that step the synthetic-only model was worse than real data (5.61 and 8.43 against 3.37 and 5.77) (corrected after the checker: this said "trained only on synthetic faces"). FLAME 2023 Open and Google's GNM Head allow company use | Every real face dataset checked forbids company use (300-W, CelebA, FFHQ, Microsoft's own synthetic set). Microsoft used 150 graphics cards for 48 hours and artist-made faces. Start from MediaPipe (Apache 2.0); our own model comes later |
| 10 | 3D frames: from two product photos in minutes for most frames, from design files where the maker has them, with a person checking thin, rimless and sports frames; the seller owns every model it pays for | B3, B7; catalogue is "the real work" (Fynd, r2) | Fittingbox makes one from 2 photos in under a minute; its prices run from €9 to €250 per frame across its three quality levels, with no separate price given for the two-photo level (checker); rivals charge $35 to $39 (r1). That two photos are enough for most frames is not shown by any source | Fittingbox itself says photos cannot ensure quality for thin, rimless or sports frames. No source gives accuracy in millimetres. Test: our own photo-to-3D against a frame of known size |
| 11 | Publish measured numbers: delay from camera to screen, frames a second, placement error, true-size error, on named cheap and mid-range devices | Every pain about trust; nobody publishes delay (r2) | The browser can give per-frame timing; the capture time is listed by MDN only as "may be available ... in WebRTC applications", so whether Chrome gives it for a local camera must be tested (checker). Our rendered head gives the true position of every frame | Our numbers will be on our devices only. Test: our setup, for every product including our own |
| 12 | Business terms, not technology: the vendor is not owned by a seller chain; built-in A/B tests so a seller can prove the effect; an in-store mode on an ordinary tablet (shopper narrows frames alone, sees frames not in stock) | B7, B2, C1, C3, C4 | Ditto bought by a seller, Fittingbox part-owned by chains (r3); one vendor-reported A/B test only (B2) | Whether sellers pay for independence or for proof is not known; no store manager was asked |

What in this is new, as far as found: not any single part. MediaPipe is free and Lenskart
already uses it; Fittingbox, Perfect Corp and Snap do parts of 5 to 8. JUDGEMENT: the
possible difference is giving all of it by default, measured and published, on cheap
devices, with true size from an ordinary camera, and with the seller owning its models.
Whether that is enough to win is exactly what section 5 argues against.

## 4c. What the hands-on tests change: measured targets (added 2026-12-11, after r5 to r7)

The numbers below were measured on this laptop by r6 (Chrome, Intel graphics, rendered head;
`docs/03`, "Hands-on tests", and `docs/research/r6-measurements.md`). Each target is
JUDGEMENT: set from what the best product did here, so that "better than Fittingbox" can be
proved on the same rig, frame by frame, against the truth. Phones and real low-end PCs are
not measured yet; every target needs that test too.

| Design row (4b) | What was measured | Target for our product, on the same rig |
|---|---|---|
| 1, 3 Start-up | Fittingbox 3.4 to 4.9 s after "I agree", 14.9 MB (12.5 to 14.2 MB before the click); about 95 s on Slow 4G. Jeeliz 2.9 s and 7.2 MB; ShopAR 6.6 MB | First glasses under 1.5 s after the click; under 5 MB by the first glasses; usable on Slow 4G within about 15 s |
| 3 Frame rate and delay | Fittingbox shows 15 pictures a second, picture held back 2.2 to 2.4 frames, glasses lag 0 (camera to glasses about 0.10 s). Auglio, ShopAR, Warby Parker, TryLive: 30 a second with 0.7 to 1.7 frames of picture delay | 30 a second with picture delay of 1 frame or less and glasses lag of 0.25 frames or less |
| 3 Weak device | Fittingbox at Chrome CPU 6x: 7.5 a second, 292 ms picture delay, turn error 12.6 px | At 6x: 15 a second or more and turn error under 3 px; then the same on a real cheap Android phone and an old PC (Chrome's slowdown does not reach workers) |
| New: fast head moves | Fittingbox loses the glasses in 67 to 83% of the fast-shake pictures, about 3 s each time; Auglio, ShopAR, Jeeliz, Warby Parker lose none | 0% missing in the shake and under 5 px error there; back within 0.3 s if the face is ever lost |
| Tracking accuracy | Fittingbox RMS: still 0.3, nod 0.8 to 1.4, turn 1.3 to 2.2 px (face 70 px between the eyes); ShopAR does not follow nods (17 px) | Turn and nod under 1.5 px; training effort on large turns, nods and the dark side of side light |
| 5 True size | Every product gave a size with the test head's eyes closed; GlamAR uses 60 mm by default unless the shopper measures, Perfect Corp shows "PD 65" before anything is measured; Fittingbox's frame size changed about 10% between sessions on the same head | The same head gives the same frame size in every session (within 2%); and a measured size error against a head of known size (needs a rig head scaled to known millimetres, and open eyes) |
| 6, 7 Realism | No product drew a shadow of the frame on the face; lenses are a stock reflection or a whitish glare; arms stop short of the ear | Shadow, lens look and arm-to-ear contact by default; judged blind against real photos |
| New: consent and failures | No consent at Camweara, ShopAR, Jeeliz; Warby Parker tracks before its box is ticked; TryOnMe refuses 640x480 cameras with a wrong "allow permissions" message; GlassOn's demo never draws, with no error | The camera starts only after consent; works on a 640x480 camera; every failure says what went wrong and what to do |
| 1 Delivery | Vendor and social domains (snapchat.com, perfectcorp.com, Instagram, TikTok, Ray-Ban) are blocked on this PC's network | Served from the seller's own web address; no third-party domain needed at run time |
| 11 Publish numbers | The rig and r6's method now exist and passed 17 of 18 control checks | Run every release of our product through the same rig and publish the numbers |

## 5. Against the whole product (owner's rule 3: argue against it first)

- (Added 2026-12-11, from the hands-on tests.) Beating Fittingbox on frame rate and on the
  fast head move is not new: Auglio, ShopAR and Warby Parker already show 30 pictures a
  second, and they kept the glasses through the shake. What no product tested does is a shadow
  on the face, a size that is measured and stays the same, fast start on a slow network, and
  clear consent and failure messages, all together. Whether shoppers or sellers pay for that
  is still not known.

- Most glasses are still bought in a store (85% in the US survey above), and online buyers
  are already satisfied on average.
- Snap closed its retail try-on business in 2023: web try-on is "both technically complex
  and less-engaging", and generative AI "made it harder for us to differentiate" (Snap's own
  memo, r3 D2).
- Venture money into eyewear-only try-on is small (Ditto: a $3 million round in 2012,
  confirmed; a $5 million round in 2014, not checked by the checker);
  no 2024 to 2026 venture round for an eyewear-only try-on company was found. The big money
  comes from eyewear chains buying into vendors (r3 D1).
- Fittingbox has 195,000+ frames already in 3D, 4,000+ clients (its claim) and chains as
  owners. A newcomer starts with no frame library.
- Try-on companies are mostly sold to eyewear sellers or giants for undisclosed sums (r3 D2).
- B2: nobody has independently proven that try-on raises sales; the one A/B test found is
  reported by a vendor (Fittingbox, for Fielmann). So the value a buyer pays for is not
  proven by an independent source.

- Face tracking is free: Google's MediaPipe is Apache 2.0, and Lenskart's website already
  runs on it (r2). Tracking alone is no advantage; anyone can start where we start.
- True size from an ordinary camera is not solved by the best published method: about 4.3%
  error in the camera-to-face distance, with the camera's focal length known; that works
  out, by r4's arithmetic (not measured), to roughly 2.6 mm on the pupil distance.
  Fittingbox pulled its own automatic size in 2025.
- Live removal of the shopper's own glasses, the feature that won Specsavers, has no
  published method running on a cheap phone (r4). Plan 4b-8 starts with the simpler ways.
- Our own model needs licence-safe training data: every real face dataset checked forbids
  company use, and the synthetic route took Microsoft 150 graphics cards for 48 hours (r4).

What answers these, if anything, is not known yet: section 4b's tests must be run on our
setup, against Fittingbox and the others.

## 6. Not known yet

- Every "Test" in section 4b: none has been run.
- Speed of any try-on, ours or theirs, on a cheap Android phone in a browser.
- Whether a web page can read the camera's focal length (needed for true size from the iris).
- Whether keeping face data on the device is enough under Illinois's law; India's data
  protection law was not read from its text (r4).
- Whether sellers would pay for independence, owned models or proof of effect: no seller
  or store manager has been asked.
- Every gap listed at the top of this file.
