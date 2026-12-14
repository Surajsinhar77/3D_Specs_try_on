# Business pain around buying glasses and try-on, and why investors fund try-on

Research agent r3. Started 2026-12-10, 23:38; all four questions finished by 2026-12-10, 23:57 (clock read after the last section was written).
Each section was added when its question was finished.

Questions:

- A. Shoppers: what goes wrong when buying glasses, and when using virtual try-on.
- B. Management of eyewear companies: returns, conversion, 3D models, cost, privacy law,
  vendor lock-in, what executives say.
- C. Store managers and staff in optical shops.
- D. Why investors fund virtual try-on; and the failures.

Labels (same as `docs/03`): COMPANY (a company's own page), PRESS, BLOG (vendor
comparisons and list articles: weak), POST (X, LinkedIn, Quora, Reddit, review sites),
STUDY (a peer-reviewed paper, or a survey that states its method), JUDGEMENT (my
reading), NOT VERIFIED.

Page copies are in `work/pages/<site>/r3-*.txt`; every request is in `logs/fetch-log.csv`.

## Summary table (kept current)

| # | Pain | Who has it | Strength of evidence | Addressed by existing try-on? |
|---|---|---|---|---|
| A1 | Virtual frame looks the wrong size or sits wrong | Online shoppers | 2 first-hand posts + 1 retailer's own admission | Partly (needs a typed or measured pupil distance) |
| A2 | Must take own glasses off, then cannot see the screen | Shoppers with strong prescriptions | 2 retailers and 3 vendors built workarounds; no first-hand post found | Partly (frame removal exists; its maker lists failure cases) |
| A3 | Picture does not look real, so not trusted | Online shoppers | Weak: 1 vendor's blog + owner's own tests | Partly (Fittingbox claims light, lens, shadow) |
| A4 | Order two pairs, return one | Online shoppers | Weak: 1 vendor's blog, unlinked quotes | Not shown |
| A5 | Self-measured pupil distance wrong; apps differ | Online prescription buyers | 1 small study (44 people) + 1 post | Largely, by the better apps |
| A6 | Weight, pressure, adjustment cannot be shown | Online shoppers | 1 post | No; a limit of any try-on |
| A7 | Live-only try-on stops buying for someone else | Shoppers buying for family | 1 post | Made worse by live-only products |
| A8 | Store: sales pressure, rushing, high price | In-store shoppers | 2 posts; a 121,288-person survey says 85% still buy in person | Not a try-on problem |
| A9 | Fear of face scanning | Shoppers | Not found by me | n/a |
| B1 | Returns from wrong fit or style; no company publishes the rate | Online sellers | 1 strong study (physical try-on cuts returns); rate not found | Partly |
| B2 | Sales lift from try-on is not proven | Sellers deciding to buy try-on | Only vendor and company claims, users vs non-users | n/a |
| B3 | Pay per 3D frame and per colour; the vendor may own the models | Sellers with big catalogues | 2 vendors' own terms | No: this is how vendors work |
| B4 | Putting try-on into the seller's phone app is left to the seller | App-first sellers | 2 vendor help pages | No |
| B5 | Slow or failing on old and cheap phones | Sellers in cheap-phone markets | Vendor help pages + 1 post; no measured number found | Partly |
| B6 | Face-scan privacy class actions (Illinois BIPA) | Sellers with US shoppers | Court decisions, several law firms: strong | Partly (consent screens); risk rose in 2024 and 2026 |
| B7 | Try-on vendor bought by a competitor or closed | Sellers that rent try-on | Company releases: strong | No |
| C1 | Not enough trained opticians and optometrists | Store managers, chains | US survey (206 practices) + filing + press; India press | Not directly |
| C2 | Not enough time per patient; pressure to sell | Opticians, optometrists | UK regulator survey, 3,798 responses | No |
| C3 | Hand measurements slow; errors cause remakes | Opticians | 1 company statement; remake data not verified | Partly (digital measuring tools) |
| C4 | Too little space and stock; colour or frame not in store | Store owners | 2 owners, 1 chain executive, 1 vendor | Partly (in-store virtual catalogue) |
| C5 | Hygiene of frames tried by many people | Stores | Covid-era guidance only | Weak today |
| C6 | In-store mirrors: effect unmeasured, depends on staff using them | Stores | Vendor's own admission; one owner's praise | n/a |

Funding in one paragraph (details in D): in eyewear, most of the money comes from eyewear sellers
buying into try-on vendors (Lenskart, Fielmann, JINS, New Look Vision, 1-800 Contacts); venture
rounds were a few million dollars; deals are sold for undisclosed sums. New venture money since 2023
goes to generative-AI try-on for clothes. Snap closed its retail try-on business in 2023, saying web
try-on is complex and generative AI made try-on hard to tell apart.

## A. Shoppers

Finished 2026-12-10, 23:44. All pages read on 2026-12-10 between 23:39 and 23:44.

Where I could and could not read posts:

- Reddit: its robots.txt disallows the page (`r3-reddit-glasses-search-vto`, 23:39). Not read.
  No other route tried.
- Trustpilot: its robots.txt disallows review pages (23:40). Not read.
- Quora: its robots.txt disallows search (23:44). Search engines gave no Quora thread. Not read.
- Apple App Store review pages: allowed and read (Zenni, Warby Parker, GlassesUSA). These
  are the only first-hand shopper posts in this section.
- Vendor blogs that quote "shopping communities online" without a link: quotes cannot be
  checked, so they are marked NOT VERIFIED.

### A1. The virtual frame shows the wrong size or sits wrong on the face

- Who: online shoppers using live try-on.
- Evidence:
  - POST, App Store, Zenni app, "Lightning Lisa", 21 Oct 2025 (title "Bring back photo try
    on because virtual doesn't work"): "When I try on the exact same glasses that I own
    virtually, the virtual glasses are further down on my nose and look wider and bigger
    than the exact same glasses that are on my face."
    (`work/pages/apps.apple.com/r3-appstore-zenni-reviews.txt`)
  - POST, same page, "nae nae 42", 2 Feb 2023, 2 stars: "My face and head are small. Every
    time I try on a pair of glasses they are so big on my face no matter what I do. I change
    the size to extra small. I've changed the pupillary distance ... So then I have to order
    them and pray that they're the right size". She ends: "I think I'm just gonna go someplace
    else near me to order them." Zenni's reply tells her to measure a frame she already owns.
  - COMPANY, Clearly (Canada) how-to page: "Choosing 'Try without PD' will give you an idea
    of the style, but won't show an accurate representation of the size."
    (`work/pages/www.clearly.ca/r3-clearly-vto-howto.txt`). So at Clearly, true size needs the
    shopper to type in a pupil distance first.
  - BLOG (Auglio, a try-on vendor, 30 Apr 2026, "Why eyewear shoppers order two pairs"):
    quotes "the virtual try on makes them bigger than actual, depending on head size" and
    "they literally looked like I was wearing a child's glasses". Source given only as
    "eyewear shopping communities online". NOT VERIFIED.
  - Already in `docs/02` 3.2 for Lenskart's app ("gigantic or tiny"); not repeated here.
- Strength: two first-hand posts on one app, plus one retailer's own admission that size is
  not true without a typed pupil distance. Few posts, but specific.
- Addressed by existing products? Partly. Warby Parker and Zenni ask for or measure pupil
  distance; Clearly says size is wrong without it. No product page I read claims size is right
  for every face. Fittingbox sells a "size guarantee" (seen only as a help-page title in
  another agent's copy, `fittingbox-help-faq-*.txt`); not checked by me.
- Against: Zenni's app has 4.9 stars from 263K ratings on the same page; two complaints among
  thousands of reviews is not a rate. JUDGEMENT: real, but its frequency is not known.

### A2. People who wear glasses must take them off, and then cannot see the screen

- Who: shoppers with a strong prescription (the core buyers of prescription glasses).
- Evidence:
  - COMPANY, Eyebuydirect try-on page: "If you can't see yourself clearly, you can also record
    a short video of yourself and try the glasses on the recorded video."
    (`work/pages/au.eyebuydirect.com/r3-eyebuydirect-vto-help.txt`)
  - COMPANY, Clearly: "take off your glasses, record yourself for 5 seconds, and then put your
    glasses back on. This way, you can get a clear view without a confusing double-framed
    effect! Please note that iOS phones don't have the recording option at this time."
  - COMPANY, Fittingbox help page (copy saved by another agent,
    `work/pages/fittingbox.com/fittingbox-help-faq-why-isnt-frame-removal-applied.txt`): its
    "Frame Removal" fails "especially" with "rimless frames" or when the user is "not facing
    the camera directly"; its checklist also asks about the device's age, low battery and
    power-saving mode.
  - BLOG (Auglio, 10 Apr 2026, "The Invisible Glasses Problem"): "I can't do virtual try-on
    because I have to take my glasses off and then I can't actually see the screen properly."
    Source given only as "eyewear shopping communities online". NOT VERIFIED.
  - SEEN in `docs/02` 3.1: Lenskart's website tells the shopper to take glasses off.
- Strength: no first-hand post found by me. The strongest evidence is that two retailers
  (Eyebuydirect, Clearly) and three vendors (Fittingbox, Auglio, Perfect Corp) each built a
  workaround (record a video; digital removal of the shopper's glasses). Companies do not build
  workarounds for problems nobody has. (A search summary said Warby Parker has a "Glasses
  Eraser"; not opened by me.)
- Addressed? Partly. Frame removal exists (Fittingbox; Auglio says it has it; Perfect Corp
  launched one, `docs/02` 4.3), with failure cases its own maker lists. The video workaround
  loses "live".
- Against: not found by me: any number on how many shoppers give up for this reason.

### A3. The picture does not look real, so the shopper does not trust it

- Who: online shoppers; worse for expensive frames (Auglio's argument, a vendor's).
- Evidence:
  - BLOG (Auglio, 20 Apr 2026, "The Realism Problem"): lists "frames that float slightly away
    from the face", "proportions ... a little too large or too small", "lighting that does not
    match the room", "jitter", "lag". Quote from "eyewear shopping communities online": "I'm
    concerned that the virtual try-on is making something look good that won't work." NOT
    VERIFIED.
  - JUDGEMENT already in `docs/02` 5 and 6 from the owner's own tests: no shadow, frame
    brightness does not follow the room, frame rides up when looking up (Warby Parker).
- Strength: weak. One vendor's argument and the owner's own screenshots. No survey or study
  found by me that measures how realism changes buying.
- Addressed? Partly: Fittingbox's patent covers light, lenses and shadows (`docs/02` 4.2).

### A4. Shoppers order two pairs and plan to send one back

- Who: online shoppers who do not trust the try-on.
- Evidence: BLOG only (Auglio, 30 Apr 2026): "I ended up ordering 2 frames and will send one
  back". Source "eyewear shopping communities online". NOT VERIFIED. The same page says
  "Online eyewear return rate 15-20%" and "70-80%" of leading retailers offer try-on, giving
  "Industry estimates" and "Industry reports" as sources, with no names. Not used as numbers.
- Strength: weak.

### A5. Pupil distance measured by the shopper is often wrong, and apps differ

- Who: online shoppers of prescription glasses (wrong lens centring).
- Evidence:
  - STUDY, Han et al., Cureus 2023, 44 people, one trained examiner with a digital
    pupillometer as reference (`work/pages/pmc.ncbi.nlm.nih.gov/r3-pmc-han-2023-pd-apps.txt`):
    "IPD measurements performed by untrained patients on themselves or others are inaccurate
    and unreliable" (citing an earlier study). Mean absolute error: Eye Measure and Warby
    Parker apps 0.511 mm; PDCheck AR 1.375 mm. Conclusion: the Warby Parker app "may serve as
    an adequate alternative".
  - POST, App Store, Warby Parker app, "jen.a10", 17 May 2022: "It took me 3 tries to submit my
    pupillary distance picture before they could get an accurate measurement ... I just have
    *really* short arms." (`r3-appstore-warby-reviews.txt`)
- Strength: one small study (44 people) plus one post.
- Addressed? Yes, in part: the study itself shows a good phone app comes within about half a
  millimetre. The pain is in the weak apps and in shoppers who type the number by hand.
- Against: the same study shows the problem is largely solved by the better apps. A second
  study (Jung and Chu, Clinical Optometry 2024) was blocked by a bot check on the second
  request to that site; not read.

### A6. Physical problems no screen can show: weight, pressure, frames that need adjusting

- Who: online shoppers.
- Evidence: POST, App Store, GlassesUSA app, "Topstar411", 18 Aug 2025: first order wrong
  frames; second "bent apart by the temple arms so far that they wouldn't fit on my ears";
  third "so big that they fall off of my head when I look down"; told "they don't allow more
  than 2 returns". (`r3-appstore-glassesusa-reviews.txt`)
- Strength: one post.
- Addressed? No try-on product claims to show weight or pressure. JUDGEMENT: this is a limit
  of any try-on, and it argues that a store or a fitting step stays needed.

### A7. Online buyers lose the option to try for someone else, or from a saved photo

- Who: shoppers who buy for a partner or child.
- Evidence: POST, Zenni app, "Lightning Lisa", 21 Oct 2025: Zenni "took away the option to use
  photos of yourself to try on glasses virtually ... now you must try them on in person
  virtually ... I won't be buying glasses for my fiancé again unless he's sitting right next to
  me". She says she will try a competitor.
- Strength: one post. JUDGEMENT: worth knowing because it is a pain that a live-only product
  creates; photo mode should not be dropped.

### A8. In the store: pressure, rushing and high prices

- Who: shoppers buying in an optical store.
- Evidence: POST, App Store, Warby Parker app, "TN-Michelle", 24 May 2021: at her eye doctor's
  shop "the frames were way over priced the associate followed me around making me feel very
  rushed, I hurried and picked out some glasses I was not 100% happy with ... I picked up my
  glasses and felt so ugly in them." Also "MyDog'sNameIsKiedis", 11 May 2022: home try-on frames
  "looked hideous on me ... my incredibly narrow face"; the only advice was to visit a store two
  hours away by road.
- Strength: two posts.
- Survey context: STUDY (Vision Council, Focused inSights 2024, survey of 121,288 US adults,
  Jan 2022 to Dec 2023, reported by Healio 21 Mar 2024,
  `work/pages/www.healio.com/r3-healio-2024-in-store-survey.txt`): "85% of prescription
  eyeglasses are bought in person". Its researcher on why some buy online: "more variety,
  choice among retailers, better selection or no sales pressure. 'We're not sure,' she said.
  'We have no qualitative data about the 'why.''"

### A9. Privacy: shoppers do not want their face scanned

- Who: shoppers; and, through the law, the retailer (see B).
- Evidence for shoppers: not found by me. Searched: surveys on virtual try-on privacy and face
  scan. A Retail Dive article on a Saks luxury-shopper survey said shoppers were less likely
  to upload photos for try-on (search summary only); the page returned HTTP 403
  (`r3-retaildive-saks-ai-survey`). Not used.
- Indirect: Warby Parker asks for consent and says "We do not store this data" (SEEN, `docs/02`
  4.1); Fittingbox claims tracking "while guaranteeing their anonymity" (`docs/03`). JUDGEMENT:
  vendors write this because of the law cases in B, not because a survey showed shopper fear.

### A10. Does try-on help shoppers at all? Studies

- STUDY (dissertation, not peer-reviewed): Wang, University of Maryland, 2025, "Revolutionizing
  Retail", chapter 1 on try-on in eyewear (`work/pages/drum.lib.umd.edu/r3-umd-wang-2025-vto-eyewear.txt`):
  "VTO significantly improves overall performance, particularly benefiting dual-channel
  retailers ... likely due to the facilitation of webrooming, where shoppers research products
  online but make purchases offline." Only the abstract was read; the full PDF could not be
  read by my tools without saving it outside this folder.
- STUDY (peer-reviewed, Management Science, April 2018), Bell, Gallino and Moreno, Warby Parker
  data (`work/pages/mackinstitute.wharton.upenn.edu/r3-wharton-showrooms-warby.txt`): physical
  showrooms where customers "can view and try products" "increase demand overall and in the
  online channel as well" and "improve overall operational efficiency by increasing conversion
  in a sampling channel and by decreasing returns". JUDGEMENT: trying frames on for real
  measurably cuts returns; this is the bar a virtual try-on is measured against.
- STUDY, apparel not eyewear (Hwangbo et al., IEEE Access 2020): return rate fell 27% after 3D
  try-on (search summary; page not opened by me). Not used as eyewear evidence.
- Not found by me: a peer-reviewed field study of eyewear virtual try-on with retailer return
  data. A Springer chapter on eyewear try-on (Konarzewski and Reiner, 2023) returned a bot
  check (`r3-springer-konarzewski-eyewear-vto`); not read.
- Against the whole of A: Vision Council (above): "those who bought glasses online are more
  likely to recommend their retailer than those who bought in person". So online buyers are not
  unhappy on average. But: "Half of those who bought glasses online said their next purchase
  would be in person."

## B. Management of eyewear companies

Finished 2026-12-10, 23:53. Pages read between 23:41 and 23:52.

### B1. Returns caused by fit and style; nobody publishes the rate

- Who: online sellers of glasses.
- Evidence:
  - STUDY (Management Science 2018, Warby Parker data; section A10): letting customers try
    frames physically in showrooms increased conversion "in a sampling channel" and decreased
    returns.
  - POST (A6): a GlassesUSA customer returned two pairs and was told "they don't allow more than
    2 returns".
  - PRESS, podcast transcript, GlassesUSA Chief Product Officer Guy Haimovitch (Noibu, page read
    23:50, `work/pages/www.noibu.com/r3-noibu-glassesusa-haimovitch.txt`): "Trust in returns +
    service: industry-leading 45-day return window." Returns are sold as a trust tool.
  - BLOG (Auglio, 30 Apr 2026): "Online eyewear return rate 15-20%". Source given only as
    "Industry estimates". Not used as a number.
- Not found by me: a return rate for glasses in any company filing. Searched Warby Parker's
  annual report for 2023 (SEC, `work/pages/www.sec.gov/r3-sec-wrby-10k-2023.txt`): no return rate
  given. Lenskart's prospectus: not opened (search summaries only).
- Strength: one strong study (physical try-on cuts returns), no published rate.
- Against: Vision Council (A10): online glasses buyers recommend their retailer more than
  in-store buyers do. JUDGEMENT: returns are a cost, but no source shows they are large enough
  to hurt these companies.

### B2. Does try-on raise sales? Only vendors and the companies themselves say so

- COMPANY, Warby Parker results call, third quarter 2023 (transcript on AllMind,
  `work/pages/allmind.ai/r3-allmind-wrby-q3-2023.txt`): "our Virtual Try-On leverages first of its
  kind technology developed in-house ... We find that if e-commerce, customers see a pair of
  glasses on their face, they are more likely to convert." No number given.
- COMPANY (vendor's case-study page quoting its clients; copy saved by another agent,
  `work/pages/fittingbox.com/r1-fittingbox-case-studies.txt`): Fielmann's e-commerce director:
  "the conversion of sunglasses purchases goes up to 2x to 3x more than without VTO"; Eyerim's
  co-founder: "the uplift of conversion rate is stable around 90%". Vendor claims.
- BLOG (Fynd, the owner of GlamAR, 25 Jun 2026): Low Cost Glasses (UK) "saw a 35% increase in
  monthly orders" after GlamAR's try-on. Vendor claim. The same page says "a 2024 survey across 12
  major markets" found 67% cite fit uncertainty, with no name for the survey. Not used.
- JUDGEMENT: every figure above compares shoppers who chose to use try-on with those who did
  not. Shoppers who open a try-on are already more interested, so these numbers overstate the
  effect. Not found by me: a controlled test (half the shoppers shown try-on, half not) for
  eyewear.
- Against: GlassesUSA's product chief lists try-on fifth of five trust builders, after brand,
  trust in buying online, prescription handling, and returns.

### B3. 3D models of frames: cost per frame, and the retailer often does not own them

- Who: every seller that wants try-on on its whole catalogue.
- Evidence:
  - COMPANY, LessLens on the Shopify App Store (read 23:46,
    `work/pages/apps.shopify.com/r3-shopify-lesslens.txt`): Starter plan Rs 9,155.56 a month
    (shown in rupees for my location) for "Up to 50 frames", "First 10 new 3D models included",
    then "More new frames: $39 each", "Each additional color: $9". Growth plan Rs 18,403.60 a month,
    up to 200 frames.
  - COMPANY, Auglio, "How to switch eyewear virtual try-on providers", 30 Sep 2026
    (`work/pages/auglio.com/r3-auglio-switch-providers.txt`): "Access to a virtual try-on service
    does not necessarily mean you possess its underlying 3D models. Your current provider or an
    asset library may own them." And about its own work: "New digital models produced by Auglio
    remain Auglio property". "Licence fees typically depend on website traffic".
  - Already in `docs/02` 4.2: Fittingbox's Shopify app needs the frame to be in Fittingbox's
    database or digitised.
- Strength: two vendors' own terms. JUDGEMENT: a retailer with thousands of frames pays per
  frame and per colour, and may lose the models if it changes vendor. This is lock-in.
- Not found by me: the cost of making one model by hand (hours); a large retailer's total cost.

### B4. Integration into a phone app is left to the retailer

- COMPANY, Fittingbox help page (copy saved by another agent,
  `fittingbox-help-do-you-offer-support-for-native-integration-mobile.txt`): "We do not offer
  personalized support for VTO integration on mobile apps (iOS or Android)." It suggests a WebView
  (a browser window inside the app).
- COMPANY, Fittingbox compatibility page (`fittingbox-help-compatibility.txt`): "Older OS
  versions might work but are not guaranteed to do so."
- Already in `docs/02` 3.4: most of Lenskart's try-ons happen in its phone apps.
- JUDGEMENT: for a seller whose customers use its phone app on older Android phones, a web-first
  vendor leaves the hard part (app, old phones) to the seller. Strength: two vendor pages; no
  seller's complaint found by me.

### B5. Speed and failure on cheap or old phones

- COMPANY, Fittingbox help pages (copies saved by another agent): the frame-removal checklist asks
  "Is the device on low battery? ... power-saving mode? ... What is the device's age?"; a separate
  page lists checks for "VTO loading time too long".
- POST, already in `docs/02` 3.2 (Lenskart): "3D try doesn't work on many phones".
- BLOG (GlamAR, a vendor): "Load latency ... is the single biggest predictor of whether someone
  abandons before ever seeing the product on themselves." No data given.
- Not found by me: any measured number for load time or frame rate of an eyewear try-on on a
  cheap phone, from any vendor or study.

### B6. Privacy law: a face scan can bring a class action, and the retailer is the one sued

- Who: sellers whose shoppers are in Illinois (USA); the law (BIPA) gives $1,000 per negligent
  and $5,000 per intentional or reckless violation (Quarles, below).
- Eyewear cases, each read on a law firm's or news page on 2026-12-10:

| Case | Defendant | What was claimed | How it ended | Source |
|---|---|---|---|---|
| Vo v. VSP Retail Development, N.D. Ill. | VSP (eyewear) | face geometry scanned by try-on without consent | Dismissed 25 Mar 2020: health-care exemption | Biometric Update, 12 Sep 2024 |
| Svoboda v. Frames for America, N.D. Ill. | online eyewear seller | same | Dismissed 8 Sep 2022, health-care exemption | Biometric Update |
| Theriot v. Louis Vuitton, S.D.N.Y. | Louis Vuitton; the tool was run by Fittingbox | same, for eyeglass try-on | Motion to dismiss denied 5 Dec 2022. Louis Vuitton argued that Fittingbox, not it, collects the face data; the court disagreed | ArentFox Schiff, 16 Feb 2023 |
| Warmack-Stillwell v. Christian Dior, N.D. Ill. | Dior (sunglasses) | same | Dismissed 10 Feb 2023: sunglasses are medical devices, so health-care exemption | ArentFox Schiff |
| Marino v. Gunnar Optiks, Illinois appeals court | Gunnar (eyewear) | same | Sep 2024: exemption does NOT cover non-prescription eyewear try-on | Biometric Update |
| Clements v. Gunnar Optiks, US Seventh Circuit | Gunnar | same; Gunnar did not dispute that it failed BIPA's consent and retention rules | 10 Jul 2026: dismissal reversed; the try-on is "aesthetic, not medical"; sent back for evidence | Quarles, 20 Jul 2026; Law360, 10 Jul 2026 |
| Svoboda v. Amazon, US Seventh Circuit | Amazon (makeup and eyewear try-on) | same | Class certification affirmed 17 Dec 2025; class of "over one hundred thousand" | Duane Morris, 30 Dec 2025 |

  Files: `work/pages/www.biometricupdate.com/r3-biometricupdate-vto-bipa-2024.txt`,
  `www.afslaw.com/r3-afslaw-bipa-vto-retailers.txt`, `www.quarles.com/r3-quarles-clements-gunnar.txt`,
  `www.law360.com/r3-law360-7th-circ-revives-vto.txt` (lede only; the rest is behind a paywall),
  `blogs.duanemorris.com/r3-duanemorris-amazon-vto-class.txt`.
- Two things a buyer of try-on should know, both PRESS (law firms' notes):
  1. The retailer can be liable even when a vendor runs the try-on (Louis Vuitton and Fittingbox).
  2. The defence that saved eyewear sellers from 2020 to 2023 is now weaker (Marino 2024,
     Clements 2026).
- NOT VERIFIED (search summaries only, pages not opened): a Ray-Ban.com / Luxottica try-on
  settlement (seen only in a business-listing summary); the amount of the Louis Vuitton
  settlement; Charlotte Tilbury's $2.925 million makeup try-on settlement.
- Strength: court decisions, reported by several law firms. Strong.
- Addressed? Warby Parker asks for consent and says "We do not store this data" (`docs/02` 4.1).
  Fittingbox claims "guaranteeing their anonymity" (`docs/03`). Gunnar, per the Seventh Circuit
  note, did not comply. JUDGEMENT: a try-on that keeps the face data on the phone and never
  sends it out removes most of this risk; whether that is enough under BIPA was not checked by me.

### B7. Dependence on one vendor: vendors get bought, by competitors or by giants

- COMPANY, 1-800 Contacts press release, 7 Oct 2021 (`work/pages/www.newswire.ca/r3-newswire-1800contacts-ditto-2021.txt`):
  1-800 Contacts ("the pioneer in the DTC vision space", itself a seller of contact lenses and
  glasses) bought Ditto, which other sellers used for try-on. `docs/02` 3.5: Lenskart used Ditto
  from 2016; `docs/03`: Zenni uses Ditto.
- COMPANY, Fittingbox release, 18 Oct 2023 (copy saved by another agent,
  `r1-fittingbox-acquires-ditto.txt`): Fittingbox bought Ditto; 1-800 Contacts' parent "will
  become a shareholder and will join the Board of Fittingbox". "The Fielmann Group and JINS have
  been investors and Board Members of Fittingbox since 2018 and 2021 respectively." Fielmann and
  JINS are eyewear chains.
- PRESS, TechCrunch, 13 May 2021 (`work/pages/techcrunch.com/r3-tc-walmart-zeekit-2021.txt`):
  after Walmart bought the clothes try-on company Zeekit, "Walmart will not continue to operate
  Zeekit's existing business. Zeekit will work with their current customers on a transition plan."
- COMPANY, Snap, 27 Sep 2023 (`work/pages/newsroom.snap.com/r3-snap-ares-strategic-review.txt`):
  Snap closed its try-on business for retailers six months after launch (section D2).
- JUDGEMENT: a seller of glasses that rents try-on from a vendor can find its vendor owned by a
  competing seller (Ditto under 1-800 Contacts; Fittingbox part-owned by Fielmann, JINS and 1-800
  Contacts' parent) or closed (Zeekit to outsiders, Snap). Together with B3 (models owned by the
  vendor), this is a real reason for a large seller to want its own try-on.

### B8. What executives say (public pages only)

- Warby Parker (B2, and C3): built try-on and a pupil-distance tool in-house.
- GlassesUSA's Chief Product Officer (Noibu podcast): "Today only 10-15% of glasses are sold
  online", because of "Health", "Vision" and "Fashion + fit -- glasses sit on your face.
  Millimeters matter." In stores: "virtual try-on for SKUs not physically in store (we have
  ~20,000 SKUs; stores can't)".
- Fielmann's chief executive, 27 Nov 2018 (COMPANY, `work/pages/www.fielmann-group.com/r3-fielmann-invests-fittingbox.txt`):
  "Fielmann develops innovative technologies such as a millimeter-exact 3D lens-fitting in order to
  enable Fielmann quality online."
- Lenskart: its head of technology's public ask is in `docs/02` 2. No other Lenskart executive
  statement on try-on was found by me; search results gave only third-party articles.
- LinkedIn and X: need login; not read. Search engines returned no public post for my queries.

## C. Store managers and staff

Finished by 2026-12-10, 23:57. Pages read between 23:46 and 23:55.

No first-hand post by a store manager or optician was found by me (Reddit and the optician forum
OptiBoard did not come up in search; Reddit's robots.txt disallows reading). The evidence below is
surveys of staff, trade-press articles where practice owners speak, and companies' own pages.

### C1. Not enough trained staff: opticians and optometrists are hard to hire

- Who: store managers and owners of optical shops and chains.
- Evidence:
  - STUDY (survey, method stated): The Vision Council, Provider inSights, first half of 2025,
    206 US practices that give eye exams or sell prescription eyewear, margin of error 6% (reported
    by Glance, 27 Aug 2025, `work/pages/glance.eyesoneyecare.com/r3-glance-tvc-provider-h1-2025.txt`):
    "72% of respondents noted persistent hiring challenges throughout H1 2025". Against, same
    report: "Staff retention actually improved by 8 percentage points compared to 2024."
  - PRESS, Vision Monday, 3 Sep 2026 (`work/pages/www.visionmonday.com/r3-visionmonday-optician-shortage.txt`):
    "Approximately 6,800 optician positions open up annually" (citing the US Bureau of Labor
    Statistics). United Opticians Association: the shortage brings "longer wait times, increased
    workload on existing staff". New England College of Optometry: "poorly fitted glasses". Walmart
    started an internal "Associate to Optician" training programme in July 2026.
  - COMPANY, Warby Parker annual report 2023, risk factors: "Failure to recruit and retain
    optometrists, opticians, and other vision care professionals for our retail stores could
    materially adversely affect our business".
  - PRESS, HR Katha, 19 May 2025, India (`work/pages/www.hrkatha.com/r3-hrkatha-lenskart-virohan.txt`):
    "India currently has only 42,000 primary eye care professionals, while the estimated
    requirement exceeds 1.25 lakh" (the article cites PubMed Central). Lenskart and Virohan plan to
    train 50,000 by 2035, with internships "across 2,000+ Lenskart stores".
  - NOT VERIFIED (paywall; search summary only): The Ken, April 2026, says Lenskart lists a shortage
    of trained optometrists as a business risk and runs remote eye tests from central hubs.
- Strength: one survey with method, one company filing, trade press. Strong for the USA; press
  only for India.
- Addressed by try-on? Not directly. JUDGEMENT: a try-on in the store that lets the shopper narrow
  frames alone, and measures pupil distance and fitting height, would cut the minutes each scarce
  optician spends per customer. No source measures that.

### C2. Time pressure and pressure to sell

- STUDY (survey, method stated): General Optical Council (UK regulator), Workforce and Perceptions
  Survey 2025, March to May 2025, 3,798 responses, 12% response rate
  (`work/pages/optical.org/r3-goc-commercial-pressures-2025.txt`), sometimes or frequently in the last
  12 months:
  - "48 per cent of optometrist respondents said they found the standard time allocated to conduct a
    sight test insufficient to provide safe patient care."
  - "38 per cent said they felt pressure to see a high number of patients each day".
  - "33 per cent said they felt under pressure to sell certain types of glasses or contact lenses
    that will earn more money for the business."
  - Job satisfaction "55 per cent ... compared to 62 per cent in 2023".
- Seen from the shopper's side: A8 (a shopper felt "rushed" and bought frames she disliked).
- Strength: one regulator survey with method. Strong, UK only.

### C3. Taking measurements by hand is slow, and errors cause remakes

- COMPANY, Warby Parker results call, third quarter 2023: "a tool our opticians can use that
  automates optical measurements that previously required time consuming manual processes. We've
  heard great feedback from our pilot stores about the efficiency gains".
- BLOG (Fittingbox, 2 Dec 2025, `work/pages/fittingbox.com/r3-fittingbox-blog-digital-pd-time.txt`):
  "the average optician spends between 10 and 15 minutes per patient on manual PD measurement when
  including re-measurements", citing only "recent surveys in 2024". The survey is not named, so the
  number is not used.
- NOT VERIFIED: a trade article (Eyecare Business, 2015, "Necessary measures") that, per a search
  summary, says most progressive-lens remakes come from staff measurement errors and sets a 5%
  remake target. The page returned a bot check (HTTP 403); not read.
- Not found by me: a measured remake rate caused by wrong pupil distance or fitting height.
- Strength: one company statement (Warby Parker built a tool for it). Medium.

### C4. Limited space and stock: the frame or colour the customer wants is not in the store

- PRESS (an optometrist writing about his own practice), Review of Optometric Business, 6 May 2026
  (`work/pages/independentstrong.reviewob.com/r3-rob-inventory-burden-2026.txt`): about 1,600 frames;
  "You want depth and variety for patients, but that often comes at the cost of carrying inventory
  that doesn't move. Frames sit on shelves, cash is tied up and eventually, you're discounting or
  returning products at unfavorable ratios." Eyewear is "nearly 40% of our practice revenue".
- PRESS, Vision Monday (Jobson, which also owns the Frames Data product it describes; so close to
  a vendor claim), a Houston practice of "only 1,800 square feet": "If we don't have the other
  colors on hand, they can quickly see them from the Gallery."
  (`work/pages/visionmonday.com/r3-vm-my-frame-gallery.txt`)
- PRESS, GlassesUSA's product chief (B8): "virtual try-on for SKUs not physically in store (we have
  ~20,000 SKUs; stores can't)".
- COMPANY, ZEISS, 4 Feb 2022 (`work/pages/www.zeiss.com/r3-zeiss-vto-background-2022.txt`): in-store
  try-on gives "a significantly expanded range of frames as there is no longer any need to keep the
  entire assortment physically in the store". (ZEISS's system uses a nine-camera device in the
  store: hardware.)
- Strength: two practice owners, one chain executive, one vendor. Medium; no number on lost sales.
- Addressed? Yes in part: in-store try-on of frames not in stock is sold by ZEISS, Fittingbox
  (search summary of its in-store page; not opened by me) and Frames Data's gallery.

### C5. Hygiene: frames touched by many faces

- COMPANY (professional body's own guidance), ABDO, UK, Covid recovery phase
  (`work/pages/www.abdo.org.uk/r3-abdo-covid-frames-guidance.txt`): "Sanitise frames before and after
  patients try them on"; "try to limit the amount of frames touched by narrowing down to three or
  four options to try on". "There is no peer-reviewed evidence on the effectiveness of any particular
  model of UVC on spectacles frames and covid-19."
- Strength: guidance from 2020 to 2021. JUDGEMENT: a real cost during Covid; not found by me as a
  complaint after 2022. Weak today.

### C6. In-store try-on mirrors and tablets: what stores say

- Positive, PRESS (Vision Monday, Vision Optique, Houston): "The teens love the ability to try
  frames on with their own phones"; out-of-town patients "really enjoyed being able to try-on
  frames remotely". Owner-reported, no numbers.
- From the vendor itself, COMPANY-written article in the UK optometry body's magazine, Fittingbox's
  vice president of marketing, 29 Dec 2017 (`work/pages/www.aop.org.uk/r3-aop-2017-virtual-tech-choose-specs.txt`):
  in-store results are "hard to measure when this technology is used in practice because it is
  reliant on the staff at the practice to utilise the tool". Same article: in-store try-on lets
  customers try "without taking their current ones off" and try frames "sold out of or not ... in
  stock". It also claims "increases customer conversion rate from 40% to 60%" online, citing only
  "Research tells us". Not used.
- Not found by me: independent data on in-store mirrors or kiosks (sales, use rate), or a store
  manager's complaint about them.

## D. Why investors fund virtual try-on, and the failures

Finished by 2026-12-10, 23:57. Pages read between 23:50 and 23:55.

### D1. Money into eyewear try-on: rounds, buyers and their stated reasons

| Date | Company | Deal | Amount | Who | Stated reason (quote) | Source, label |
|---|---|---|---|---|---|---|
| 26 Apr 2012 | Ditto (USA) | Funding round | $3 million | led by August Capital | Founder: "The reason we were so interested in eye wear was because we think it's so hard to do that online" | TechCrunch, PRESS |
| autumn 2014 | Ditto | Series A | $5 million | not named in the article | none given | TechCrunch, 16 Feb 2015, PRESS |
| Sep 2017 | Ditto | Minority stake | $1 million | Lenskart (an eyewear seller) | see `docs/02` 3.5 | PRESS (in `docs/02`) |
| 27 Nov 2018 | Fittingbox (France) | Capital increase, 20% stake | not disclosed ("Multi-Million") | Fielmann (eyewear chain, 700+ stores) | "FittingBox provides a 3D Try-On solution that is technologically superior to all relevant alternatives" (Fielmann Ventures CEO); aim: "Fielmann quality online" | Fielmann press release, COMPANY |
| Aug 2019 | Topology Eyewear (USA, custom-fit frames from a face scan) | Equity stake | not disclosed | New Look Vision Group (Canadian eyewear chain), with "exclusive rights to retail Topology products in Canada" | eyewear's "fit problem"; "all stock eyewear -- it was made for someone else" (founder) | FashionUnited, PRESS |
| 2021 | Fittingbox | Investor and board seat | not disclosed | JINS (Japanese eyewear chain) | not found by me | Fittingbox release of 18 Oct 2023, COMPANY |
| closed 27 Aug 2021, announced 7 Oct 2021 | Ditto | Acquisition | not disclosed | 1-800 Contacts (eyewear and lens seller) | "Our clients have been asking us for additional technology solutions for years" (Ditto co-founder) | 1-800 Contacts release, COMPANY |
| 28 Oct 2022 | Perfect Corp (Taiwan; beauty first, eyewear since 2018) | Listed on the New York Stock Exchange by merging with a listed shell company | equity value $1,010,000,000; $50,000,000 from private investors at $10 a share | shell company Provident | not read (company and wire pages refused) | Perfect Corp's US filing (F-1), COMPANY |
| 18 Oct 2023 | Ditto | Acquisition | not disclosed | Fittingbox; Ditto's former owner (parent of 1-800 Contacts) takes shares and a board seat in Fittingbox | "the largest customer portfolio in the digital eyewear industry" (Fittingbox CEO) | Fittingbox release, COMPANY |

Notes:
- Perfect Corp's own filing gives revenue of "$40.8 million in 2021"; against an equity value of
  $1,010 million that is 24.8 times revenue (computed by script). Of the shell company's 23,000,000
  public shares, only 1,348,797 stayed in; the rest were cashed out before the merger: 94.1%
  (computed by script from the filing's two numbers). JUDGEMENT: public investors did not want the
  shares at that price.
- Fittingbox's total money raised is given only by data sites (CB Insights: $2.9 million over 4
  rounds), which disagree with each other. NOT VERIFIED. Its earlier investors, per the Fielmann
  release: "Kreaxi and the LBO France venture fund".
- Topology's total raised: data sites give $4 million to $18 million. NOT VERIFIED. Whether it still
  operates: not found by me.

Try-on in general (not eyewear), for comparison:

| Date | Company | Deal | Amount | Who | Stated reason (quote) | Source |
|---|---|---|---|---|---|---|
| Mar 2018 | ModiFace (Canada, makeup try-on) | Acquisition | not disclosed | L'Oréal | to make "digital experiences" for L'Oréal's brands; "will fulfill its existing contracts with other companies" | Engadget, PRESS |
| 13 May 2021 | Zeekit (Israel, clothes) | Acquisition | not disclosed; Zeekit had raised "$16 million since 2014" | Walmart | founders' premise: reduce "returns due to non-fitting, non-flattering items" | TechCrunch, PRESS |
| Nov 2023 | Zelig (USA, luxury clothes) | Series A | $15 million at a $100 million valuation, "pre-revenue" | led by Hilco Global | "Zelig was founded by fashion experts with firsthand" knowledge (Hilco CEO) | TechCrunch, PRESS |
| Nov 2023 | mirrAR (India; jewellery first, also eyewear) | Strategic round | Rs 13 crore ($1.75 million) | led by Diaspark; Indian Angel Network and angels | data from clients "Tanishq and Titan"; "more than a million customers" a month | Inc42, PRESS |
| 15 May 2025 | Doji (USA, clothes, AI avatars) | Seed | $14 million | led by Thrive Capital | "diffusion models create an opportunity to build a 'virtual mirror'"; shopping made "fun" and social (Thrive partner) | TechCrunch, PRESS |
| 30 Oct 2025 | PointAI, formerly Try ND Buy (India, clothes) | Pre-Series A | Rs 47 crore ($5.3 million) | led by Yali Capital | claims render "within 1-2 seconds" at cost "up to 90% lower than popular GenAI-based alternatives" (company) | Inc42, PRESS |

Why investors fund this, as the evidence reads (JUDGEMENT, each point tied to the rows above):

1. In eyewear, the main money is strategic: eyewear sellers buy into try-on vendors (Lenskart in
   Ditto, Fielmann and JINS in Fittingbox, New Look Vision in Topology, 1-800 Contacts buying
   Ditto). Their stated reason is to bring their own quality and fit online and to control the
   technology. Venture money into eyewear try-on, where its size is known, is a few million dollars
   per round (Ditto $3 million and $5 million).
2. The reason given for eyewear specifically is that glasses are hard to buy online because fit is
   in millimetres (Ditto's founder 2012; GlassesUSA's product chief; Fielmann's "millimeter-exact").
3. Since 2023, general try-on money has moved to generative AI for clothes (Doji, Zelig, PointAI),
   sold on "fun", social sharing, and cheap fast rendering, not on accurate fit. Not found by me: a
   2024 to 2026 venture round for an eyewear-only try-on company.
4. Valuations are high on little revenue (Perfect Corp 24.8 times 2021 revenue; Zelig $100
   million "pre-revenue"), and public investors walked away from Perfect Corp's listing (94.1%
   cashed out).

### D2. Failures, pivots and cheap sales

| Company | What happened | Why, in their words or the source's | Source, label |
|---|---|---|---|
| Snap, AR Enterprise business (try-on and 3D for retailers) | Closed 27 Sep 2023, about 170 jobs, six months after launch | "it would take significant incremental investment"; web-based AR is "both technically complex and less-engaging for our customers"; "the advent of generative AI has made it easier for companies of all sizes to create try-on experiences ... and made it harder for us to differentiate" | Snap CEO's memo on Snap's newsroom, COMPANY |
| Ditto | Started as its own glasses shop (2012); tried a glasses subscription (2015); became a try-on supplier; sold to 1-800 Contacts (2021) and then to Fittingbox (2023), prices not disclosed | not stated | TechCrunch 2012 and 2015 (PRESS); releases 2021 and 2023 (COMPANY) |
| Zeekit | Bought by Walmart; its service to other retailers stopped | Walmart "will not continue to operate Zeekit's existing business" | TechCrunch 2021, PRESS |
| Wannaby (shoes, bags, watches try-on) | Bought by Farfetch in 2022; sold to Perfect Corp (announced 23 Dec 2024, closed Jan 2025), price not disclosed | Zacks: Farfetch paid "$30 million"; "We do not believe Perfect Cor[p]" paid near that; luxury market "fell on hard times" | Zacks Small Cap Research, 2025. Zacks says it is paid by the company it covers: treat as BLOG |
| Perfect Corp | Listed 2022; 94.1% of the shell company's public shares cashed out | see D1 | Perfect Corp's US filing, COMPANY |

JUDGEMENT: the failures show three things a new product must survive: (1) the web is hard (Snap
quit because web try-on is complex and less engaging); (2) generic try-on is easy to copy with
generative AI (Snap's own words), so the product needs what generative AI does not give: true
scale, live speed, and trust; (3) try-on companies are usually sold to an eyewear seller or a giant
for undisclosed sums, not floated.

Not found by me: an eyewear try-on company that closed outright with a public reason. Jeeliz's
glasses widget is marked "legacy" on GitHub (`docs/03`); why was not checked by me.

## What I could not check, and why

Sites that refused, and nothing else was tried on them:

| Site | What happened | What was lost |
|---|---|---|
| Reddit | robots.txt disallows | Shoppers' first-hand posts (the biggest gap) |
| Trustpilot | robots.txt disallows | Reviews of online glasses sellers |
| Quora | robots.txt disallows search; search engines gave no Quora page | Q&A posts |
| LinkedIn, X | need login; search engines gave no public post | Executives' and opticians' posts |
| Retail Dive, Retail TouchPoints, Business Wire, Eyecare Business, Optometric Management | HTTP 403 or bot check | Saks survey on uploading photos; Warby Parker ending Home Try-On; Perfect Corp's listing release; remake rates |
| Springer, second PubMed Central paper | bot check | Konarzewski and Reiner (eyewear try-on study); Jung and Chu 2024 (pupil distance study) |
| Ogletree, The Fashion Law, INVISION, EssilorLuxottica, Moodie Davitt, Perfect Corp site | SSL error from this PC (the script stops; no other route tried) | A second law-firm view; Louis Vuitton settlement; an EssilorLuxottica executive interview |
| Law360 | paywall after the first lines | Full reasoning of Clements v. Gunnar (Quarles' note was used instead) |
| The Ken | paywall | Lenskart's optometrist shortage as a stated risk |

Questions the work did not answer:

1. How often each shopper pain happens. I found specific posts but no rate. No survey measured
   how many shoppers give up on try-on because they cannot see without their glasses, or because
   the size looks wrong.
2. The return rate for glasses bought online, from any filing or study. Only vendor estimates
   with no named source.
3. A controlled test of eyewear try-on on sales or returns. Only vendor and company claims, and one
   dissertation abstract (University of Maryland, 2025) whose full text I did not read.
4. The cost and time to make one 3D frame model by hand, and what a large seller pays per year.
   Only one public price ($39 per frame, LessLens).
5. Measured load time or frame rate of any eyewear try-on on a cheap phone.
6. Whether a try-on that keeps face data on the phone is outside BIPA. Not checked.
7. Store side: a measured remake rate from wrong pupil distance or fitting height; minutes per
   customer spent choosing frames (a Jobson survey was seen only as a search summary); any
   independent result for in-store mirrors.
8. India: no shopper survey on online glasses; the only India store evidence is press on the
   optometrist shortage. Lenskart's prospectus was not opened.
9. Why Jeeliz's glasses widget became "legacy"; whether Topology still operates; the Ray-Ban.com
   settlement.

Files: every page I read is in `work/pages/<site>/r3-*.txt`; every request is in
`logs/fetch-log.csv`. Copies that came back refused, empty or wrong were deleted by 23:57 so they
are not mistaken for pages read (the log keeps each request): Springer, Retail Dive, PubMed Central
(Jung and Chu), Retail TouchPoints, Eyecare Business, Optometric Management, Business Wire, three
Review of Optometric Business 404s, an Insider Monkey transcript page with no transcript text, and
one Auglio 404 (wrong link, then read at the right link).
