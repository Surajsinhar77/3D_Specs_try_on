# Live 3D glasses try-on: the R&D report, with the evidence beside every statement

Written on 2026-12-11, from 08:00 (clock). Project folder: `E:\hare krishna\stratup\try-ON`.

## 0. What this is, and how to read it

**What it is.** The findings of the research and development (R&D) on live 3D try-on for
spectacles: seeing a frame on your own face through a phone or computer camera, live, without
wearing it. It covers the problem, the market, who failed, who won, who makes money, what
our own hands-on tests found, whom to target first, how to beat the existing companies, the
traps, what is still not known, what "4D" (3D + time) could solve (section 13), the idea of
taking the glasses off and on with the hand (section 14), and where builders struggled during
development (section 15). Nothing of our own product is built yet.
Every product
tested here is another company's. The only things of our own that were tested are the test
rig and its measuring method (on its own control pages with known answers, 17 of 18 checks
passed).

**How to read it.** Each statement is one short block: its number and the statement in bold,
then three lines under it:

- **Evidence:** the quote or the number itself, so you can see it without opening anything.
- **Source:** the web address and/or the copy saved in this folder, and the date it was read.
- **Checked:** whether a separate checker opened the source and confirmed it.

The number (for example 4.3) lets a later statement point back to it ("rests on 4.3"). Pages read for
the desk research were saved in `work/pages/<site>/`, each request logged in
`logs/fetch-log.csv`; a few were read through the assistant's own web reader and not saved
(each such row in `docs/05` says "WebFetch"). The hands-on tests are recorded as screenshots
and data in `results/rig/`.

Each statement starts with a label that says what kind of evidence stands behind it:

- **MEASURED**: A number from our own test rig (explained below)
- **SEEN**: Seen in our own screenshot during a hands-on test
- **COMPANY**: The company's (or organisation's) own page about itself. A claim, not a proven fact:
  "Fittingbox says ..."
- **FILING**: An official filing, for example to the US stock-market regulator (SEC)
- **PAPER**: A research paper or a peer-reviewed study
- **PRESS**: News, trade press, or a law firm's note on a court case
- **POST**: A review or post written by a shopper or a shop owner
- **JUDGEMENT**: Our reading of the evidence. It always names the rows it rests on

**Terms used, explained once.**

- *Test rig*: a rendered 3D head (a free 3D scan of a real man's head: bald, eyes closed, no
  hair) played into Chrome as a fake camera. So every product sees the same head making the
  same 35-second movement (still, turn 45 degrees each way, nod, tilt, near and far, a fast
  shake), and the position of each eye is known in every frame to about 1 px at rest (the
  mid-point of the eye's two corners, picked by eye on the scan; the eyes are closed, so at a
  45-degree turn the point lies about 5 px from the middle of the visible slit). No live
  person was filmed for the rig tests. Details: `scripts/rig/README.md`.
- *Checkers*: three separate AI agents (their verdicts are in `docs/05`, `docs/06` and
  `docs/08`) whose only job was to open the sources themselves and check the claims (each
  lists what it did not check). They did not trust the researchers.
- *Pupil distance (PD)*: the distance between the centres of the two pupils, in millimetres.
  Lenses are centred on it (a wrong value "may result in improper lens centering", Cureus
  2023), and try-on products use it to scale the frame on the face (row 2.3).
- *CODE*: a try-on vendor's name found inside a retailer's own web page code. It shows which
  try-on the page loads, not who wrote it.
- *Not found by us*: one or more searches found nothing. That is not proof that it does not
  exist.

**How the evidence was checked.**

**0.1** The desk research (company pages, press, filings, papers) was checked by the first checker:
`docs/02` whole, `docs/03` as of 23:40, `docs/04` as of 00:15, every claim carried into them from
the research files on specialists and on platforms and retailers (`docs/research/r1-...`, `r2-...`)
plus spot checks, and most of the numbers in the technical research file (`docs/research/r4-...`).
The rest of those two research files, and anything added to `docs/03` and `docs/04` later, was not
checked by it (`docs/05`, "What I did not check")
- **Evidence:** 213 confirmed on the page itself, 1 wrong, 17 partly right, 2 out of date, 14 not
  found by the checker, 15 cannot be checked (judgements or "not found" claims)
- **Source:** `docs/05-CLAIM-CHECK.md`, summary table (last updated 2026-12-11 00:28)
- **Checked:** this is the checker's own count

**0.2** The hands-on tests and measurements were checked by the second checker against the
screenshots and the raw data files; numbers were read back from the data files or recomputed with
its own scripts, except where a row says "not recomputed" or "not checkable"
- **Evidence:** 124 confirmed, 17 partly right, 10 overstated, 2 wrong, 5 not checkable (12 rounds,
  02:47 to 06:06)
- **Source:** `docs/06-HANDS-ON-CHECK.md`, "Totals", final 06:06
- **Checked:** this is the checker's own count

**0.3** What the checkers caught, and what was corrected (examples)
- **Evidence:** A rival's claim that GlassOn's price is "not public" was WRONG (its own listing
  shows prices). "Fittingbox is web only" was partly right (it has an iOS kit). "No controlled sales
  test found" became "one A/B test, reported only by the vendor". "Four" court dismissals became
  three. Early start-up times were taken from when a screenshot was asked for, not taken, so four
  products looked about twice as fast as they were. A claim that "tracking is no longer the hard
  part" was OVERSTATED and was rewritten
- **Source:** `docs/05-CLAIM-CHECK.md` (rows on GlassOn, "Web only", B2, B6);
  `docs/06-HANDS-ON-CHECK.md` ("What changed a conclusion", items 1 to 6)
- **Checked:** corrections re-read by the checkers, `docs/05` and `docs/06` final rounds

**Rules this report follows.** A fact a checker marked WRONG is not used. A fact marked partly
right or overstated is used only in the checker's corrected wording. A fact no checker looked
at is marked "not yet checked". Every limit stays in the same sentence as the fact ("one run",
"rough", "simulated slowdown", "judged by eye", "on one laptop", "vendor's claim").

**Limits of the whole work, stated first.**

- All hands-on tests ran on one laptop (Intel i7-1355U, built-in Intel graphics, no separate
  graphics card): the web tests in Chrome 159, Snap's tracker in its Lens Studio desktop
  tool. No phones and no real low-end devices were tested. Most products had one run.
- The test head has closed eyes and no hair, so size from the iris and hiding the frame's arm
  under hair could not be tested fairly.
- More than 20 sites fail at the start of the secure connection from this PC while other
  sites work, which looks like a filter on this network (among them Ray-Ban, Sunglass Hut,
  snapchat.com, Instagram, TikTok, perfectcorp.com, x.com).
- No shopper, seller or store manager was interviewed. Reddit and Trustpilot could not be
  read (their robots.txt files forbid it); Quora's robots.txt forbids its search, and search
  engines showed no Quora page; LinkedIn and X need a login.

Sources for this list: `docs/03-EXISTING-PRODUCTS.md` ("Limits of these tests"),
`docs/04-PAINS-AND-SOLUTION.md` ("The biggest gaps in the evidence"),
`docs/research/r3-pains-funding-posts.md` ("What I could not check").

## 1. The goal of the product

These are the owner's goals, set on 2026-12-10. They are goals, not facts. Section 10 turns
most of them into numbers that our test rig can check; scale to a billion users cannot be
checked on the rig.

**1.1** Goal: A live 3D spectacles try-on that is better than Fittingbox in five things:
reliability, scale, robustness, speed and low delay
- **The owner's words (as typed, 2026-12-10):** "we are going to make better reliable, scalable and
  robus and speed and low latency product then fittingbox" ... "we are making only prduct that is
  the goal"
- **Source:** `CLAUDE.md`, "The goal, in the owner's words"
- **Checked:** the owner's own words; nothing to check

**1.2** Goal: It runs on any user's computer, not tied to strong hardware (`CLAUDE.md` reads this as
any computer or phone, cheap ones included)
- **The owner's words (as typed, 2026-12-10):** "our application should work in any user pc ... not
  hardwar constraine that much good code"
- **Source:** `CLAUDE.md`, same section
- **Checked:** as above

**1.3** Goal: Our own trained model, at the scale of a billion users
- **The owner's words (as typed, 2026-12-10):** "will train our model and also 1billion user can
  user that like scale"
- **Source:** `CLAUDE.md`, same section
- **Checked:** as above

**1.4** Goal: Learn from every existing product's mistakes, by testing each one hands-on
- **The owner's words (as typed, 2026-12-10):** "we are going to learn from there mistakes. check
  all website test by yourself try by yourself"
- **Source:** `CLAUDE.md`, same section
- **Checked:** as above

## 2. The problem statement

What is wrong today, for shoppers, for the companies that sell glasses, and for stores. Then
the owner's three tests: is it painful, have existing products failed, is it worth money.

### 2a. Shoppers

**2.1** POST: shoppers say the virtual frame shows the wrong size
- **Evidence:** Zenni app review, 21 Oct 2025: "the virtual glasses are further down on my nose and
  look wider and bigger than the exact same glasses that are on my face". Another, 2023: "they are
  so big on my face no matter what I do"
- **Source:** https://apps.apple.com/us/app/zenni-try-on-buy-glasses/id1524212453?see-all=reviews
  (read 2026-12-10 23:40)
- **Checked:** CONFIRMED, docs/05

**2.2** COMPANY: a retailer admits its try-on does not show true size unless the shopper types a
pupil distance
- **Evidence:** Clearly: "Choosing 'Try without PD' will give you an idea of the style, but won't
  show an accurate representation of the size."
- **Source:** https://www.clearly.ca/thelook/?p=24086 (read 2026-12-10 23:44)
- **Checked:** CONFIRMED, docs/05

**2.3** COMPANY: Fittingbox (which calls itself "the world leader in virtual fitting") sizes the
frame by default from an average, not from the shopper's face
- **Evidence:** "General Pupillary Distance average statistics (default option)"
- **Source:** https://fittingbox.com/en/glasses-virtual-try-on/luna-virtual-try-on (read 2026-12-10
  23:50)
- **Checked:** CONFIRMED, docs/05

**2.4** COMPANY: Zenni, which runs Fittingbox, asks the shopper to hold a card to the forehead to
get the pupil distance
- **Evidence:** "hold a credit card-sized card against your forehead for reference"
- **Source:** https://www.zennioptical.com/help/frames-fitting/virtual-try-on (read 2026-12-10
  23:54)
- **Checked:** CONFIRMED, docs/05

**2.5** COMPANY: people who wear glasses must take them off and then cannot see the screen; sellers
built work-arounds
- **Evidence:** Eyebuydirect: "If you can't see yourself clearly, you can also record a short video
  of yourself". Clearly: "take off your glasses, record yourself for 5 seconds". Perfect Corp's own
  release: "If they take their glasses off, the screen turns blurry"
- **Source:** https://www.eyebuydirect.com/virtual-try-on (2026-12-10 23:59);
  https://www.clearly.ca/thelook/?p=24086;
  https://www.financialcontent.com/article/bizwire-2026-10-20-perfect-corp-launches-genai-powered-glasses-removal-letting-glasses-wearers-try-on-new-frames-without-taking-theirs-off
  (23:41)
- **Checked:** CONFIRMED, docs/05

**2.6** SEEN: Lenskart's website takes one still photo, not live video, and tells the shopper to
take the glasses off
- **Evidence:** Screen text: "FACE A LIGHT SOURCE, ALIGN YOUR FACE, TAKE OFF YOUR GLASSES, AND TUCK
  YOUR HAIR BEHIND YOUR EARS"; one button "TAKE PHOTO"; the same photo in every product tile
- **Source:** Our rig test `results/rig/survey/lenskart/sheet-photo.png` (2026-12-11, rendered
  head); also the owner's own screenshots `evidence/screenshots/2026-12-10/lenskart-web_01` to `_09`
  (not shared: they show a real face)
- **Checked:** CONFIRMED, docs/05 and docs/06

**2.7** PAPER: phone apps that measure pupil distance differ in accuracy
- **Evidence:** 44 people, all measured by one trained examiner in a clinic (not by shoppers at
  home): two apps (Eye Measure, Warby Parker) were off by 0.51 mm on average, a third (PDCheck AR)
  by 1.375 mm, against a digital pupilometer
- **Source:** https://pmc.ncbi.nlm.nih.gov/articles/PMC10389117/ (Cureus 2023; read 2026-12-10
  23:41)
- **Checked:** CONFIRMED, docs/05

**2.8** POST: a try-on that works only live stops a shopper choosing for someone else
- **Evidence:** Zenni removed photo try-on; the reviewer cannot choose for her fiancé "unless he's
  sitting right next to me"
- **Source:** Zenni App Store reviews (address in row 2.1)
- **Checked:** CONFIRMED, docs/05

**2.9** SEEN (judged by eye at screenshot size): no product we tested looked like a real photo
- **Evidence:** No product drew a shadow of the frame on the face in the demos we ran; lens
  reflections were a stock picture or a whitish glare. Fittingbox sells cast shadows only "for
  Premium Experience licenses", so its demo may not show them
- **Source:** Section 8 of this report (row 8.22)
- **Checked:** CONFIRMED for Fittingbox and Perfect Corp, docs/06; the rest judged by eye

### 2b. The companies that sell glasses (management)

**2.10** PRESS: a face-scanning try-on can bring a class action in the USA, and the legal risk rose
in 2024 and 2026
- **Evidence:** Illinois law (BIPA): "$1,000 per negligent violation and $5,000 per intentional or
  reckless violation". Three eyewear cases were dismissed 2020 to 2023 as health care; then an
  Illinois appeals court (Sep 2024) and the Seventh Circuit (10 Jul 2026) refused that defence for
  frame try-on, which the court called "aesthetic, not medical". Louis Vuitton argued Fittingbox,
  not it, ran the tool: "The court disagreed". A class of "over one hundred thousand" Amazon try-on
  users was upheld (17 Dec 2025)
- **Source:**
  https://www.quarles.com/newsroom/publications/seventh-circuit-narrows-bipa-healthcare-exemption
  (23:42);
  https://www.biometricupdate.com/202409/vto-tool-liability-defense-rejection-underscores-uncertainty-and-risk-in-bipa-litigation
  (23:42);
  https://www.afslaw.com/perspectives/alerts/biometric-privacy-class-actions-take-aim-virtual-try-retailers
  (23:43);
  https://blogs.duanemorris.com/classactiondefense/2025/12/30/seventh-circuit-affirms-certification-of-bipa-class-comprised-of-customers-who-used-amazons-virtual-try-on-tool/
  (23:43)
- **Checked:** CONFIRMED, docs/05 (with its correction: three dismissals, not four)

**2.11** COMPANY: the try-on vendor a seller depends on can be bought by a competing seller
- **Evidence:** Ditto (used by Lenskart and Zenni) was bought by 1-800 Contacts, itself a glasses
  and lens seller (Oct 2021), then by Fittingbox (Oct 2023). "The Fielmann Group and JINS have been
  investors and Board Members of Fittingbox since 2018 and 2021"; 1-800 Contacts' parent "will
  become a shareholder". "The co-founders will remain the largest shareholders"
- **Source:**
  https://www.prnewswire.com/news-releases/1-800-contacts-announces-acquisiton-of-leading-virtual-try-on-technology-company-ditto-301394928.html
  (23:47); https://fittingbox.com/en/resources/blog/fittingbox-acquires-ditto (23:38)
- **Checked:** CONFIRMED, docs/05

**2.12** COMPANY: sellers pay per 3D frame and per colour, and may not own the 3D models
- **Evidence:** LessLens: "More new frames: $39 each", "Each additional color: $9". Auglio: "New
  digital models produced by Auglio remain Auglio property"; access to a try-on "does not
  necessarily mean you possess its underlying 3D models"
- **Source:** https://apps.shopify.com/lesslens-virtual-try-on (23:46);
  https://auglio.com/en/news/article/112-how-to-switch-eyewear-virtual-try-on-providers (23:49)
- **Checked:** CONFIRMED, docs/05

**2.13** COMPANY: building the 3D catalogue is the main work (Fynd: "the real work"; more than 1,000
frames took a quarter)
- **Evidence:** Fynd (GlamAR's owner): "The real work is in building the 3D catalogue ... Converting
  more than a thousand Vision Express frames into production-ready 3D models within a quarter"
- **Source:** digitalterminal.in and technuter.com, 22-23 Sep 2026 (saved
  `work/pages/digitalterminal.in/`; read 2026-12-10 23:50)
- **Checked:** CONFIRMED, docs/05

**2.14** COMPANY: putting try-on inside the seller's own phone app is left to the seller
- **Evidence:** Fittingbox: "We do not offer personalized support for VTO integration on mobile apps
  (iOS or Android)"; its advice is a WebView (a browser window inside the app)
- **Source:**
  https://fittingbox.com/en/resources/help-center/do-you-offer-support-for-native-integration-mobile
  (23:38)
- **Checked:** CONFIRMED, docs/05

**2.15** COMPANY: Fittingbox itself lists slow loading and old or weak phones as failure points
- **Evidence:** Fittingbox: "recommended to have a minimum bandwidth of 4 Mbps"; a whole page "Why
  is VTO loading time too long?"; iOS 16.6 and older not supported; its removal checklist asks about
  "low battery", "power-saving mode" and "the device's age"
- **Source:** https://fittingbox.com/en/resources/help-center/vto-requirements and .../compatibility
  (23:32); .../faq-why-isnt-frame-removal-applied (23:36)
- **Checked:** CONFIRMED, docs/05. No shopper post on this could be opened (a MouthShut review was
  not reachable)

**2.16** PAPER: letting customers try frames physically cuts returns
- **Evidence:** Warby Parker data: showrooms "improve overall operational efficiency by increasing
  conversion in a sampling channel and by decreasing returns" (Management Science, April 2018)
- **Source:**
  https://mackinstitute.wharton.upenn.edu/2018/offline-showrooms-and-customer-migration-in-omni-channel-retail/
  (23:39)
- **Checked:** CONFIRMED, docs/05

**2.17** COMPANY: the effect of try-on on sales is reported only by the companies themselves (apart
from one 2025 University of Maryland dissertation, of which only the abstract was read)
- **Evidence:** Warby Parker: customers who see glasses on their face "are more likely to convert"
  (no number). One A/B test (try-on against no try-on; how visitors were split is not given),
  reported by the vendor: "Fielmann made an A/B testing ... testing 5 Million visited pages";
  sunglasses conversion "up to 3x"; users "twice more likely to book an appointment". Its method
  sits in a download we did not read
- **Source:** https://allmind.ai/earnings/event/bt_WRBY_2023_Q3 (23:46);
  https://fittingbox.com/en/resources/case-studies/in-store/fielmann-measures-impact-of-virtual-try-on
  (2026-12-11 00:06)
- **Checked:** CONFIRMED, docs/05 (corrected from "no controlled test found")

### 2c. Stores and their staff

**2.18** PRESS: trained staff are hard to hire (USA survey)
- **Evidence:** Vision Council, 206 US practices, first half of 2025: "72% of respondents noted
  persistent hiring challenges"; but "Staff retention actually improved by 8 percentage points"
- **Source:**
  https://glance.eyesoneyecare.com/stories/2025-08-27/new-tvc-survey-reveals-tariff-and-inflation-impact-on-ecps/
  (23:47)
- **Checked:** CONFIRMED, docs/05

**2.19** FILING: a listed glasses seller names the optician shortage as a business risk
- **Evidence:** Warby Parker: "Failure to recruit and retain optometrists, opticians, and other
  vision care professionals for our retail stores could materially adversely affect our business"
- **Source:** Annual report 2023,
  https://www.sec.gov/Archives/edgar/data/1504776/000150477624000006/wrby-20231231.htm (saved copy
  `work/pages/www.sec.gov/r3-sec-wrby-10k-2023.txt`, read 23:46)
- **Checked:** CONFIRMED, docs/05

**2.20** PRESS: India has far fewer eye-care professionals than it needs
- **Evidence:** "India currently has only 42,000 primary eye care professionals, while the estimated
  requirement exceeds 1.25 lakh" (125,000)
- **Source:**
  https://www.hrkatha.com/news/learning-development/lenskart-virohan-to-collaborate-bridge-gap-in-indias-eyecare-workforce/
  (23:55); press citing a paper we did not open
- **Checked:** CONFIRMED, docs/05

**2.21** COMPANY (the UK regulator's own survey): not enough time per patient, and pressure to sell
- **Evidence:** 3,798 replies: "48 per cent ... insufficient to provide safe patient care"; "33 per
  cent said they felt under pressure to sell certain types of glasses or contact lenses that will
  earn more money"
- **Source:**
  https://optical.org/resource/goc-research-reveals-impacts-of-commercial-pressures-on-optical-professionals-and-launches-thematic-review.html
  (23:47)
- **Checked:** CONFIRMED, docs/05

**2.22** COMPANY: measuring by hand is slow enough that a large seller built a tool for it
- **Evidence:** Warby Parker: a tool that "automates optical measurements that previously required
  time consuming manual processes"
- **Source:** allmind.ai Q3 2023 call (address in row 2.17)
- **Checked:** CONFIRMED, docs/05

**2.23** PRESS and COMPANY: a store cannot stock every frame
- **Evidence:** A practice owner: "roughly 1,600 frames"; "cash is tied up". GlassesUSA's product
  chief: "we have ~20,000 SKUs; stores can't". ZEISS sells in-store try-on so there is "no longer
  any need to keep the entire assortment physically in the store" (its system uses a nine-camera
  device: hardware)
- **Source:**
  https://independentstrong.reviewob.com/index.php/2026/05/06/from-inventory-burden-to-bespoke-edge-a-one-of-one-optical-model/
  (23:47); https://www.noibu.com/blog/podcast/glassesusa-guy-haimovitch-ecommerce-innovation
  (23:50);
  https://www.zeiss.com/vision-care/int/about-us/newsroom/news-overview/2022/background-article-zeiss-virtual-try-on.html
  (23:49)
- **Checked:** CONFIRMED, docs/05

**2.24** COMPANY: Fittingbox itself says the effect of try-on in a store is hard to measure
- **Evidence:** Fittingbox's marketing head (2017): "hard to measure ... because it is reliant on
  the staff at the practice to utilise the tool"
- **Source:**
  https://www.aop.org.uk/ot/features/2017/12/29/how-do-i-use-virtual-technology-to-help-patients-choose-spectacles
  (23:49)
- **Checked:** CONFIRMED, docs/05

### 2d. Against the problem: where the evidence is weak

**2.25** PRESS (survey): most prescription glasses are still bought in a store, and online buyers
are not unhappy on average
- **Evidence:** Vision Council, 121,288 US adults, 2022 to 2023: "85% of prescription eyeglasses are
  bought in person"; online buyers "are more likely to recommend their retailer"; "Half of those who
  bought glasses online said their next purchase would be in person"
- **Source:**
  https://www.healio.com/news/optometry/20240321/survey-shows-most-optical-products-purchased-in-store
  (23:41)
- **Checked:** CONFIRMED, docs/05

**2.26** POST: two complaints are not a rate
- **Evidence:** The same Zenni page that holds the complaints in row 2.1 shows 263K ratings
- **Source:** Address in row 2.1
- **Checked:** CONFIRMED, docs/05

**2.27** Not found by us: an independent controlled test of eyewear try-on on sales or returns; a
published return rate for glasses bought online; how often each shopper pain happens; any post by a
store manager or optician
- **Evidence:** Searches and filings read (Warby Parker's annual report has no return rate)
- **Source:** `docs/04-PAINS-AND-SOLUTION.md` ("The biggest gaps");
  `docs/research/r3-pains-funding-posts.md` ("Questions the work did not answer")
- **Checked:** not found by the research; a checker cannot confirm a "not found" (docs/05)

### 2e. The owner's three tests

**2.28** Test: Is it painful?
- **Our answer (judgement):** **Likely for sellers, on documented risks and costs, but no seller was
  asked how much they hurt**: the legal risk (2.10), a vendor bought by a rival seller (2.11),
  paying per frame without owning the models (2.12), the 3D catalogue as the main work (2.13).
  **Real for shoppers, but how often is not known**: wrong size (2.1 to 2.4), glasses wearers (2.5,
  2.6), live-only (2.8); few posts (2.26). **Stores** are short of staff (2.18 to 2.21), but nothing
  measures how much try-on would help them (2.24)
- **Rests on rows:** 2.1 to 2.26

**2.29** Test: Have existing products failed to solve it?
- **Our answer (judgement):** **Partly.** Live tracking itself works in many products (section 8).
  What is not solved: true size from an ordinary camera (2.2 to 2.4), glasses wearers (2.5, 2.6),
  looking like a photo (2.9), slow start and weak devices (2.15, section 8), consent and the law
  (2.10, section 4). Fittingbox dropped the glasses during a fast shake (two shakes a second) on our
  rendered head, on one laptop (4.15)
- **Rests on rows:** 2.2 to 2.15, sections 4 and 8

**2.30** Test: Is it commercially worth solving?
- **Our answer (judgement):** **Not proven.** For: large chains pay for try-on and buy into vendors
  (2.11, sections 5 and 6). Against: no independent proof that try-on raises sales (2.17, 2.27);
  most glasses are bought in a store (2.25); Snap left this business (section 4); what a seller
  would pay us is not known, because no seller was asked (section 12)
- **Rests on rows:** 2.11, 2.17, 2.25, 2.27, sections 4 to 6

## 3. What exists today: a short market map

### 3a. The kinds of supplier

**3.1** COMPANY (a vendor's own map, used only for the grouping): the market splits into eyewear
specialists, cross-category platforms and developer kits
- **Evidence:** Auglio: "eyewear-specialist platforms (Auglio, Fittingbox, GlassOn), cross-category
  platforms (Perfect Corp), and SDK / custom development platforms (Banuba)". Its claims about
  rivals are a rival's claims; one was wrong (row 0.3)
- **Source:** https://auglio.com/en/best-virtual-try-on-eyewear-2026 (read 2026-12-11 00:00)
- **Checked:** CONFIRMED as Auglio's words, docs/05

**3.2** Eyewear specialists (glasses try-on is their main product)
- **Evidence:** Fittingbox (France, founded 2006; owns Ditto since 2023), Auglio (Slovakia), GlassOn
  (Vietnam), Jeeliz (France), Acep TryLive (France, sold to opticians), and small Shopify apps
  (VirtualTry, GlassFace, LessLens, TryOnMe, Eye Fit, Stillsweb). KiXR (Bengaluru) started in
  eyewear in 2019 and is now cross-category
- **Source:** `docs/research/r1-eyewear-specialists-and-open-source.md`;
  `docs/research/r2-platforms-india-retailers.md` 2.4
- **Checked:** Fittingbox facts CONFIRMED, docs/05; the rest from the research files

**3.3** Cross-category platforms (glasses are one category of several)
- **Evidence:** Perfect Corp (Taiwan; beauty first), Camweara (Bengaluru; jewellery first:
  "Unlimited users for jewelry, eyewear"), GlamAR (Fynd, India; also skin analysis and furniture),
  mirrAR (jewellery first), Kivisense (France and China), Zakeke (a product customiser with a try-on
  add-on)
- **Source:** camweara.com/pricing (2026-12-11 00:11); glamar.io (2026-12-10 23:50);
  `docs/research/r2-platforms-india-retailers.md` 1.1 to 2.3
- **Checked:** Camweara and GlamAR CONFIRMED, docs/05; the rest not yet checked

**3.4** Developer kits (the buyer builds the try-on)
- **Evidence:** Banuba (Dubai and Cyprus), DeepAR and its ShopAR (London; owned by Zalando since
  2025), Snap's Lens Studio and Camera Kit (free, with Snap's approval), Visage Technologies (its
  site is blocked here: not verified)
- **Source:** `docs/research/r2-platforms-india-retailers.md` 1.2 to 1.5
- **Checked:** Snap CONFIRMED, docs/05; the rest not yet checked

**3.5** Free code
- **Evidence:** Google's MediaPipe face model (Apache 2.0, "478 3D facial landmarks", runs in a
  browser) finds and follows the face only; WebAR.rocks.face (MIT) also has a glasses demo, but no
  lenses, shadows, true size or 3D frames of its own. The Jeeliz widget is "legacy" and under a
  commercial licence; glassarview was last changed in 2022 (4.10)
- **Source:** https://ai.google.dev/edge/mediapipe/solutions/vision/face_landmarker (2026-12-11
  00:09); https://github.com/WebAR-rocks/WebAR.rocks.face (00:25)
- **Checked:** CONFIRMED, docs/05

**3.6** Retailers' own try-on
- **Evidence:** Warby Parker (built in-house), EssilorLuxottica's "Virtual Mirror" (Clearly,
  Glasses.com), Lenskart (its own script on Google's free face model; one photo on its website),
  Amazon (its own engine, phone app only)
- **Source:** rows 5.6 to 5.8, 2.6, 10.16
- **Checked:** CONFIRMED, docs/05 and docs/06

**3.7** The big platforms
- **Evidence:** Snap: a free kit, no retail service since 2023. Meta: brand effects shut 2025.
  TikTok: brand-made effects only. Pinterest: no glasses. Google: "accessories aren't supported".
  Apple: a platform; true face depth needs its Face ID camera
- **Source:** row 8.21; `docs/research/r7-snapchat-and-big-platforms.md` Part 2
- **Checked:** Snap and Amazon CONFIRMED; the others desk findings, not tested

**3.8** Agencies that build try-on to order
- **Evidence:** SpikeSecure (Coimbatore): "Web try-on widget – ₹4–10 lakh", "8–10 weeks"
- **Source:** https://spikesecure.com/ar-virtual-try-on-development/eyewear/ (2026-12-10 23:50)
- **Checked:** CONFIRMED, docs/05

### 3b. Who powers which retailer

**3.9** Retailer: Zenni (USA)
- **Try-on inside:** Fittingbox
- **Evidence:** CODE ("fittingBox.modal"); SEEN in our test
- **Source:** row 5.2
- **Checked:** CONFIRMED, docs/05 and docs/06

**3.10** Retailer: Mister Spex (Germany)
- **Try-on inside:** Fittingbox (earlier Ditto)
- **Evidence:** CODE ("fittingboxApiKey", "ditto-try-on-pg"); "FITTINGBOX" on its camera view
- **Source:** row 5.2
- **Checked:** CONFIRMED, docs/05 and docs/06

**3.11** Retailer: Specsavers (UK and other countries)
- **Try-on inside:** Fittingbox
- **Evidence:** Its director on Fittingbox's site; SEEN in our test (back light)
- **Source:** rows 5.1, 4.19
- **Checked:** CONFIRMED, docs/05

**3.12** Retailer: SmartBuyGlasses
- **Try-on inside:** Fittingbox (earlier a recorded try-on)
- **Evidence:** COMPANY of Fittingbox, client quoted; not tested by us
- **Source:** row 4.5
- **Checked:** CONFIRMED, docs/08

**3.13** Retailer: GlassesUSA (USA)
- **Try-on inside:** Perfect Corp
- **Evidence:** Its own consent text names Perfect Corp
- **Source:** row 5.5
- **Checked:** CONFIRMED, docs/06

**3.14** Retailer: Zoff (Japan)
- **Try-on inside:** Auglio
- **Evidence:** CODE ("auglio-tryon-btn"); SEEN
- **Source:** row 5.12
- **Checked:** CONFIRMED, docs/05 and docs/06

**3.15** Retailer: Owndays (Singapore site)
- **Try-on inside:** GlassOn on one page (SEEN); Lenskart's script in the code of another page
- **Evidence:** "GlassOn" on the window edge; CODE
  "static.lenskart.com/media/desktop/web_tryon/lk_aronhome_1.js"
- **Source:** row 5.11; www.owndays.com/sg/en/ (2026-12-11 00:25)
- **Checked:** CONFIRMED, docs/05 and docs/06

**3.16** Retailer: Vision Express India
- **Try-on inside:** GlamAR
- **Evidence:** CODE, PRESS, SEEN
- **Source:** row 5.10
- **Checked:** CONFIRMED, docs/05 and docs/06

**3.17** Retailer: Clearly, Glasses.com
- **Try-on inside:** EssilorLuxottica's "Virtual Mirror", loaded from the group's own domain (who
  wrote it is not shown)
- **Evidence:** CODE
- **Source:** row 5.7
- **Checked:** CONFIRMED, docs/05

**3.18** Retailer: Warby Parker
- **Try-on inside:** its own
- **Evidence:** PRESS; SEEN
- **Source:** row 5.6
- **Checked:** CONFIRMED, docs/05 and docs/06

**3.19** Retailer: Lenskart (website)
- **Try-on inside:** its own script on Google's MediaPipe
- **Evidence:** CODE ("@mediapipe/face_mesh@0.4"); photo mode SEEN
- **Source:** rows 2.6, 10.16
- **Checked:** CONFIRMED, docs/05 and docs/06

**3.20** Retailer: Amazon
- **Try-on inside:** its own engine; 3D frames from the brands or certified makers (Fittingbox is
  one)
- **Evidence:** COMPANY
- **Source:** rows 5.3, 5.8
- **Checked:** CONFIRMED, docs/08

**3.21** Retailer: EyeBuyDirect, Titan Eye+
- **Try-on inside:** not shown
- **Evidence:** Not found by us (no vendor name in EyeBuyDirect's page code; Titan Eye+'s site is
  blocked here)
- **Source:** `docs/research/r2-platforms-india-retailers.md` 3.9, 3.15
- **Checked:** a "not found"

**What the map shows (JUDGEMENT).** Some of the biggest sellers run their own (Warby Parker,
EssilorLuxottica's sites, Amazon: 3.6, 3.17 to 3.20); other large chains and online sellers buy,
mostly Fittingbox (Specsavers, Zenni, Mister Spex, Fielmann: 3.9 to 3.12, 2.17); cheap platforms
fill the bottom (6.6, 6.7); Snap and Meta stepped back from serving shops (3.7). A new product
sells first to the sellers who buy, or must be so much better that big sellers stop building.
Rests on rows 2.17, 3.6 to 3.20, 6.6, 6.7.

## 4. Who failed, where, and why

Every failure found, each with its evidence. "Why" is given in the company's own words where
it said why; where it did not, the row says so.

### 4a. Companies and platforms that left, shrank, rolled back, or were sold

**4.1** COMPANY: Snap closed its try-on business for retailers (its "AR Enterprise" unit) on 27 Sep
2023
- **Evidence:** "We have made the difficult decision to wind down our AR Enterprise business";
  "approximately 170 team members will no longer work at Snap". Its free developer kit (Camera Kit)
  stayed
- **Why it failed:** Snap's own words: it "would take significant incremental investment"; web AR
  "is both technically complex and less-engaging for our customers"; "the advent of generative AI
  has made it easier for companies of all sizes to create try-on experiences for their customers and
  made it harder for us to differentiate our offering"
- **Source:** https://newsroom.snap.com/ar-enterprise-strategic-review (read 2026-12-10 23:46; full
  quotes re-read in the saved copy `work/pages/newsroom.snap.com/r2-snap-ares-review.txt`)
- **Checked:** CONFIRMED, docs/05

**4.2** PRESS: Snap had bought Vertebrae, a company that made 3D models of products for brands, in
July 2021
- **Evidence:** "Snap Inc has bought up Vertebrae, a tech business that helps brands create 3D
  models of their products"
- **Why it failed:** Not stated. Whether Vertebrae's work sat in the unit closed in 2023 is not
  shown
- **Source:** Inside Retail Asia, 20 Jul 2021 (saved
  `work/pages/insideretail.asia/r2-insideretail-snap-vertebrae.txt`, read 2026-12-10 23:49)
- **Checked:** CONFIRMED, docs/08

**4.3** COMPANY: Meta shut down all brand-made and creator-made AR effects on Instagram and Facebook
on 14 Jan 2025
- **Evidence:** "we have made the decision to shut down Meta Spark's platform of third party tools
  and content, effective Tuesday, January 14, 2025"; effects "built by third parties, including
  brands ... will no longer be available". A glasses try-on of Meta's own: not found by us
- **Why it failed:** Meta's words: "part of our larger efforts to prioritize the products we believe
  will best serve the future needs of our consumers and business customers alike"
- **Source:** https://spark.meta.com/blog/meta-spark-announcement/ (notice dated 27 Aug 2024;
  re-read 2026-12-11 08:03, saved `work/pages/spark.meta.com/r8-meta-spark-announcement.txt`)
- **Checked:** CONFIRMED, docs/08

**4.4** COMPANY: Fittingbox rolled back its automatic true-size feature in July 2025, and until
December 2026 its size feature asked for the shopper's gender
- **Evidence:** "Temporarly rolled back Automatic size guarantee feature due to performance issues
  on user detection" (version 10.10.4, July 2025); version 11.5 (Dec 2026): "A simpler experience,
  without requiring gender selection"
- **Why it failed:** Its own words: "performance issues on user detection". By default it sizes from
  "General Pupillary Distance average statistics" (row 2.3)
- **Source:** https://fittingbox.com/en/resources/help-center/changelogs and .../release-notes (read
  2026-12-10 23:39)
- **Checked:** CONFIRMED, docs/05

**4.5** PRESS and COMPANY: Ditto (USA), an early try-on company, was sold twice, and ditto.com now
belongs to an unrelated company. It began in 2012 also selling glasses itself; its try-on was
recorded, not live
- **Evidence:** Bought by 1-800 Contacts (Oct 2021), then by Fittingbox (18 Oct 2023), prices not
  disclosed. How it worked (Inc42, 2017): it "records the user's face from multiple angles ... they
  can swipe on the image to turn the head". Today ditto.com is "Ditto - Resilient Edge Device
  Connectivity", another company
- **Why it failed:** Not stated by Ditto. JUDGEMENT: a recorded (not live) try-on sold alone did not
  stand on its own; a Fittingbox client later moved "from our legacy recorded Virtual Try-On
  technology to Fittingbox's live Virtual Try-On" (SmartBuyGlasses, on Fittingbox's site)
- **Source:** Releases (rows 2.11); https://techcrunch.com (26 Apr 2012, Ditto $3 million round);
  inc42.com (26 Sep 2017); ditto.com (read 2026-12-11 00:25);
  https://fittingbox.com/en/resources/case-studies/e-retailers/smartbuyglasses-about-glasses-virtual-try-on
  (23:58)
- **Checked:** CONFIRMED, docs/05 (sales, Inc42, ditto.com); the SmartBuyGlasses quote CONFIRMED,
  docs/08

**4.6** PRESS: Warby Parker pulled its first website try-on soon after launch, and in 2019
relaunched it only on iPhone X and later, in its iPhone app
- **Evidence:** "attempted to implement a virtual try-on feature on its website, but pulled the
  feature shortly after it debuted"; "only available to users on the Warby Parker iOS app on an
  iPhone X or later"
- **Why it failed:** Its e-commerce director: "getting fit right ... was a technical challenge that
  required a bunch of revisions"; and "getting 3D artists to digital render them and lots of
  revisions" for each frame
- **Source:**
  https://techcrunch.com/2019/02/04/warby-parker-dips-into-ar-with-the-launch-of-virtual-try-on
  (read 2026-12-10 23:54)
- **Checked:** "iPhone X or later" CONFIRMED, docs/05; the "pulled" quote CONFIRMED, docs/08

**4.7** COMPANY: Threekit, named in vendor lists as a try-on rival, no longer offers try-on
- **Evidence:** Its home page and its old "immersive-shopping-suite" address both show "AI-Native
  CPQ for Manufacturers"; no "try-on" text
- **Why it failed:** Not stated
- **Source:** threekit.com (saved `work/pages/www.threekit.com/r2-threekit-home.txt`, 2026-12-10
  23:49)
- **Checked:** CANNOT BE CHECKED (a "no longer" claim), docs/05: the page is consistent with it

**4.8** PRESS: Walmart bought Zeekit (clothes try-on) in 2021 and stopped its service to other
retailers
- **Evidence:** "Walmart will not continue to operate Zeekit's existing business"
- **Why it failed:** Bought for the buyer's own use
- **Source:**
  https://techcrunch.com/2021/05/13/walmart-acquires-virtual-clothing-try-on-startup-zeekit/ (23:53)
- **Checked:** CONFIRMED, docs/05

**4.9** FILING and COMPANY: Perfect Corp, a stock-market-listed try-on company, lost ground with
brand customers and is being taken private
- **Evidence:** Listed in 2022 at an equity value of $1,010,000,000 on 2021 revenue of $40.8 million
  (24.8 times); only 1,348,797 of 23,000,000 public shares stayed in (94.1% cashed out). Brand
  customers paying over $50,000 a year: 113 (June 2026) against 139 (June 2025). Agreed on 10 Jul
  2026 to be taken private at US$2.00 a share
- **Why it failed:** Its own words: "primarily due to customer downgrades in service subscription
  spending"; app subscribers fell from 960,000 to 820,000, "attributable to the increased
  competition"
- **Source:** US filing (F-1)
  https://www.sec.gov/Archives/edgar/data/1899830/000110465922112496/tm2227810-1_f1.htm (23:52);
  https://finviz.com/news/372586/perfect-corp-reports-unaudited-financial-results-for-the-three-months-and-six-months-ended-june-30-2026
  (23:40);
  https://www.financialcontent.com/article/bizwire-2026-7-10-perfect-corp-enters-into-a-definitive-agreement-for-a-going-private-transaction
  (23:41)
- **Checked:** CONFIRMED, docs/05 (F-1 figures, 139 to 113, going private); the subscriber quote
  re-read by the writer in the saved copy. Whether the going-private deal has closed: not checked

**4.10** COMPANY: the free code for glasses try-on is old or abandoned
- **Evidence:** The Jeeliz glasses widget: "WARNING: This repository (Jeeliz VTO widget) is for our
  legacy solution", under a "Jeeliz VTO commercial software license" (so not free for products).
  glassarview: last change 7 Nov 2022
- **Why it failed:** Not stated by the makers. What is still maintained and free: Google MediaPipe
  finds and follows the face only; WebAR.rocks.face (MIT licence) also has a glasses demo, but no
  lenses, no shadows, no frame scale from the real face and no 3D frames of its own
- **Source:** https://github.com/jeeliz/jeelizGlassesVTOWidget (2026-12-11 00:00); glassarview
  commit feed (00:25); `docs/research/r1-eyewear-specialists-and-open-source.md`, "Free and
  open-source code"
- **Checked:** CONFIRMED, docs/05

**4.11** COMPANY: small glasses try-on apps leave the Shopify App Store
- **Evidence:** metadome.ai, "TryOnMe Glasses Eyewear Try On" (NexusMedia) and "Geenee Glasses
  Virtual Try-On": "This app is not currently available on the Shopify App Store"
- **Why it failed:** Not stated
- **Source:** apps.shopify.com listings (saved `work/pages/apps.shopify.com/r2-shopify-metadome.txt`
  and the copies named `r1-shopify-*` in the same folder, 2026-12-10)
- **Checked:** CONFIRMED, docs/08

**4.12** POST: shop owners' one-star reviews are mostly about the service around the try-on (it
disappears from products, 3D files not handed over), and one says it does not work
- **Evidence:** Auglio's one-star reviews on Shopify: try-on "disappeared" from published products;
  "they stop providing asset files" (the 3D files the shop paid for); "Doesnt work!" (Nov 2026).
  Auglio's own help centre has whole articles on "Missing Virtual Try-On"
- **Why it failed:** The shops' words above; Auglio's help page: live mode fails without a secure
  (https) site or without a side photo of the frame
- **Source:** https://apps.shopify.com/magic-mirror-fashion-optics-jewelry/reviews?ratings%5B%5D=1
  (2026-12-10); https://auglio.com/en/knowledge-base/article/8-the-live-mode-doesnt-work
- **Checked:** not yet checked

**4.13** COMPANY: a vendor offers to hide the end of the frame's arms because they go wrong on some
heads
- **Evidence:** Zakeke: "Selecting the "Hidden" mode allows you to hide the final part of the
  glasses temples arms ... prevents any possible issues with temples being incorrectly positioned
  behind the ears on different head shapes"
- **Why it failed:** Its own words: "different head shapes"
- **Source:** Zakeke help centre, updated 17 Nov 2026 (saved
  `work/pages/zakeke.zendesk.com/r2-zakeke-help-vto-3d.txt`, 2026-12-10 23:48)
- **Checked:** CONFIRMED, docs/08

**4.14** COMPANY: removing the shopper's own glasses from the picture fails in named cases, by the
makers' own words
- **Evidence:** Fittingbox: fails "especially rimless frames" or when "not facing the camera
  directly". Perfect Corp on its old method: "a faint outline of the old frame, smudged skin, or a
  distorted eye area, and it struggles with thick frames, tinted lenses, and lens glare". Snap:
  removal "currently will target regular glasses (not shaded)"
- **Why it failed:** The makers' own words, quoted left
- **Source:** Fittingbox help (row 2.15); Perfect Corp release (row 2.5); developers.snap.com Lens
  Studio eyewear template (2026-12-11 00:12)
- **Checked:** CONFIRMED, docs/05

### 4b. Failures seen in our own hands-on tests

All on one laptop, in Chrome, with the rendered head (section 0). Most products had one run.

**4.15** MEASURED and SEEN (rendered head, one laptop): Fittingbox loses the glasses on a fast head
shake (two shakes a second): on its own demo in all four lights, and in front light inside Zenni
(drops and flickers for about 4 s) and Mister Spex
- **Evidence:** Glasses missing in 67% to 83% of the shake pictures, gone 2.9 to 3.4 s each time,
  back only when the head is still (three runs). In back light it had not come back 6 s after the
  shake (one run). Auglio, DeepAR ShopAR, Jeeliz and Warby Parker kept the glasses through the same
  shake
- **Why it failed:** Not known from outside. What we measured: it shows 15 pictures a second (every
  second camera frame) and holds the picture back about 2 frames (row 8.25). Its own release notes
  (Dec 2023): "adjusted the time frame during which we try to recover the face tracking when it is
  temporarily lost"
- **Source:** `docs/research/r6-measurements.md` sections 8 and 10;
  `docs/research/r5-hands-on-every-product.md` sections 1, 20, 26, 29 and "Other light"; screenshots
  `results/rig/survey/fittingbox/`, `results/rig/survey/lights/fittingbox.png`
- **Checked:** CONFIRMED, docs/06 (Specsavers part NOT CHECKABLE: its frame code could not be read)

**4.16** SEEN: GlassOn's own demo store never drew a frame in 44 s, and showed no error
- **Evidence:** 55 pictures of the head through the whole movement, no frame drawn
- **Why it failed:** Not shown. The same engine did work inside Owndays' Singapore site (row 5.11),
  so the failure is in its demo store, not its tracking
- **Source:** `results/rig/survey/glasson/sheet-front2.png` (2026-12-11)
- **Checked:** CONFIRMED, docs/06

**4.17** SEEN: TryOnMe (a Shopify app) showed "allow permissions" although the camera was allowed
- **Evidence:** After we lowered its camera request inside the page it worked, as a flat 2D frame
  with no arms
- **Why it failed:** The research agent read in the page that it asks for at least 1280x720 at 24
  frames a second (not saved to a file), so the cause is NOT CHECKABLE
- **Source:** `docs/research/r5-hands-on-every-product.md` section 14; `results/rig/survey/tryonme/`
- **Checked:** the message is in the screenshots; the cause NOT CHECKABLE, docs/06

**4.18** SEEN: KiXR drew no glasses at normal distance in 44 s; glasses came only after "Scan your
Face" with the face close; the screen went dark ("LOST FOCUS?") on turns
- **Evidence:** No glasses in any of 56 pictures at normal distance; "Scan your Face" button only at
  the nearest part of the movement
- **Why it failed:** Not shown on its pages
- **Source:** `results/rig/survey/kixr/sheet-start.png`, `sheet-rest.png`
- **Checked:** CONFIRMED, docs/06

**4.19** SEEN: at Specsavers (Fittingbox inside, with its glasses-removal step), in back light, the
face showed as a smeared double copy with the glasses on the nose and mouth for several seconds;
about 27 s from "Let's go!" to glasses on the eyes
- **Evidence:** Broken pictures at 25.7 s and 28.9 s; normal from 33.7 s
- **Why it failed:** Judged by eye: the face copy taken during its scan seemed to be laid back in
  the wrong place. One run, back light only
- **Source:** `results/rig/survey/specsavers/sheet-prompt.png` (2026-12-11 04:14 to 04:19)
- **Checked:** NOT CHECKABLE in full, docs/06 (frame code not readable in its pictures)

**4.20** SEEN: consent is missing at some products, and one product starts before consent is given
- **Evidence:** No privacy notice before the camera at Camweara, DeepAR ShopAR, Jeeliz, Mister Spex
  and Perfect Corp's demo. Warby Parker ran the camera and drew glasses behind its consent box
  before the box was ticked
- **Why it failed:** Not stated by the companies. It matters because of row 2.10
- **Source:** `results/rig/survey/camweara/sheet-open.png`;
  `results/rig/survey/warbyparker/front/b55_t044009.jpg`;
  `docs/research/r5-hands-on-every-product.md` summary table
- **Checked:** CONFIRMED, docs/06 (Camweara, Mister Spex, Perfect Corp, Warby Parker); ShopAR and
  Jeeliz from the research file, not separately checked

**4.21** Banuba's glasses try-on could not be tested
- **Evidence:** The research agent read in the page code that its "TRY ONLINE" link opens a lipstick
  demo with photo upload (not saved), and a page error ("Failed to fetch") was logged during the
  test
- **Why it failed:** Not shown
- **Source:** `results/rig/survey/banuba/`; `docs/research/skipped-and-why.md` (02:04)
- **Checked:** NOT CHECKABLE, docs/06 (the link target was not saved)

**What the failures teach (JUDGEMENT).** (1) Snap closed its paid try-on unit for retailers,
saying web try-on is complex, needs significant investment, and generative AI made it hard to
stand out (4.1); it kept its free kit (6.11). Meta shut all third-party AR effects, brands'
included (4.3). For Snap at least, selling try-on to shops was not worth the cost, which is a
warning for us too. (2) Even Fittingbox, which says it has more than 4,000 clients
(5.3), has not solved true size from an ordinary camera (4.4, 2.3). (3) Recorded and phone-only try-on gave way to live web
try-on (4.5, 4.6). (4) Small vendors and free projects die or are bought (4.5, 4.7, 4.8, 4.10,
4.11), so a seller's dependence on a vendor is a real risk (2.11). (5) Many failures are silent
or around the tracker, not in it: a demo that never draws, a wrong error message, no consent,
service that breaks (4.12, 4.16 to 4.21). (6) In our tests, fast head moves are where
Fittingbox drops the glasses (4.15; rendered head, one laptop).

## 5. Who won, where, and why

"Won the market" (who is chosen, used and paid) is kept apart from "did well in our tests".
They are not the same companies.

### 5a. Won the market

**5.1** COMPANY (the client's own words, on the vendor's page): Specsavers chose Fittingbox for its
glasses-removal tool, after a side-by-side test in one country
- **Evidence:** Specsavers' director: "when you're a prescription wearer and you have glasses, you
  see yourself blurry ... now Fittingbox have the removal tool"; "we tested the performance side by
  side, not only with the previous performance of the old tool but also against the other markets".
  His "the only provider of this removal tool" is his claim: Perfect Corp and Snap also remove
  glasses (row 4.14)
- **Source:**
  https://fittingbox.com/en/resources/case-studies/e-retailers/specsavers-about-glasses-virtual-try-on
  (read 2026-12-10 23:56)
- **Checked:** CONFIRMED, docs/05

**5.2** CODE and SEEN: Fittingbox's engine runs inside the sites of Zenni, Mister Spex and
Specsavers
- **Evidence:** Zenni's help page code: "fittingBox.modal..."; Mister Spex's code:
  "fittingboxApiKey", and "FITTINGBOX" written on its camera view in our test; Specsavers ran it in
  our test (back light)
- **Source:** https://www.zennioptical.com/help/frames-fitting/virtual-try-on (23:54);
  misterspex.de/brillen/ (2026-12-11 00:25); `results/rig/survey/misterspex/sheet-front2.png`;
  `results/rig/survey/specsavers/`
- **Checked:** CONFIRMED, docs/05 and docs/06

**5.3** COMPANY: Fittingbox calls itself "the world leader in eyewear virtual try-on", and gives
these figures
- **Evidence:** "more than 4,000 clients worldwide and 10 million users each month"; "more than 160
  employees"; "more than 195,000+ references including more than 1,200 brands" in 3D; 88,000 new 3D
  frames a year; "307 Million Virtual Try-Ons in 2025"; in June 2025 "the first eyewear specialist
  to be certified by Amazon as a trusted 3D content provider"
- **Source:** Its FAQ, product page and 20-year page (fittingbox.com, read 2026-12-10 23:48 to
  23:54); https://fittingbox.com/en/resources/blog/fittingboxs-2025-wrapped (23:39); Amazon page
  saved `work/pages/fittingbox.com/r2-fittingbox-amazon-certified.txt`
- **Checked:** 4,000, 160, 195,000 and 88,000 CONFIRMED, docs/05; 307 million and the Amazon
  certificate CONFIRMED, docs/08

**5.4** COMPANY: eyewear chains bought into Fittingbox
- **Evidence:** Fielmann, 27 Nov 2018: a capital increase for "a 20% equity ownership stake", saying
  Fittingbox "provides a 3D Try-On solution that is technologically superior to all relevant
  alternatives". JINS (Japan) investor and board member since 2021; 1-800 Contacts' parent a
  shareholder since 2023
- **Source:**
  https://www.fielmann-group.com/en/news/detail/fielmann-announces-multi-million-investment-in-augmented-reality-leader-fittingbox/
  (23:51); Ditto release (row 2.11)
- **Checked:** CONFIRMED, docs/05

**5.5** SEEN (its own consent text) and COMPANY: Perfect Corp's engine runs GlassesUSA's try-on;
Perfect Corp also names Tom Ford Fashion
- **Evidence:** GlassesUSA consent: "GlassesUSA's VTO Tool is owned and operated by Perfect Corp.
  ("Perfect"), a third-party". Perfect Corp release (2 Dec 2025): Tom Ford sunglasses "in real time
  using any standard web browser"
- **Source:** `results/rig/survey/glassesusa/front/b03` (2026-12-11);
  https://www.financialcontent.com/article/bizwire-2025-12-2-perfect-corp-partners-with-tom-ford-fashion-to-deliver-ultra-realistic-3d-virtual-try-on-for-luxury-eyewear-redefining-the-digital-shopping-experience
  (23:41)
- **Checked:** GlassesUSA CONFIRMED, docs/06; Tom Ford CONFIRMED, docs/08

**5.6** PRESS, COMPANY and SEEN: Warby Parker built its own try-on, runs it live on its website, and
says it helps sales
- **Evidence:** 2019: "The technology Warby Parker built uses a proprietary algorithm". 2023 call:
  "if e-commerce, customers see a pair of glasses on their face, they are more likely to convert"
  (no number). Live on its website in our tests
- **Source:** TechCrunch 2019 (row 4.6); allmind.ai (row 2.17); `results/rig/survey/warbyparker/`
- **Checked:** CONFIRMED, docs/05 and docs/06

**5.7** CODE: EssilorLuxottica's Clearly and Glasses.com sites load the same try-on, "Virtual
Mirror", from the group's own domain
- **Evidence:** "vmmv.luxottica.com/v/5.6/index.umd.js". Who wrote it is not shown; Ray-Ban's site
  could not be opened from this PC
- **Source:** https://www.clearly.ca/en-ca/c/virtual-mirror (23:57); glasses.com (2026-12-11 00:25)
- **Checked:** CONFIRMED, docs/05

**5.8** COMPANY: Amazon runs its own glasses try-on and gives it free to sellers, in its phone app
only
- **Evidence:** "There is no cost for adding 3D models and augmented reality to your Amazon product
  listings"; options appear "on the Amazon shopping app". Our test of amazon.co.uk: a QR code and
  "Currently only available on our IOS shopping app"
- **Source:** sell.amazon.com/tools/3d-ar (2026-12-11 00:25);
  `results/rig/platforms/amazon/01_uk_virtualtryon.png`
- **Checked:** CONFIRMED, docs/05 and docs/06

**5.9** COMPANY (Snap's figure, 2022): Zenni's glasses lenses inside Snapchat were used widely and
paid back as advertising
- **Evidence:** "Zenni Optical's AR lenses, which used our true-to-size eyewear Lens technology,
  have been tried on over 60 million times by Snapchatters and drove a 42% higher return on ad spend
  compared to Lenses without." How a "try-on" is counted is not said
- **Source:** https://newsroom.snap.com/sps2022arshopping (read 2026-12-11 02:29)
- **Checked:** CONFIRMED, docs/08

**5.10** CODE, PRESS and SEEN: an Indian platform runs a large Indian chain's try-on
- **Evidence:** Vision Express India loads a script named "GlamAR Try on" (GlamAR belongs to Fynd;
  Reliance agreed in 2019 to take an 87.6% stake; today's share not checked). Press: about "3,900+
  virtual try-on interactions" since launch. Our test: glasses 13.4 to 14.0 s after "TRY-ON" (rough,
  one run)
- **Source:** www.visionexpress.in (2026-12-10 23:51); digitalterminal.in (row 2.13); yourstory.com
  (5 Aug 2019); `results/rig/survey/visionexpress/sheet-all.png`
- **Checked:** CONFIRMED, docs/05 and docs/06

**5.11** SEEN: GlassOn's engine runs inside Owndays' Singapore site
- **Evidence:** "GlassOn" on the window edge; glasses 24.9 to 25.9 s after the click (rough, one
  run)
- **Source:** `results/rig/survey/owndays/later/b00_t000248.jpg` (2026-12-11 03:25 to 03:30)
- **Checked:** CONFIRMED, docs/06

**5.12** CODE and SEEN: Auglio's engine runs inside Zoff (Japan)
- **Evidence:** Zoff's code: "auglio-tryon-btn". Our test: it works, but glasses came 39.1 to 39.4 s
  after the click (one run, made while another test was using the laptop)
- **Source:** zoff.co.jp/shop/ (2026-12-11 00:25); `results/rig/survey/zoff/`
- **Checked:** CONFIRMED, docs/05 and docs/06 (with that caution)

**5.13** PRESS: in South Korea a glasses shop was built around live try-on and linked to offline
optical shops
- **Evidence:** Rounz: contracts with "more than 430 optical shops in 8 months"; cumulative app
  sales "누적 매출 250억원" (over 25 billion won), Nov 2022
- **Source:** https://news.mtn.co.kr/news-detail/2022110709322675930 (read 2026-12-10)
- **Checked:** CONFIRMED, docs/08

**Why these won (JUDGEMENT).** The winners in the market did not win on tracking alone.
Fittingbox won at least one big chain (Specsavers) with glasses removal tested side by side
(5.1); it claims 195,000 frames in 3D (5.3); and a part-owner, Fielmann, is also its client
(5.4, 2.17). Warby Parker built its own (5.6), Amazon runs its own (5.8), and EssilorLuxottica
loads one from its own domain (5.7). Snap's success with Zenni was advertising inside its own
app (5.9). Rests on rows 2.17, 5.1 to 5.9.

### 5b. Did well in our tests (one laptop, Chrome, rendered head; mostly one run)

**5.14** MEASURED (one run each): six products showed about 30 pictures a second with less delay
than Fittingbox
- **Evidence:** Auglio, DeepAR ShopAR, Warby Parker, Acep TryLive, WebAR.rocks and VirtualTry:
  picture held back 0.3 to 1.7 frames. Fittingbox: 15 a second, 2.2 to 2.4 frames. Jeeliz: 30 a
  second but 2.19 frames, about the same as Fittingbox
- **Source:** `docs/research/r6-measurements.md` sections 9 and 10
- **Checked:** CONFIRMED, docs/06 (Jeeliz exception added by the checker)

**5.15** MEASURED and SEEN: several products kept the glasses through the fast shake that Fittingbox
drops
- **Evidence:** Auglio, ShopAR, Jeeliz, Warby Parker: 0% missing (measured). GlassFace, LessLens,
  VirtualTry and Camweara also held it in screenshots
- **Source:** `docs/research/r6-measurements.md` section 9;
  `docs/research/r5-hands-on-every-product.md` "Learned" 2
- **Checked:** CONFIRMED, docs/06

**5.16** MEASURED: the smallest placement errors on turns and nods were Fittingbox's, Warby Parker's
and TryLive's (among the products whose placement could be measured; not WebAR.rocks or VirtualTry)
- **Evidence:** Turn / nod error in camera pixels (the eyes 70 px apart): Fittingbox 1.3-2.2 /
  0.8-1.4; Warby Parker 2.0 / 1.4; TryLive 1.6 / 1.3, but TryLive tracked for only about 10 s
- **Source:** `docs/research/r6-measurements.md` sections 8 and 9
- **Checked:** PARTLY RIGHT in the summary, docs/06: the TryLive caveat is kept here

**5.17** MEASURED and SEEN: the lightest and fastest starts
- **Evidence:** Jeeliz: glasses 2.9 s from the click, 7.2 MB downloaded; ShopAR 6.6 MB. TryLive
  showed glasses 1.1 to 2.0 s after "TRY ON" in one run, but a loading circle for 34.6 s in the
  measured run
- **Source:** `docs/research/r6-measurements.md` section 9;
  `docs/research/r5-hands-on-every-product.md` section 17
- **Checked:** CONFIRMED, docs/06

**5.18** SEEN: Snap's face tracker held a stand-in frame across the eyes in all four lights
- **Evidence:** 96 of 96 captures (front, dim, side, back). This was Snap's native tracker in its
  desktop tool, its best case, not its web case; Snap's own eyewear template could not be downloaded
  here (network block)
- **Source:** `results/rig/snap/ls/front/sheet-front.png`, `ls/sheet-3lights.png`;
  `docs/research/r7-snapchat-and-big-platforms.md` 1.1b
- **Checked:** CONFIRMED, docs/06

**5.19** SEEN: every one of the ten products run in dim, side and back light held the head once it
had started
- **Evidence:** Light changed mostly the start time. Judged on every 4th picture, so a drop under
  about 3 s could be missed; differences of a few seconds are inside the run-to-run spread
- **Source:** `docs/research/r5-hands-on-every-product.md` "Other light";
  `results/rig/survey/lights/`
- **Checked:** CONFIRMED, docs/06 (with the spread caveat, round 6)

**What this means (JUDGEMENT).** In our tests (one laptop, rendered head, mostly one run)
smaller products showed more pictures a second with less delay and kept the glasses in the
fast shake (5.14, 5.15), yet Fittingbox is the one big chains chose (5.1 to 5.4). So better
tracking alone has not been what buyers chose on. It must come with what at least one buyer chose Fittingbox for (glasses
removal, 5.1) and what Fittingbox brings at scale (a large frame library by its own count, 5.3;
chains as part-owners, 5.4). Rests on rows 5.1 to 5.4, 5.14, 5.15.

## 6. Who is still making money, and why

Only what has evidence. Where revenue is not public, the row says so.

**6.1** COMPANY (its results release): Perfect Corp's revenue is flat and its growth comes from
consumer apps, not from brands
- **Evidence:** Revenue $16.3 million (April to June 2026, "remaining stable"), $34.3 million in the
  first half (+5.9%); net income $1.3 million in the quarter and $3.6 million in the half, but an
  operating loss of $0.1 million in the quarter. Growth came from "YouCam mobile app and web
  subscriptions, supported by growing popularity among consumers for Generative AI technologies";
  licensing revenue fell 25.3%. The release does not split out glasses try-on
- **Source:**
  https://finviz.com/news/372586/perfect-corp-reports-unaudited-financial-results-for-the-three-months-and-six-months-ended-june-30-2026
  (read 2026-12-10 23:40; saved `work/pages/finviz.com/r2-finviz-perfectcorp-q2-2026.txt`)
- **Checked:** CONFIRMED, docs/08 (with the operating loss added); the customer count CONFIRMED,
  docs/05

**6.2** COMPANY: Perfect Corp's public price for glasses try-on is high for a small shop
- **Evidence:** Shopify: about $379 a month for 100 products, about $569 for 300
- **Source:** apps.shopify.com, YouCam listing (2026-12-10 23:49)
- **Checked:** CONFIRMED, docs/05

**6.3** COMPANY: Fittingbox's revenue is not public; its prices for small shops are, and its best
features are paid options
- **Evidence:** Not public. Shopify: $59, $99, $199 a month for 10, 50, 200 products and 500, 1,500,
  3,500 unique users a month; large clients "Request a free demo, a free quote". Making a 3D frame:
  "from €9 to €250 per frame depending on the level of quality". Live mode needs "a license with
  Live Mode enabled"; shadows only "for Premium Experience licenses"; "Premium Positioning" and
  "Premium Hosting" are extra modules
- **Source:** Shopify listing (23:49); offer page (23:53);
  https://fittingbox.com/en/digital-frames/3d-digitization (2026-12-11 00:17); help centre
  (2026-12-10 23:32 to 23:59); Luna page (row 2.3)
- **Checked:** CONFIRMED, docs/05 (prices, licence options)

**6.4** COMPANY and PRESS: Fittingbox's known outside owners are eyewear chains, not venture funds
- **Evidence:** Fielmann's 20% (2018), JINS (2021), 1-800 Contacts' parent (2023); "The co-founders
  will remain the largest shareholders"; in 2021 the early venture funds sold out (Vision Monday, 22
  Sep 2021). What it raised is not verified: CB Insights says $2.9 million; other figures were seen
  only in search results
- **Source:** Rows 5.4 and 2.11; CB Insights figure in
  `docs/research/r1-eyewear-specialists-and-open-source.md`; Vision Monday, 22 Sep 2021
  (`docs/research/r1-eyewear-specialists-and-open-source.md`)
- **Checked:** stakes CONFIRMED, docs/05; the amounts raised NOT VERIFIED

**6.5** FILING: Warby Parker, which built its own try-on, sells glasses with large revenue but lost
money in 2023
- **Evidence:** "our net revenue increased 12.0% from $598.1 million for the year ended December 31,
  2022 to $669.8 million for the year ended December 31, 2023"; "a net loss of $63.2 million"
  (2023), $110.4 million (2022). Newer years not read by us
- **Source:** Annual report 2023 (address in row 2.19; saved copy read again 2026-12-11 08:01)
- **Checked:** CONFIRMED, docs/08

**6.6** COMPANY: the cheap end is cheap: an Indian platform sells live glasses try-on from $990 a
year for 300 products, and lists pupil-distance measurement on its demo page (which plan includes it
is not shown)
- **Evidence:** Camweara (Bengaluru): "$990/ Year" for 300 products; "$2400/ Year" for 3,000; "For
  eyewear, 2 USD/model will be charged" for each 3D frame. Its revenue: not public
- **Source:** camweara.com/pricing (2026-12-11 00:11);
  `work/pages/camweara.com/r2-camweara-demos.txt` (pupil distance on the demo page)
- **Checked:** $990 CONFIRMED, docs/05; the rest from the same saved page, not separately checked

**6.7** COMPANY: more public prices at the low end
- **Evidence:** Auglio on Shopify: about $49, $119 and $369 a month; full 3D models "start at
  $35/SKU". Banuba: $99 a month for 1,000 try-ons up to $799 for 15,000 (priced by use, not by
  frames). Jeeliz: "$299 / month, 150 active products". Three new Shopify glasses apps were listed
  between 26 Oct and 7 Dec 2026 (Stillsweb, GlassFace, LessLens), with lowest paid plans of about
  $29 to $99 a month (counted by the writer from the listing dates in the research table)
- **Source:** apps.shopify.com Auglio listing (2026-12-11 00:12); Banuba glasses page and Jeeliz
  page (`docs/research/r2-platforms-india-retailers.md` 1.2;
  `docs/research/r1-eyewear-specialists-and-open-source.md`)
- **Checked:** Auglio's $35 CONFIRMED, docs/05; the other prices CONFIRMED, docs/08

**6.8** COMPANY: Indian vendors make big claims but name no clients and publish no revenue
- **Evidence:** KiXR: "70,000+ 3D eyewear models", "50Mn+ VTO sessions in eyewear alone", "Market
  leader in India"; no clients named on the pages read
- **Source:** kiksarvr.com/eyewear/Virtual-Try-On-For-Eyewear.html (2026-12-10 23:50)
- **Checked:** CONFIRMED that the claims are on its page, docs/05 (the claims themselves are not
  checked)

**6.9** PRESS: small rounds and sales, not big ones, in try-on firms near eyewear
- **Evidence:** mirrAR (jewellery first): Rs 13 crore ($1.75 million), Nov 2023. Banuba: total
  funding $12 million (2018). DeepAR: bought by Zalando in April 2025 for "producing 3D assets at
  scale", price not given. Ditto: $3 million in 2012
- **Source:** inc42.com (2026-12-11 00:21); TechCrunch 26 Nov 2018 and Retail Gazette 7 Apr 2025
  (saved in `work/pages/`); techcrunch.com 2012 (row 4.5)
- **Checked:** mirrAR and Ditto CONFIRMED, docs/05; Banuba and DeepAR CONFIRMED, docs/08

**6.10** PRESS: new venture money goes to generative-AI try-on for clothes, not to eyewear
- **Evidence:** Doji: "$14 million seed round" (May 2025). Zelig: "$15 million in Series A funding
  that values the pre-revenue company at $100 million" (Nov 2023). PointAI: "INR 47 Cr ($5.3 Mn)"
  (Oct 2025). A 2024 to 2026 venture round for an eyewear-only try-on company: not found by us
- **Source:** techcrunch.com and inc42.com (2026-12-11 00:21 to 00:22)
- **Checked:** CONFIRMED, docs/05 (the "not found" cannot be checked)

**6.11** COMPANY: the platforms give glasses try-on away
- **Evidence:** Snap: Lens Studio and Camera Kit let brands deploy try-on "completely free of
  charge" (access needs Snap's approval). Amazon: free to sellers (row 5.8)
- **Source:** ar.snap.com guide, 26 Feb 2026 (saved
  `work/pages/ar.snap.com/r7-snap-guide-web-ar.txt`, read 2026-12-11); row 5.8
- **Checked:** Snap CONFIRMED, docs/08; Amazon CONFIRMED, docs/05

**Who makes money, and why (JUDGEMENT).** (1) The large money we can see is in selling
glasses (6.5); what chains pay their part-owned vendor is not public (6.3, 6.4, 5.4). (2) Perfect
Corp, a listed try-on company, grows mainly through consumer apps ("primarily driven by" YouCam subscriptions) and lost brand customers (6.1,
4.9). (3) The low end is cheap
and crowded (6.6, 6.7), so price alone will not win. (4) Snap and Amazon give it away (6.11), so
the paid market is the seller's own website, app and stores. (5) Fittingbox's revenue is not
public, so the size of this market cannot be stated from evidence (6.3). Rests on the rows
named.

## 7. Why frontier AI models (Claude, GPT, Gemini) have not replaced live try-on

This section comes from a separate research file, `docs/research/r9-frontier-models-vs-live-tryon.md`
(written 2026-12-11, 07:57 to 08:17), merged here whole so that the evidence is in this report.
Its statement numbers carry an F in front (F1.1 is that file's row 1.1); where a statement's own
text names other rows (for example "rows 1.1 to 1.11"), it means the F-statements of this
section. Each block has its own "Label" line. Model names are those on the companies' pages on 2026-12-11; they
change often. OUR ARITHMETIC means arithmetic done here, shown in full, on numbers from other rows.

### 7.0 The answer in short (JUDGEMENT, each row names the F-rows it rests on)

The owner asked: "why claude and gpt like frontier model till not unable to replace that". The
short answer (JUDGEMENT, from the F-rows below): the frontier labs' live models are made for voice and
take at most one picture a second, Claude makes no pictures, and their picture models make one
picture per request. On five counts their own documents show the gap: speed, exact product, true
size, cost per shopper, and where the face goes. Generative AI does help in parts of try-on, and a
start-up now sells live generative try-on, so the gap is not permanent.

**S1** Speed. Live try-on needs a new picture every 33 ms; today's products show glasses about 0.1 s
after the camera; the work runs on the shopper's own device (Google's face models take about 3 ms a
picture on a phone, F1.4; the products' own time per picture was not measured). The frontier labs'
live models take at most 1 picture a second (Gemini Live; Google itself calls it unsuitable for
fast-changing video) or no video (OpenAI's gpt-realtime-2.1 and GPT-Live: "Video: Not supported";
for Claude no video input was found by us, and it takes only the first frame of an animation), and
they answer in voice or text, not pictures. Their picture models take one request per picture:
Google's fastest aims at under 2 seconds, OpenAI says up to 2 minutes
- **Rests on rows:** F1.1 to F1.11, F1.14, F1.15, F2.1 to F2.3
- **Label:** JUDGEMENT
- **Checked:** see the rows named

**S2** Output. Claude cannot make or edit pictures at all ("an image understanding model only").
OpenAI's and Google's picture models can edit a face photo using a product photo, so still-photo
try-on is possible, and a free consumer glasses try-on already runs on GPT Image 2, with frames
described in words, not a shop's real frame. None of their live models outputs pictures
- **Rests on rows:** F2.1 to F2.9, F7.2
- **Label:** JUDGEMENT
- **Checked:** see the rows named

**S3** Exact product. No maker promises that a generated picture keeps an exact product. OpenAI
lists keeping "brand elements" consistent and placing elements "precisely" as limitations; research
on generative try-on reports lost logos, printed text and small structures, and more loss at faster
settings; the live start-up says its live model "may struggle" with accessories. A 3D try-on draws
the same product model in every picture
- **Rests on rows:** F3.1 to F3.11, F3.10a
- **Label:** JUDGEMENT
- **Checked:** see the rows named

**S4** True size. A picture alone does not tell how big a face is; real size needs a measurement
(iris size plus the camera's focal length, about 4 to 5% error; or a depth camera). No input for
such a measurement was found in the picture models' documents, and exact placement is not promised
- **Rests on rows:** F4.1 to F4.8
- **Label:** JUDGEMENT
- **Checked:** see the rows named

**S5** Cost. Generating 30 pictures a second at list prices costs about $10.80 to $108 per
shopper-minute (OpenAI's cheapest picture to Google's try-on model; $379.80 at OpenAI's high
quality), and $1.20 a minute on the start-up's live model, against about $0.00037 for sending a 3D
try-on's files once (not counting making a 3D model of each frame, €9 to €250 a frame, or what 3D
vendors charge shops, e.g. Fittingbox $59 a month for up to 500 users). At a billion one-minute
sessions that is from $1.2 billion (the start-up) to $60.5 billion (Google's cheapest picture model)
for the pictures alone. Google's try-on model also allows only 50 requests a minute by default,
one-36th of one live shopper
- **Rests on rows:** F5.1 to F5.12, F5.5a, F5.7a
- **Label:** OUR ARITHMETIC and JUDGEMENT
- **Checked:** see the rows named

**S6** Privacy. Generative try-on must send the face picture, or the live face video, to the model
maker's servers (OpenAI's logs may keep it up to 30 days by default; Google's free tier lets people
read it). Eyewear sellers are being sued over try-on under Illinois' face-data law, the medical
defence has weakened (2026), and the shop can be sued even when a vendor runs the tool. An on-device
3D try-on can keep the face on the phone
- **Rests on rows:** F6.1 to F6.11, F6.10a
- **Label:** JUDGEMENT
- **Checked:** see the rows named

**S7** Where generative AI does help today: removing the shopper's own glasses in the live picture
(Perfect Corp's feature; Google research at 27.68 pictures a second (measured on still face images,
hardware not named)), making 3D frame models from one or two product photos (Banuba's claim;
research that works only for template-like frames), and still-photo try-on (Google for clothes;
Dreamina for glasses)
- **Rests on rows:** F7.1 to F7.9
- **Label:** JUDGEMENT
- **Checked:** see the rows named

**S8** The threat. Snap closed its paid try-on business for shops (it still gives brands a free kit)
partly because generative AI made try-on easy for everyone, and a start-up already sells live
generative try-on at a claimed 30 pictures a second. So looking good or being live is not enough to
win. A new product must win where the evidence shows generative AI falls short today: live on the
shopper's own device, the exact real frame, true size, near-zero cost per shopper at a billion
users, and the face kept on the device. It should also use generative AI where it helps (glasses
removal, making 3D models)
- **Rests on rows:** F8.1 to F8.4, F1.12a
- **Label:** JUDGEMENT
- **Checked:** see the rows named

### 7.1 Speed: can a frontier model take live camera video and give back a picture in time?

What live try-on needs, first (rows 1.1 to 1.4), then what the frontier models' own documents say
(1.5 to 1.12), then a start-up and a research system for comparison (1.12a, 1.13), then the
comparison (1.14, 1.15).

**F1.1** A webcam or phone camera at 30 frames a second gives a new picture every 33 ms
- **Evidence:** 1000 ms / 30 = 33.3 ms per frame
- **Source:** arithmetic
- **Label:** OUR ARITHMETIC
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F1.2** Today's live glasses try-on shows the glasses about a tenth of a second after the camera
took the picture, on an ordinary laptop with no separate graphics card
- **Evidence:** Fittingbox: "Camera to glasses on screen: about 0.10 to 0.11 s"; seven other
  products show their camera picture 11 to 73 ms behind a plain video of the same camera, at 30
  pictures a second, with the glasses trailing by 0.12 to 1.38 frames where it could be measured
- **Source:** `docs/03-EXISTING-PRODUCTS.md`, "Measured numbers (r6)"; read 2026-12-11
- **Label:** MEASURED
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F1.3** Finding the face and its 3D surface on the phone itself is very fast
- **Evidence:** "super-realtime inference speed on mobile GPUs (100-1000+ FPS, depending on the
  device and model variant)" (Google's Face Mesh paper)
- **Source:** https://arxiv.org/abs/1907.06724; read by r4 2026-12-10;
  `work/pages/arxiv.org/r4-arxiv-1907.06724-facemesh.txt`
- **Label:** PAPER
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F1.4** Google's face finder runs in about 3 ms on a Pixel 6 phone's CPU (7.4 ms on its GPU),
Google's own figure
- **Evidence:** BlazeFace short range: "CPU 2.94ms GPU 7.41ms" (Pixel 6)
- **Source:** https://ai.google.dev/edge/mediapipe/solutions/vision/face_detector; read by r4;
  `work/pages/ai.google.dev/r4-mediapipe-face-detector-guide.txt`, line 191
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F1.5** Google's live model (Gemini Live API) takes video at most one picture a second
- **Evidence:** "Video frames are sent as individual images (e.g., JPEG or PNG) at a specific frame
  rate (max 1 frame per second)."
- **Source:** https://ai.google.dev/gemini-api/docs/live-guide; read 2026-12-11 07:59;
  `work/pages/ai.google.dev/r9-gemini-api-live-guide.txt`, line 240
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F1.6** Google itself says this makes the Live API unfit for fast-changing video
- **Evidence:** "supports video frames input at 1 frame per second (FPS). Recommended input: native
  768x768 resolution at 1 FPS." ... "Note that this specification makes the Live API unsuitable for
  use cases that require analyzing fast-changing video, such as play-by-play in high-speed sports."
- **Source:** https://firebase.google.com/docs/ai-logic/live-api/limits-and-specs; read 2026-12-11
  07:58; `work/pages/firebase.google.com/r9-firebase-live-api-limits.txt`, lines 549 to 556. Same 1
  FPS on Google Cloud:
  https://docs.cloud.google.com/vertex-ai/generative-ai/docs/live-api/send-audio-video-streams,
  `work/pages/docs.cloud.google.com/r9-vertex-live-api-send-video.txt`, lines 1146 to 1148 (its
  sample code: "# 4. Wait 1 second (1 FPS)")
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F1.7** Google's live model answers in speech or text, not in pictures
- **Evidence:** "Input: text, images (not PDFs), audio, video / Output: text (transcription) and
  audio (streaming)"; "The native audio models only support `AUDIO response modality."
- **Source:** Firebase page above, lines 487 to 488; Gemini live guide above, line 596
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F1.8** OpenAI's current realtime model does not take video, and answers in text and speech only
- **Evidence:** gpt-realtime-2.1: "Input Text, Audio, Image / Output Text, Audio"; "Image: Input
  only"; "Video: Not supported"
- **Source:** https://developers.openai.com/api/docs/models/gpt-realtime-2.1; read 2026-12-11 08:00;
  `work/pages/developers.openai.com/r9-openai-gpt-realtime-2.1-model.txt`, lines 813 to 863. The
  Realtime guide calls it a way to "Build a speech-to-speech voice agent"
  (`r9-openai-realtime-guide.txt`, line 808)
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F1.9** OpenAI's newest live model takes neither pictures nor video
- **Evidence:** GPT-Live-1.1: "Full-duplex voice model for multilingual conversations."; "Image: Not
  supported"; "Video: Not supported"
- **Source:** https://developers.openai.com/api/docs/models/gpt-live-1.1; read 2026-12-11 07:59;
  `work/pages/developers.openai.com/r9-openai-gpt-live-1.1-model.txt`, lines 807 to 836
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F1.10** OpenAI's picture-making models can take up to two minutes per picture
- **Evidence:** "Latency: Complex prompts may take up to 2 minutes to process." (in "Limitations").
  A typical time per picture is not given on the page (not found by me)
- **Source:** https://developers.openai.com/api/docs/guides/image-generation; read 2026-12-11 08:00;
  `work/pages/developers.openai.com/r9-openai-image-generation-guide.txt`, line 5760
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F1.11** Google's picture-making models ("Nano Banana") can take minutes for big pictures; Google's
fastest one aims at under 2 seconds a picture
- **Evidence:** "Complex multi-layer decompositions, as well as 4K and 8K outputs at the high
  thinking level, can take several minutes. Configure a client timeout of 300 seconds or higher."
  Fastest model, Nano Banana 2 Lite: "By targeting a sub-2 second latency ... this model enables
  high-volume interactive developer use cases and real-time consumer applications"; "Sub-2 second
  end-to-end latency"; only "1024px (1K)" pictures (Google's target and claim)
- **Source:** https://ai.google.dev/gemini-api/docs/image-generation; read 2026-12-11 08:00;
  `work/pages/ai.google.dev/r9-gemini-api-image-generation.txt`, line 1488. Fastest model:
  https://ai.google.dev/gemini-api/docs/models/gemini-3.1-flash-lite-image; read 08:15;
  `work/pages/ai.google.dev/r9-gemini-3.1-flash-lite-image-model.txt`, lines 123 to 132
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F1.12** Google does sell a frontier model that makes video live, at 24 pictures a second, but it
makes imagined worlds steered by keys and text, not the shopper's camera picture
- **Evidence:** "Starting from a text prompt, a reference image, or both, developers can experiment
  with generating continuous 720p worlds at 24fps ... Using real-time keyboard controls alongside
  live text prompts, you can navigate environments" (Genie 4, 19 Nov 2026). A live camera feed as
  input: not mentioned on the page, not found by me
- **Source:**
  https://blog.google/innovation-and-ai/technology/developers-tools/genie-4-in-gemini-api/; read
  2026-12-11 08:02; `work/pages/blog.google/r9-google-blog-genie-4-api.txt`, lines 202 to 204
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F1.12a** Outside the frontier labs, a generative AI start-up (Decart) sells live camera try-on
that it says runs at 30 pictures a second; it runs on the seller's servers, not on the shopper's
device
- **Evidence:** "Edit live video with text-like controls, run real-time virtual try-on, and
  transform scenes, all at 30fps with near-zero latency"; "virtual try-on (clothing, accessories,
  full outfits)"; Decart's own example code: "lucy-vton-latest model takes a live camera feed and a
  garment reference image, then streams back video of the person wearing that garment - all through
  a WebRTC connection". The vendor's and its reseller's claims; no delay in milliseconds published
  on these pages; NOT TESTED by me (it needs an account and an API key)
- **Source:** https://fal.ai/lucy-2.1 (read 2026-12-11 08:13;
  `work/pages/fal.ai/r9-fal-lucy-2.1.txt`, lines 44 and 88);
  https://github.com/DecartAI/tryon-examples (read 08:12;
  `work/pages/github.com/r9-github-decart-tryon-examples.txt`, line 133). Decart's own documentation
  site did not open from this PC (`skipped-and-why.md`)
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F1.13** A published live generative try-on (LiveMirror, for clothes) needs a gaming graphics card
and still shows a try-on result that is about half a second old
- **Evidence:** "A diffusion try-on model at 384×512 takes 10–15 camera frames to produce one result
  on an RTX 4080 ... running the model synchronously drops the mirror to 2–3 FPS"; "the generator
  ... runs for 370–490 ms"; "Generation latency sets the age of the garment on screen, not the frame
  rate." (LiveMirror)
- **Source:** https://arxiv.org/html/2611.30461; read by the checker 2026-12-11;
  `work/pages/arxiv.org/check-arxiv-html-2611.30461.txt`, lines 96 and 103
- **Label:** PAPER
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F1.14** How far apart the numbers are
- **Evidence:** At 1 picture a second (1.5) the model sees 1 of every 30 camera pictures (30 / 1).
  OpenAI's upper bound of 2 minutes (1.10) = 120,000 ms = 3,600 camera pictures at 33.3 ms (1.1).
  Google's fastest picture model's target of under 2 s (1.11) = up to 2,000 / 33.3 = 60 camera
  pictures for one generated picture. LiveMirror's 370 to 490 ms (1.13) = 11 to 15 camera pictures
  (370 / 33.3 = 11.1; 490 / 33.3 = 14.7), against about 3 pictures (0.10 s) for Fittingbox (1.2)
- **Source:** arithmetic on rows 1.1, 1.2, 1.5, 1.10, 1.11, 1.13
- **Label:** OUR ARITHMETIC
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F1.15** Answer to question 1
- **Evidence:** None of the frontier models, as their makers document them on 2026-12-11, takes a
  30-picture-a-second camera stream and gives back 30 edited pictures a second. The live ones
  (Gemini Live, gpt-realtime-2.1, GPT-Live) take at most 1 picture a second or none, and answer by
  voice or text. The picture-making ones work one request per picture: Google's fastest aims at
  under 2 seconds a picture (about 60 camera pictures), OpenAI publishes only an upper bound of 2
  minutes. Live try-on today runs on the shopper's own device (Google's face models take about 3 ms
  a picture on a phone, F1.4; the products' own time per picture was not measured) and shows glasses
  about 0.1 s after capture. Research can make live generative try-on for clothes, but on a gaming
  graphics card and with a picture about half a second old. So speed is the first reason the
  frontier models have not replaced live try-on; but speed is not out of reach for generative AI as
  such: a start-up claims 30 pictures a second on its own servers (1.12a, not tested), so speed
  alone will not stay a barrier
- **Source:** rows 1.1 to 1.14, including 1.12a
- **Label:** JUDGEMENT
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

Not checked for question 1: the actual time per picture of OpenAI's and Google's picture models
(it would need a paid account, which the rules do not allow). For Anthropic, no video input was
found by me (see question 2).

### 7.2 Output: can each model make a picture at all, and can it put glasses on a face photo?

**F2.1** Claude (Anthropic) cannot make or edit pictures; it only reads them
- **Evidence:** "Can Claude generate or edit images? No, Claude is an image understanding model
  only. It can interpret and analyze images, but it cannot generate, produce, edit, manipulate, or
  create images."
- **Source:** https://platform.claude.com/docs/en/build-with-claude/vision; read 2026-12-11 08:03;
  `work/pages/platform.claude.com/r9-claude-docs-vision.txt`, lines 315 to 316
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F2.2** Anthropic's help centre says the same; Claude draws only diagrams and charts, as code
- **Evidence:** "Claude doesn't generate photos or illustrations the way image-generation tools do."
  "Claude can, however, build diagrams, charts, and interactive visuals ... These are generated
  using HTML and SVG" (article dated March 16, 2026)
- **Source:** https://support.claude.com/en/articles/9002504-can-claude-generate-images; read
  2026-12-11 08:03; `work/pages/support.claude.com/r9-claude-support-can-claude-generate-images.txt`
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F2.3** Claude takes still pictures, not video
- **Evidence:** "Claude supports JPEG, PNG, GIF, and WebP images ... Animations are unsupported, and
  only the first frame is used." Video input is not mentioned on the vision page (not found by me)
- **Source:** vision page above, line 218
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F2.4** OpenAI's GPT Image models can edit a photo, use other photos as references, and change only
a marked area
- **Evidence:** "The image edits endpoint lets you: Edit existing images / Generate new images using
  other images as a reference / Edit parts of an image by uploading an image and mask that
  identifies the areas to replace"
- **Source:** https://developers.openai.com/api/docs/guides/image-generation; read 2026-12-11 08:00;
  `work/pages/developers.openai.com/r9-openai-image-generation-guide.txt`, lines 3074 to 3078
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F2.5** OpenAI's live models do not output pictures
- **Evidence:** gpt-realtime-2.1 output: "Text, Audio"; GPT-Live-1.1: "Image: Not supported"
- **Source:** rows 1.8 and 1.9
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F2.6** Google's Gemini picture models ("Nano Banana") make and edit pictures, and can take product
photos and people photos as references
- **Evidence:** "Nano Banana is the name for Gemini's native image generation capabilities ... This
  lets you create, edit, and iterate on visuals"; reference images: "Up to 10 images of objects with
  high-fidelity to include in the final image"; "Up to 4 images of characters to maintain character
  consistency"
- **Source:** https://ai.google.dev/gemini-api/docs/image-generation; read 2026-12-11 08:00;
  `work/pages/ai.google.dev/r9-gemini-api-image-generation.txt`, lines 128 and 912 to 917
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F2.7** Google's live model does not output pictures
- **Evidence:** "Output: text (transcription) and audio (streaming)"
- **Source:** row 1.7
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F2.8** Google sells a ready-made try-on model, but for clothing, and with a default limit of 50
requests a minute
- **Evidence:** "Virtual Try-On lets you generate images of people to virtually try-on clothing
  products. You provide an image of a person and an image of a clothing product". Model page: inputs
  "Images", outputs "Images"; "Launch stage: GA / Release date: January 20, 2026 / Discontinuation
  date: January 20, 2027"; "Regional online prediction requests per base model per minute per base
  model: 50". Glasses are not mentioned on either page (not found by me)
- **Source:**
  https://docs.cloud.google.com/vertex-ai/generative-ai/docs/image/generate-virtual-try-on-images
  (`work/pages/docs.cloud.google.com/r9-vertex-virtual-try-on-guide.txt`, lines 107 to 110) and
  https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models/imagen/virtual-try-on-001
  (`r9-vertex-virtual-try-on-001-model.txt`, lines 106 to 151); read 2026-12-11 08:04
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F2.9** Answer to question 2
- **Evidence:** Claude cannot make pictures at all (2.1 to 2.3). OpenAI's and Google's picture
  models can edit a face photo and take a product photo as a reference (2.4, 2.6), so adding glasses
  to one still photo is within what their documents describe; that this works well for glasses was
  not tested by me (it needs a paid account) and no glasses example was found in their documents.
  None of their live models outputs a picture (2.5, 2.7). Google's own try-on model is for clothing
  (2.8)
- **Source:** rows 2.1 to 2.8
- **Label:** JUDGEMENT
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

### 7.3 Product fidelity: does a generated picture keep the exact product (shape, colour, logo)?

**F3.1** OpenAI lists keeping brand elements the same as a limitation of its picture models
- **Evidence:** "Consistency: While capable of producing consistent imagery, the model may
  occasionally struggle to maintain visual consistency for recurring characters or brand elements
  across multiple generations."
- **Source:** https://developers.openai.com/api/docs/guides/image-generation, section "Limitations";
  read 2026-12-11 08:00; `work/pages/developers.openai.com/r9-openai-image-generation-guide.txt`,
  line 5762
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F3.2** OpenAI lists exact placement as a limitation
- **Evidence:** "Composition Control: Despite improved instruction following, the model may have
  difficulty placing elements precisely in structured or layout-sensitive compositions."
- **Source:** same page, line 5763
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F3.3** Even when you mark the exact area to change, OpenAI's model may not keep to it
- **Evidence:** "Masking with GPT Image is entirely prompt-based. The model uses the mask as
  guidance, but may not follow its exact shape with complete precision."
- **Source:** same page, lines 4546 to 4547
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F3.4** OpenAI says gpt-image-2 processes every input picture at "high fidelity"; it gives no
measured number
- **Evidence:** "The input_fidelity parameter controls how strongly a model preserves details from
  input images during edits ... For gpt-image-2 ... the model processes every image input at high
  fidelity automatically." (the vendor's claim)
- **Source:** same page, line 6368
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F3.5** Google claims its picture models keep up to 10 objects faithful, and that its Pro model
keeps brand consistency; no measured accuracy is given on the page (not found by me)
- **Evidence:** "support character resemblance of up to 4 characters and the fidelity of up to 10
  objects in a single workflow"; Nano Banana Pro "to follow complex instructions, maintain brand
  consistency, and render high-fidelity text" (the vendor's claims)
- **Source:** https://ai.google.dev/gemini-api/docs/image-generation; read 2026-12-11 08:00;
  `work/pages/ai.google.dev/r9-gemini-api-image-generation.txt`, lines 1482 and 136
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F3.6** Research on generative try-on says the common method loses logos and printed text
- **Evidence:** "While recent advances in diffusion-based warping-free methods have improved
  perceptual quality, they often fail to preserve fine-grained garment details such as logos and
  print[ed text]"; figure 1: they "often fail to preserve fine-grained garment details such as
  graphics text" (DualFit, 2025)
- **Source:** https://arxiv.org/html/2508.12131v1; read 2026-12-11 08:05;
  `work/pages/arxiv.org/r9-arxiv-html-2508.12131-dualfit.txt`, lines 43 to 44
- **Label:** PAPER
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F3.7** Small, thin, rigid items (jewellery) are harder still for generative try-on
- **Evidence:** "Due to the intricate tiny patterns and repeated geometric sub-structures in most
  ornaments, it is much more difficult to guarantee identity and appearance consistency under large
  pose and scale variances"; "Most ornaments often feature intricate, small-scale geometric
  structures, such as rings and holes, that are difficult to preserve"; "No existing method could
  keep appearance and structure consistent, especially geometric details and numbers of components
  in ornaments" (the authors about earlier methods)
- **Source:** https://arxiv.org/html/2503.16065v1 ("Shining Yourself", 2025); read 2026-12-11 08:05;
  `work/pages/arxiv.org/r9-arxiv-html-2503.16065-ornaments.txt`, lines 59, 65, 90
- **Label:** PAPER
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F3.8** A research model that tries on "anything", glasses and sunglasses included, still fails on
keeping the object the same in some cases
- **Evidence:** Benchmark: "(iv) accessories, including bags, belts, hats, glasses, sunglasses and
  ties"; "OmniTry could also fail to transfer the object consistency or output poor appearance in
  some cases, especially for the objects with larger transformation, e.g., bags." Trained on "4
  NVIDIA H800 GPUs"
- **Source:** https://arxiv.org/html/2508.13632v1 (OmniTry, NeurIPS 2025); read 2026-12-11 08:05;
  `work/pages/arxiv.org/r9-arxiv-html-2508.13632-omnitry.txt`, lines 237, 259, 470
- **Label:** PAPER
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F3.9** In live generative try-on, going faster costs detail
- **Evidence:** One try-on at 384×512 on an RTX 4080: 305 ms "text blotchy, florals mushy"; 370 ms
  "better, text mostly legible"; 408 ms "legible text, defined florals" (LiveMirror, table 2,
  clothes)
- **Source:** https://arxiv.org/html/2611.30461;
  `work/pages/arxiv.org/check-arxiv-html-2611.30461.txt`, lines 158 to 178
- **Label:** PAPER
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F3.10** Generative methods made for glasses produce glasses from a drawn outline and a text
description, not from a given product
- **Evidence:** "allows for control of the eyeglasses shape and style based on a binary mask and
  text, respectively" (Text-guided Eyeglasses Manipulation, 2023)
- **Source:** https://arxiv.org/abs/2304.12539; read by the checker;
  `work/pages/arxiv.org/check-arxiv-2304.12539.txt`
- **Label:** PAPER
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F3.10a** The start-up that sells live generative try-on says its live model may struggle with
accessories and small items, and suggests making a still try-on picture first as a reference
- **Evidence:** "For accessories, bags, hats, jewelry, or other items where the standard real-time
  model may struggle, you can add a pre-generation step that produces a photorealistic try-on image
  before sending it to Decart's real-time model." (Decart's own example code; glasses are not named
  on the page)
- **Source:** https://github.com/DecartAI/tryon-examples; read 2026-12-11 08:12;
  `work/pages/github.com/r9-github-decart-tryon-examples.txt`, line 265
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F3.11** Answer to question 3
- **Evidence:** No maker promises that a generated picture keeps an exact product; OpenAI lists
  brand consistency and exact placement as limits (3.1 to 3.3), and Google's fidelity statements are
  claims without published measurements (3.5). Research on generative try-on reports loss of logos,
  printed text and small structures (3.6 to 3.8), and the faster the setting, the more detail is
  lost (3.9); the one live generative try-on found on sale says its live model "may struggle" with
  accessories (3.10a). A 3D try-on draws the same product model in every picture, so shape, colour
  and logo stay the product's own; its size on the face still depends on its scale estimate
  (Fittingbox's frame size varied by about 10% between sessions, `docs/03`, "Measured numbers")
- **Source:** rows 3.1 to 3.10a; `docs/03-EXISTING-PRODUCTS.md`
- **Label:** JUDGEMENT
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

Not found by me for question 3: a published test of a frontier model (GPT Image, Nano Banana) putting a
given spectacles frame on faces and measuring how often shape, colour and logo stay right.

### 7.4 True size: can a generated picture show the frame at its real millimetre size on this face?

**F4.1** To get real size from one ordinary camera, a program needs a body part of known size and
the camera's focal length (lens setting)
- **Evidence:** "the horizontal iris diameter of the human eye remains roughly constant at 11.7±0.5
  mm across a wide population"; "The distance to a subject can be estimated from facial landmarks by
  using the focal length of the camera, which can be obtained using camera capture APIs or directly
  from the EXIF metadata of a captured image"
- **Source:** Google Research blog, MediaPipe Iris, August 2020;
  https://research.google/blog/mediapipe-iris-real-time-iris-tracking-depth-estimation/; read by r4
  2026-12-10 23:48; `work/pages/research.google/r4-google-blog-mediapipe-iris.txt`, line 141
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F4.2** Even then the error is several per cent
- **Evidence:** "mean relative error of 4.3% and standard deviation of 2.4%"; with eyeglasses "4.8%
  (standard deviation 3.1%)"; "over 200 participants", against an iPhone 11 depth sensor
- **Source:** same page, line 144
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F4.3** What that error means on a frame
- **Evidence:** A frame 140 mm wide (the example width in r4 section 3): 140 × 4.3% = 6.0 mm; 140 ×
  4.8% = 6.7 mm (4.3% is the error in distance; the same share of error in the drawn size is our
  assumption)
- **Source:** arithmetic on row 4.2
- **Label:** OUR ARITHMETIC
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F4.4** True depth from a sensor exists only on some phones, in apps
- **Evidence:** Snap's true size: "Only iPhones with Face ID; never on web"; Apple: real face depth
  only from the TrueDepth (Face ID) camera
- **Source:** r7 section 2.1 table and 2.8;
  `work/pages/developer.apple.com/r7-apple-arfacetracking.txt`
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F4.5** Fittingbox's web try-on did not keep one size between sessions: about 10% (three runs, one
laptop)
- **Evidence:** Fittingbox: "the frame's size differs by about 10% from one session to the next
  (lens spacing 92.8, 88.1, 83.6 px)"
- **Source:** `docs/03-EXISTING-PRODUCTS.md`, "Measured numbers (r6)"
- **Label:** MEASURED
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F4.6** Google claims its newest picture model can estimate real distance from one picture; its
accuracy is on another page, not read by me
- **Evidence:** Nano Banana 3 "generates pixel-aligned RGB maps for dense instance segmentation,
  monocular metric depth, and camera-space 3D surface normals from one input image" (the vendor's
  claim)
- **Source:** https://ai.google.dev/gemini-api/docs/image-generation; read 2026-12-11 08:00;
  `work/pages/ai.google.dev/r9-gemini-api-image-generation.txt`, lines 250 and 640
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F4.7** The picture models' documented inputs are a text prompt, pictures and a mask; the "size"
setting is the picture's size in pixels. An input for the camera's focal length or a millimetre
scale was not found by me
- **Evidence:** OpenAI: "gpt-image-2 accepts any resolution in the size parameter", "1024x1024
  (square)" ...; placement itself is listed as a limit (row 3.2) and a mask "may not follow its
  exact shape with complete precision" (row 3.3)
- **Source:** https://developers.openai.com/api/docs/guides/image-generation;
  `work/pages/developers.openai.com/r9-openai-image-generation-guide.txt`, lines 6345 to 6361
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F4.8** Answer to question 4
- **Evidence:** A generated picture cannot by itself know how big this face is: real size needs a
  measurement first (iris plus focal length, a depth camera, or an object of known size: 4.1, 4.4,
  r4 section 3), with an error of about 4 to 5% for the iris method (4.2, 4.3). In the picture
  models' documents no input for such a measurement was found by me (4.7); a size could only be
  asked for in words, and exact placement is not promised (3.2, 3.3), so the model would add its own
  drawing error on top of the measurement's. A 3D try-on can use the same measurement and then draw
  the frame model at that scale, with no drawing step that changes the frame (Warby Parker says its
  try-on places frames "on your face to scale", `docs/02` section 4.1; Fittingbox scales the frame
  from an average pupil distance by default, or from one the shopper types (rows 2.3, 4.4),
  `docs/03`); whether today's products do this well is a separate question (4.5)
- **Source:** rows 4.1 to 4.7; 3.2, 3.3; `docs/02` 4.1; `docs/03`
- **Label:** JUDGEMENT
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

### 7.5 Cost at scale: what would a live session cost if every camera picture were generated?

(Question 4, true size, is answered after question 8, as the lead's order of importance asked.)

**F5.1** OpenAI's price per generated picture, 1024 × 1024, for gpt-image-2
- **Evidence:** Low "$0.006", medium "$0.053", high "$0.211" (output only); "you will also need to
  account for input tokens: text tokens for the prompt and image tokens for the input images if
  editing images"
- **Source:** https://developers.openai.com/api/docs/guides/image-generation, "Historical output
  costs" table; read 2026-12-11 08:00;
  `work/pages/developers.openai.com/r9-openai-image-generation-guide.txt`, lines 6393 to 6424 (table
  read from the saved HTML)
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F5.2** OpenAI's newest picture models are priced by tokens
- **Evidence:** gpt-image-2.6 (Sunburst and Flare): image input "$8.00", image output "$30.00" per
  1M tokens
- **Source:** https://developers.openai.com/api/docs/pricing; read 2026-12-11 08:00;
  `work/pages/developers.openai.com/r9-openai-pricing.txt`, lines 1021 to 1033
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F5.3** Google's price per generated picture
- **Evidence:** Nano Banana 3: "$0.0336 per 1K image, $0.0504 per 2K image"; Nano Banana 2 Lite (the
  "ultra-low latency" model): "$0.0336 per 1K resolution image"; Nano Banana Pro: "$0.134 per image"
  (1K to 2K)
- **Source:** https://ai.google.dev/gemini-api/docs/pricing; read 2026-12-11 08:01;
  `work/pages/ai.google.dev/r9-gemini-api-pricing.txt`, lines 701 to 702, 789, 930
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F5.4** Google's live video generation (imagined worlds, not try-on) costs about 10 US cents a
second
- **Evidence:** Genie 4: "approximately $0.10 per second (~$6.05 per minute)" at 24 pictures a
  second
- **Source:** same pricing page, line 546
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F5.5** Google's ready-made try-on model (for clothes) costs 6 US cents a picture and allows 50
requests a minute by default
- **Evidence:** "Virtual Try-On / Create images of people wearing different clothes / 1 image of a
  person and 1 image of clothing / Image / $0.06"; "Regional online prediction requests per base
  model per minute per base model: 50"
- **Source:** https://cloud.google.com/vertex-ai/generative-ai/pricing; read 2026-12-11 08:12;
  `work/pages/cloud.google.com/r9-vertex-genai-pricing.txt`, lines 2016 to 2020; quota: row 2.8
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F5.5a** The start-up's live generative video model is priced by the second
- **Evidence:** Decart Lucy 2.5 on fal.ai ("virtual try-on live on a webcam or streamed feed"):
  "Price: $0.02 per seconds" (the reseller's list price)
- **Source:** https://fal.ai/models/decart/lucy-2-5/realtime/llms.txt; read 2026-12-11 08:13;
  `work/pages/fal.ai/r9-fal-decart-lucy-2-5-realtime.txt`, lines 8 and 11
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F5.6** Pictures in one minute of live try-on
- **Evidence:** 30 pictures a second × 60 s = 1,800 pictures a minute
- **Source:** arithmetic on row 1.1
- **Label:** OUR ARITHMETIC
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F5.7** Cost of one shopper-minute if every picture were generated
- **Evidence:** 1,800 × $0.006 = $10.80 (OpenAI, cheapest, low quality); 1,800 × $0.0336 = $60.48
  (Google, cheapest 1K); 1,800 × $0.06 = $108.00 (Google's try-on model); 1,800 × $0.211 = $379.80
  (OpenAI, high). Input pictures not counted for OpenAI and Gemini, so those are lower limits
- **Source:** arithmetic on rows 5.1, 5.3, 5.5, 5.6
- **Label:** OUR ARITHMETIC
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F5.7a** Cost of one shopper-minute on the start-up's live model
- **Evidence:** 60 s × $0.02 = $1.20 a minute
- **Source:** arithmetic on row 5.5a
- **Label:** OUR ARITHMETIC
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F5.8** The same at the owner's goal of a billion users, if each tried on for one minute (an
assumption for illustration only)
- **Evidence:** 1,000,000,000 × $10.80 = $10.8 billion; × $60.48 = $60.5 billion; on the start-up's
  live model 1,000,000,000 × $1.20 = $1.2 billion
- **Source:** arithmetic on rows 5.7 and 5.7a
- **Label:** OUR ARITHMETIC
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F5.9** One live shopper would need 36 times Google's default try-on limit
- **Evidence:** 1,800 per minute / 50 per minute = 36
- **Source:** arithmetic on rows 5.5 and 5.6
- **Label:** OUR ARITHMETIC
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F5.10** The research live generative try-on used most of one gaming graphics card for one camera
- **Evidence:** "the whole server (tracker, parsers, try-on model, photo-mode model) occupies about
  70% of the card's 16 GB" (LiveMirror, one webcam)
- **Source:** https://arxiv.org/html/2611.30461;
  `work/pages/arxiv.org/check-arxiv-html-2611.30461.txt`, line 157
- **Label:** PAPER
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F5.11** On-device 3D try-on has no per-picture server bill; its cost per shopper is mainly sending
the files once
- **Evidence:** Fittingbox downloaded 14.9 MB by the first glasses (`docs/03`, MEASURED). At $0.025
  per GB (Cloudflare's container egress price, used as an upper reference; its R2 storage has no
  egress fees): 0.0149 GB × $0.025 = $0.00037 per start. Cloudflare also lists storage "without
  egress fees". Not counted: making each 3D frame (€9 to €250 a frame at Fittingbox), paid once per
  frame, not per shopper.
- **Source:** `docs/03-EXISTING-PRODUCTS.md`; https://www.cloudflare.com/plans/ (read by r4
  2026-12-11 00:05; `work/pages/www.cloudflare.com/r4-cloudflare-plans.txt`, line 235; "without
  egress fees": `check-r4-cloudflare-plans.txt`, line 426)
- **Label:** MEASURED, COMPANY, OUR ARITHMETIC
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F5.12** Answer to question 5
- **Evidence:** Generating every camera picture with a frontier picture model would cost, at the
  makers' own list prices, from about $11 to about $60 per shopper-minute at the cheapest settings
  (5.7), against well under a tenth of a US cent per shopper for sending a 3D try-on's files (5.11)
  (not counting making a 3D model of each frame, €9 to €250 a frame, or what 3D vendors charge
  shops, e.g. Fittingbox $59 a month for up to 500 users). For a one-minute session that is a gap of
  more than 10,000 times ($10.80 / $0.00037 = about 29,000). Even Google's live world generator,
  which is not a try-on, is listed at about $6 a minute (5.4). The start-up's live generative model
  is cheaper, $1.20 a minute (5.7a), but that is still about 3,200 times the 3D try-on's file cost
  for a one-minute session ($1.20 / $0.00037 = 3,243), and it is paid again for every minute
- **Source:** rows 5.1 to 5.11, including 5.5a and 5.7a
- **Label:** JUDGEMENT
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

Not checked for question 5: discounts for very large customers (not public), and the cost of the
shopper's own phone doing the work.

### 7.6 Privacy: generative try-on sends the shopper's face to a server

**F6.1** A generative try-on, as the makers document it, takes the shopper's picture as an input to
their servers
- **Evidence:** OpenAI: "Images and files may be uploaded as inputs to /v1/responses ...
  /v1/chat/completions, and /v1/images"; Google Virtual Try-On: "You provide an image of a person
  and an image of a clothing product"
- **Source:** https://developers.openai.com/api/docs/guides/your-data (read 2026-12-11 08:07;
  `work/pages/developers.openai.com/r9-openai-your-data.txt`, line 1060); row 2.8
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F6.2** OpenAI keeps what is sent, by default, for up to 30 days
- **Evidence:** "By default, abuse monitoring logs are generated for all API feature usage and
  retained for up to 30 days, unless longer retention is required by law"; the logs "may contain
  certain customer content, such as prompts and responses"; to switch this off, the controls "are
  subject to prior approval by OpenAI"
- **Source:** same page, lines 850 to 851
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F6.3** Pictures sent to OpenAI are checked, and some kept, even when retention is switched off
- **Evidence:** "Image and file inputs are scanned for CSAM content upon submission. If the
  classifier detects potential CSAM content, the image will be retained for manual review, even if
  Zero Data Retention ... is enabled."
- **Source:** same page, line 1060
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F6.4** On Google's free tier, what is sent may be read by people and used to improve Google's
products; on the paid tier it is not used for that
- **Evidence:** Free: "Google uses the content you submit to the Services and any generated
  responses to provide, improve, and develop Google products"; "human reviewers may read, annotate,
  and process your API input and output ... Do not submit sensitive, confidential, or personal
  information to the Unpaid Services". Paid: "Google doesn't use your prompts (including ... files
  such as images, videos, or documents) or responses to improve our products"
- **Source:** https://ai.google.dev/gemini-api/terms; read 2026-12-11 08:07;
  `work/pages/ai.google.dev/r9-gemini-api-terms.txt`, lines 145, 146, 156
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F6.5** The providers' own rules forbid some uses of face data (face recognition databases without
consent, biometric identification, using a likeness without consent); a rule that names try-on was
not found by me
- **Evidence:** OpenAI: "you may never use our services for: facial recognition databases without
  data subject consent / real-time remote biometric identification in public spaces / use of
  someone's likeness, including their photorealistic image or voice, without their consent in ways
  that could confuse authenticity". Anthropic: do not "Misuse, collect, solicit, or gain access
  without permission to private information such as ... biometric or neural data (including facial
  recognition)". A rule that names virtual try-on: not found by me
- **Source:** https://openai.com/policies/usage-policies/ (read 2026-12-11 08:07;
  `work/pages/openai.com/r9-openai-usage-policies.txt`, lines 41 to 44);
  https://www.anthropic.com/legal/aup (read 08:07;
  `work/pages/www.anthropic.com/r9-anthropic-usage-policy.txt`, line 77)
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F6.6** Under Illinois' face-data law (BIPA) each violation can cost $1,000, or $5,000 if
intentional or reckless
- **Evidence:** "statutory damages of $1,000 per negligent violation and $5,000 per intentional or
  reckless violation"
- **Source:** Quarles law firm, 20 Jul 2026; read by r3;
  `work/pages/www.quarles.com/r3-quarles-clements-gunnar.txt`, line 165
- **Label:** PRESS (law firm's note)
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F6.7** Eyewear try-on is not shielded as a medical use; the appeals court called it "aesthetic,
not medical"
- **Evidence:** "Judge Easterbrook characterized Gunnar's virtual try-on tool as "aesthetic, not
  medical,"" (Clements v. Gunnar Optiks, US Seventh Circuit, 10 Jul 2026)
- **Source:** same Quarles page, line 179
- **Label:** PRESS (law firm's note on a court ruling)
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F6.8** The shop can be sued even when a try-on vendor runs the tool
- **Evidence:** Louis Vuitton "argued that the third-party operator of the virtual try-on tool,
  FittingBox ... collects and processes consumers' facial geometry — not Louis Vuitton. The court
  disagreed"
- **Source:** ArentFox Schiff, 16 Feb 2023; read by r3;
  `work/pages/www.afslaw.com/r3-afslaw-bipa-vto-retailers.txt`, line 94
- **Label:** PRESS (law firm's note on a court ruling)
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F6.9** A class action over a try-on tool has been allowed to go ahead against Amazon
- **Evidence:** "Seventh Circuit Affirms Certification Of BIPA Class Comprised Of Customers Who Used
  Amazon's "Virtual Try-On" Tool" (17 Dec 2025)
- **Source:** Duane Morris, 30 Dec 2025; read by r3;
  `work/pages/blogs.duanemorris.com/r3-duanemorris-amazon-vto-class.txt`, lines 6 to 8
- **Label:** PRESS (law firm's note on a court ruling)
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F6.10** Amazon now tells shoppers their try-on photos stay on the phone
- **Evidence:** "Your photos are stored only on your device and are not uploaded to or stored by
  Amazon." (Amazon's claim)
- **Source:** amazon.co.uk/virtualtryon, as recorded by r7 (section 2.3) with its screenshot
  `results/rig/platforms/amazon/01_uk_virtualtryon.png`; from r7's notes, the screenshot was opened
  by checker v2 (docs/06)
- **Label:** COMPANY
- **Checked:** CONFIRMED, docs/06 (seen on results/rig/platforms/amazon/01_uk_virtualtryon.png)

**F6.10a** The live generative try-on on sale streams the shopper's live camera video to the
vendor's model
- **Evidence:** "lucy-vton-latest model takes a live camera feed and a garment reference image, then
  streams back video of the person wearing that garment - all through a WebRTC connection" (Decart)
- **Source:** row 1.12a; `work/pages/github.com/r9-github-decart-tryon-examples.txt`, line 133
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F6.11** Answer to question 6
- **Evidence:** A try-on built on a frontier picture model must send each shopper's face picture to
  the model maker's servers (6.1), and a live generative try-on sends the whole live face video
  (6.10a). At OpenAI what is sent can by default be kept for up to 30 days (6.2); on Google's free
  tier it can be read by people (6.4). Eyewear sellers have been sued under BIPA over try-on, the
  medical defence has weakened, and the shop can be sued even when a vendor runs the tool (6.6 to
  6.9). A try-on that processes the face on the device and sends nothing out avoids sending the face
  anywhere, which is the answer Amazon now gives shoppers (6.10). Whether sending a face photo to a
  generative model counts as a "scan of face geometry" under BIPA was not checked by me
- **Source:** rows 6.1 to 6.10a
- **Label:** JUDGEMENT
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

### 7.7 Where generative AI is used in try-on today, and where it helps

**F7.1** Google's shopper try-on is generative and photo-based, and leaves out accessories (glasses
included)
- **Evidence:** "Search for any top, bottom, or dress on Google. Lingerie, bathing suits, and
  accessories aren't supported."; it works from a photo the shopper uploads
- **Source:** https://support.google.com (page "How the Google Try-On tool works"); read by r7
  2026-12-11; `work/pages/support.google.com/r7-google-tryon-tool.txt`, lines 17 and 26
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F7.2** A consumer glasses try-on already runs on a frontier picture model, from a still photo,
with frames described in words
- **Evidence:** Dreamina (CapCut): "powered by Seedream 5.0 Lite and GPT Image 2, analyzes uploaded
  portrait data ... then processes text prompts describing frame shape, color, material, thickness,
  and size to synthesize glasses directly onto the face"; "Upload your photo, describe the frames";
  "natural-looking results in seconds" (the vendor's claims)
- **Source:** https://dreamina.capcut.com/ai-image/glasses-ai-try-on; read 2026-12-11 08:10;
  `work/pages/dreamina.capcut.com/r9-dreamina-glasses-ai-try-on.txt`, lines 81 to 83 and the page
  description
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F7.3** A try-on vendor uses generative AI for one part of live try-on: removing the shopper's own
glasses
- **Evidence:** Perfect Corp's "Glasses Removal feature uses generative AI to digitally remove a
  user's current glasses from a live camera image and reconstruct the facial features behind them
  before displaying a new frame"; "It supports real-time camera applications and uploaded
  photographs" (22 Oct 2026; the vendor's claims, as reported)
- **Source:**
  https://eyewire.news/news/perfect-corp-introduces-generative-ai-glasses-removal-feature-for-virtual-eyewear-try-on;
  read 2026-12-11 08:09; `work/pages/eyewire.news/r9-eyewire-perfectcorp-glasses-removal.txt`, lines
  26 to 39
- **Label:** PRESS
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F7.4** Research removes glasses from video at close to video speed, with known faults
- **Evidence:** "maintaining inference speed of 27.68 FPS"; failure cases named by r4: "incomplete
  removal of eyewear", "residual shadows cast by the frames" (Google authors, 2026). Hardware: not
  found in the lines I read
- **Source:** https://arxiv.org/html/2608.20212; read by r4;
  `work/pages/arxiv.org/r4-arxiv-html-2608.20212.txt`, lines 95 and 496
- **Label:** PAPER
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F7.5** A try-on vendor makes 3D frame models from one or two product photos with AI
- **Evidence:** "You only need to upload 1-2 pictures of a pair of glasses/sunglasses, and the AI
  will automatically create a 3D model for your users to try. Technically, even one photo is enough,
  but the more the better." (Banuba, 3 June 2026; the vendor's claim; how exact the models are was
  not published on the page)
- **Source:**
  https://www.banuba.com/blog/banuba-virtual-try-on-ai-eyewear-digitization-shopify-improvements;
  read 2026-12-11 08:09; `work/pages/www.banuba.com/r9-banuba-ai-eyewear-digitization.txt`, lines
  231 and 249
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F7.6** Research makes a 3D frame from a single photo, but only for frames shaped like its template
- **Evidence:** "the first mesh deformation-based reconstruction framework for recovering
  high-precision 3D full-frame eyeglasses models from a single RGB image"; limits: "restricted to
  the topology of the template"; on a different bridge "our method cannot recover the structure of
  the bridge well"
- **Source:** https://arxiv.org/html/2408.05402; read by r4;
  `work/pages/arxiv.org/r4-arxiv-html-2408.05402-thin-frames.txt`, lines 71, 606 to 609
- **Label:** PAPER
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F7.7** A small neural model made only for glasses can draw frames fast enough for live use; the
big general models are not that kind
- **Evidence:** GeLaTO (Google, 2020): try-on prototype; "Our neural renderer network is
  sufficiently lightweight – running under 20 ms on a NVidia 1080Ti – that such a system could be
  made to run interactively"; dataset of "85 eyeglasses frames"; fault: "When seen from the side,
  planar proxies almost disappear ... creating artifacts on the eyeglasses arms"
- **Source:** https://ar5iv.labs.arxiv.org/html/2008.04852; read 2026-12-11 08:09;
  `work/pages/ar5iv.labs.arxiv.org/r9-ar5iv-2008.04852-gelato.txt`, lines 30, 287, 291
- **Label:** PAPER
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F7.8** Live generative try-on exists in research for clothes
- **Evidence:** LiveMirror: 370 to 490 ms per result on an RTX 4080 (row 1.13). LiveVVT: "enabling
  high-fidelity real-time streaming VVT" for garments, "26× lower latency" than its baseline (no
  absolute time in the abstract). For glasses: not found by me, and `docs/02` section 9 records the
  same ("Not found in one round of searching: any paper that does photo-real try-on in real time for
  eyeglasses")
- **Source:** https://arxiv.org/abs/2608.26714; read by the checker;
  `work/pages/arxiv.org/check-arxiv-2608.26714.txt`
- **Label:** PAPER
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F7.8a** Live generative try-on is also on sale from a start-up, for clothes and (it says)
accessories, run on its servers
- **Evidence:** Decart Lucy: "virtual try-on (clothing, accessories, full outfits) ... at 30fps with
  near-zero latency"; its own examples say the live model "may struggle" with accessories (rows
  1.12a, 3.10a, 5.5a). A glasses example: not found by me on these pages. NOT TESTED by me
- **Source:** rows 1.12a, 3.10a, 5.5a
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F7.9** Answer to question 7
- **Evidence:** Generative AI is used in try-on today in three places: (1) still-photo try-on
  (Google for clothes, 7.1; Dreamina for glasses described in words, 7.2); (2) removing the
  shopper's own glasses inside a live 3D try-on (7.3, 7.4); (3) making 3D frame models from product
  photos (7.5, 7.6). Drawing the whole live picture with generative AI is sold today by one start-up
  for clothes and, by its claim, accessories, on its own servers at $0.02 a second (7.8a, 5.5a); for
  a real spectacles frame on a face it was not found by me. Where it helps a new product: (2) and
  (3) address two known pains (glasses wearers must take their glasses off and then cannot see the
  screen, r3 A2; the cost of 3D models per frame, r3 B3), while the live picture itself stays a 3D
  model drawn on the device (rows 1.2 to 1.4, 3.11, 5.12, 6.11)
- **Source:** rows 7.1 to 7.8a
- **Label:** JUDGEMENT
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

### 7.8 The threat side: generative AI makes try-on easier for everyone

**F8.1** Snap closed its try-on business for shops partly because generative AI made try-on easy for
everyone
- **Evidence:** "the advent of generative AI has made it easier for companies of all sizes to create
  try-on experiences for their customers and made it harder for us to differentiate our offering";
  also web AR "is both technically complex and less-engaging for our customers" (CEO's memo, 27 Sep
  2023)
- **Source:** https://newsroom.snap.com (Snap's AR Enterprise note); read by r3;
  `work/pages/newsroom.snap.com/r3-snap-ares-strategic-review.txt`, lines 6, 34 to 37
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F8.2** Photo try-on of glasses is now offered on a frontier picture model, which its maker calls
free
- **Evidence:** Dreamina: "Free Virtual Glasses AI Try On"; "powered by Seedream 5.0 Lite and GPT
  Image 2"
- **Source:** row 7.2
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F8.3** Making the 3D frame models, a known cost, is being automated by vendors
- **Evidence:** Banuba: "1-2 pictures of glasses are enough for a complete 3D model" (the vendor's
  claim)
- **Source:** row 7.5
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F8.3a** Live generative try-on is already being sold by a start-up, claimed at 30 pictures a
second
- **Evidence:** Decart Lucy, "real-time virtual try-on ... at 30fps with near-zero latency" (the
  vendor's claim; not tested)
- **Source:** row 1.12a
- **Label:** COMPANY
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

**F8.4** What it means for a new product
- **Evidence:** (a) A still-photo try-on, or a try-on that only looks good, is not a lasting
  advantage on its own: frontier models give that to anyone, free or at a few US cents a picture
  (8.1, 8.2, 5.3). (b) What the frontier models' own documents do not give is what a live product
  must keep: 30 pictures a second with about 0.1 s delay (section 1), the exact product every time
  (section 3), true size (section 4), a cost per shopper that stays near zero at a billion users
  (section 5), and the face kept on the device (section 6). (c) The same tools lower our own costs
  too: 3D models from photos (8.3) and generative removal of the shopper's own glasses (7.3, 7.4)
  can be used by us, and by every competitor. (d) Speed alone is not a lasting advantage: a start-up
  already sells live generative try-on (8.3a). What it does not show on its pages is a real
  spectacles frame kept exact, true size, or on-device running; it says its live model may struggle
  with accessories (3.10a) and it costs $1.20 a shopper-minute on its servers (5.7a). (e) Nothing
  here shows that the frontier labs will not build live glasses try-on later; their live models
  today take at most one picture a second and do not output pictures (1.5 to 1.9), which can change
  with any release
- **Source:** rows 8.1 to 8.3a; sections 1, 3, 5, 6, 7
- **Label:** JUDGEMENT
- **Checked:** checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows

### 7.9 Not found, and not checked, on this question

1. The measured time per picture of OpenAI's and Google's picture models, and a hands-on test of
   either putting a real spectacles frame on a face photo: not done (needs an account and paid
   calls, which the rules forbid; `skipped-and-why.md`). The times in section 1 are the makers' own
   upper bounds and targets.
2. Decart's live try-on: NOT TESTED; its own documentation site did not open from this PC (SSL
   error). Its 30 pictures a second and "near-zero latency" are its reseller's and its own claims;
   no delay in milliseconds and no glasses example were found by me.
3. A published test of a frontier model keeping a given spectacles frame exact (shape, colour, logo)
   across faces: not found by me.
4. A paper or product doing live generative try-on of real spectacles frames: not found by me
   (searches in this file and `docs/02` section 9).
5. The accuracy of Nano Banana 3's "monocular metric depth": on a separate Google page, not read.
6. Whether sending a face photo to a generative model counts as a "scan of face geometry" under BIPA:
   a legal question, not checked.
7. Claude: only Anthropic's vision page and help article were read; no video input was found there.
   Other Anthropic products were not checked for video.
8. The graphics hardware behind the 27.68 pictures a second of Google's glasses-removal paper: not
   found in the lines read.
9. How long a real try-on session lasts: not found; the billion-user sums assume one minute, as an
   illustration only.
10. Whether the frontier labs plan live glasses try-on: no public plan found; not searched in depth.
11. Perfect Corp's own pages are blocked from this PC (r7); its glasses-removal facts come from a news
    report of its announcement.

Saved pages were cleaned of public API keys afterwards (`scripts/redact_page_keys.py`: 2 keys
blanked in `work/pages/ai.google.dev/r9-gemini-3.1-flash-lite-image-model.html`). Two rows were
added to `docs/research/skipped-and-why.md` (Decart's documentation site; paid tests not done).


## 8. What our own tests found

**The limits, first.** Everything here ran on one laptop (Intel i7-1355U, built-in Intel
graphics, no separate graphics card) in Chrome 159, on 2026-12-11 between 01:51 and 06:13.
Every product saw the same rendered head (section 0): bald, eyes closed, no hair, in four
lights (front, dim, side, back), making the same 35-second movement. Most products had one
run; Fittingbox was measured three times, and Warby Parker's start-up twice. Times "to glasses" in 8a are ROUGH, read from
screenshot finish times. No phones, no real low-end computers. "Chrome CPU 4x / 6x" is
Chrome's own simulated slowdown, not a weak computer, and it does not slow the page's
background workers. More than 20 sites fail at the secure connection from this PC's network (section 0).

### 8a. What each product did (SEEN, front light unless said; times rough)

**8.1** SEEN: Fittingbox's own demo runs live and accepted the rendered head
- **Evidence (what the screenshots show):** Glasses 7.5 to 8.3 s after "I agree"; lost the face on
  the fast shake in every light; in back light not back 6 s after the shake; no shadow
- **Source:** `docs/research/r5-hands-on-every-product.md` section 1 and "Other light";
  `results/rig/survey/fittingbox/`
- **Checked:** CONFIRMED, docs/06

**8.2** SEEN: Zenni and Mister Spex (Fittingbox inside) behave like Fittingbox
- **Evidence (what the screenshots show):** Glasses 6.7 to 7.4 s after "I agree" (Zenni) and 11.4 to
  12.4 s after the click (Mister Spex, no consent screen). On the fast shake: glasses missing in 3
  of 5 pictures at Zenni (faint in the other two) and in 3 pictures at Mister Spex
- **Source:** `docs/research/r5-hands-on-every-product.md` sections 20 and 26;
  `results/rig/survey/zenni/`, `misterspex/`
- **Checked:** CONFIRMED, docs/06

**8.3** SEEN: Specsavers (Fittingbox inside), back light only
- **Evidence (what the screenshots show):** About 27 s after "Let's go!" to glasses; after its face
  scan a broken double face with glasses on the nose and mouth for several seconds (judged by eye)
- **Source:** `docs/research/r5-hands-on-every-product.md` section 29;
  `results/rig/survey/specsavers/`
- **Checked:** NOT CHECKABLE in full, docs/06

**8.4** SEEN: Auglio, and Zoff (Auglio inside)
- **Evidence (what the screenshots show):** Auglio 7.5 to 8.3 s after "I Agree" (its consent window
  itself was slow to appear); Zoff 39.1 to 39.4 s (one run on a busy laptop); stock lens reflection
- **Source:** `docs/research/r5-hands-on-every-product.md` sections 2 and 27;
  `results/rig/survey/auglio/`, `zoff/`
- **Checked:** CONFIRMED, docs/06

**8.5** SEEN: Camweara
- **Evidence (what the screenshots show):** 10.0 to 11.1 s after "Try Live"; the page stalls while
  loading; no consent notice
- **Source:** `docs/research/r5-hands-on-every-product.md` section 4; `results/rig/survey/camweara/`
- **Checked:** CONFIRMED, docs/06

**8.6** SEEN: GlamAR, and Vision Express India (GlamAR inside)
- **Evidence (what the screenshots show):** GlamAR 9.7 to about 18 s (gap between picture bursts);
  Vision Express 13.4 to 14.0 s. GlamAR shows "Default PD: 60mm (Medium). Measure yours for a
  precise fit." and warns in low light
- **Source:** `docs/research/r5-hands-on-every-product.md` sections 5 and 23;
  `results/rig/survey/glamar/`, `visionexpress/`
- **Checked:** CONFIRMED, docs/06

**8.7** SEEN: KiXR
- **Evidence (what the screenshots show):** Nothing at normal distance; glasses 3.3 to 4.3 s after
  "Scan your Face" with the face close (about 25 s of waiting before); the screen goes dark on turns
- **Source:** `docs/research/r5-hands-on-every-product.md` section 6 (row 4.18)
- **Checked:** CONFIRMED, docs/06

**8.8** SEEN: DeepAR ShopAR
- **Evidence (what the screenshots show):** Glasses 4.2 to 4.4 s from opening the page; stock lens
  reflection; no consent notice
- **Source:** `docs/research/r5-hands-on-every-product.md` section 7;
  `results/rig/survey/deepar-shopar/`
- **Checked:** CONFIRMED, docs/06

**8.9** SEEN: Jeeliz, and WebAR.rocks (free code by the same makers)
- **Evidence (what the screenshots show):** Jeeliz 4.5 to 5.2 s; a double image of the frame in fast
  moves. WebAR.rocks 9.0 to 9.8 s; a demo only (two frames, no sizing)
- **Source:** `docs/research/r5-hands-on-every-product.md` sections 8 and 9
- **Checked:** CONFIRMED, docs/06

**8.10** SEEN: Acep TryLive
- **Evidence (what the screenshots show):** 1.1 to 2.0 s after "TRY ON" in this run (the measured
  run showed a loading circle for 34.6 s); its own tips say "don't turn your head"
- **Source:** `docs/research/r5-hands-on-every-product.md` section 17;
  `docs/research/r6-measurements.md` section 9
- **Checked:** CONFIRMED, docs/06

**8.11** SEEN: four small Shopify apps (VirtualTry, GlassFace, LessLens, Eye Fit)
- **Evidence (what the screenshots show):** 5.8 to 7.6 / 4.2 to 8.0 / 4.5 to 7.2 / 3.3 to 8.2 s.
  GlassFace's own size estimate drifted from 81.6 to 70.1 mm on the same head in about 30 s
- **Source:** `docs/research/r5-hands-on-every-product.md` sections 10, 12, 13, 16;
  `results/rig/survey/glassface/sheet-bottom.png`
- **Checked:** CONFIRMED, docs/06 (times corrected to finish times)

**8.12** SEEN: TryOnMe (Shopify app)
- **Evidence (what the screenshots show):** Showed "allow permissions" although the camera was
  allowed (the research agent read that it asks for at least 1280x720; not saved); with the camera
  request lowered, a flat 2D frame with no arms (row 4.17)
- **Source:** `docs/research/r5-hands-on-every-product.md` section 14
- **Checked:** message SEEN; cause NOT CHECKABLE, docs/06

**8.13** SEEN: GlassOn
- **Evidence (what the screenshots show):** Its own demo store never drew a frame (row 4.16); inside
  Owndays' Singapore site it worked, 24.9 to 25.9 s after the click
- **Source:** `docs/research/r5-hands-on-every-product.md` sections 11 and 28
- **Checked:** CONFIRMED, docs/06

**8.14** SEEN: Warby Parker
- **Evidence (what the screenshots show):** 4.5 to 5.4 s after "I'm ready" (a measured check run:
  4.79 s; another run 11.15 s, not explained); it tracks and draws glasses behind its consent box
  before the box is ticked; the arm stops short of the ear
- **Source:** `docs/research/r5-hands-on-every-product.md` section 19;
  `docs/research/r6-measurements.md` section 9
- **Checked:** CONFIRMED, docs/06

**8.15** SEEN: Clearly (EssilorLuxottica's own "Virtual Mirror")
- **Evidence (what the screenshots show):** 5.1 to 11.4 s after its notice (about 20 to 27 s from
  the first click); a long legal notice, which says tracking is "processed in real-time on your
  device" but, when a photo or video feature is used, "the potential biometric data will be stored
  for a brief period of time not to exceed one week"
- **Source:** `docs/research/r5-hands-on-every-product.md` section 21
- **Checked:** times CONFIRMED, docs/06; the notice's words from the research agent's screenshots,
  not checked

**8.16** SEEN: GlassesUSA (Perfect Corp inside, per its own consent text)
- **Evidence (what the screenshots show):** 5.1 to 6.0 s after "I Agree & Consent"; the consent
  includes an arbitration agreement and a class-action waiver
- **Source:** `docs/research/r5-hands-on-every-product.md` section 24
- **Checked:** CONFIRMED, docs/06

**8.17** SEEN: Perfect Corp's own demo (makeupar.com)
- **Evidence (what the screenshots show):** Glasses on in 22 of 22 front-light and 23 of 23
  back-light pictures after 2 to 4 s of loading; a strong whitish glare hides the eyes; "PD 65"
  shown before anything is measured (whether it is measured later was not checked)
- **Source:** `docs/research/r7-snapchat-and-big-platforms.md` 2.2;
  `results/rig/platforms/perfectcorp/`
- **Checked:** CONFIRMED, docs/06

**8.18** SEEN: EyeBuyDirect
- **Evidence (what the screenshots show):** 10.7 to 11.7 s after "Accept & Continue"; it asks "Are
  you a resident of either Illinois or Washington?" (states with biometric laws)
- **Source:** `docs/research/r5-hands-on-every-product.md` section 25
- **Checked:** CONFIRMED, docs/06

**8.19** SEEN: Lenskart's website
- **Evidence (what the screenshots show):** Not live: one photo; the whole product list dressed with
  the photo about 1.7 s after "TAKE PHOTO"; asks to take glasses off; no consent notice
- **Source:** `docs/research/r5-hands-on-every-product.md` section 22;
  `results/rig/survey/lenskart/sheet-photo.png`
- **Checked:** CONFIRMED, docs/06

**8.20** SEEN: Snap (its desktop tool Lens Studio, native, not web)
- **Evidence (what the screenshots show):** A stand-in frame held the eyes in 96 of 96 captures in
  four lights; Snap's eyewear template could not be downloaded (network block), so it is NOT TESTED
- **Source:** `docs/research/r7-snapchat-and-big-platforms.md` 1.1b (row 5.18)
- **Checked:** CONFIRMED, docs/06

**8.21** SEEN and COMPANY: the other big platforms
- **Evidence (what the screenshots show):** Amazon: sunglasses try-on in its iPhone app only; the
  desktop site shows a QR code; amazon.in/virtualtryon is "Page Not Found". Instagram/Meta: brand
  effects shut 14 Jan 2025 (row 4.3). TikTok: brand-made effects only. Pinterest: lipstick,
  eyeshadow, home decor. Google: "accessories aren't supported"
- **Source:** `docs/research/r7-snapchat-and-big-platforms.md` Part 2;
  `results/rig/platforms/amazon/`
- **Checked:** Amazon CONFIRMED, docs/06; the others are desk findings, not tested (blocked here,
  app only, or sign-in needed)

**8.22** SEEN: nothing we tested looks like a real photo
- **Evidence (what the screenshots show):** No product drew a shadow of the frame on the face; lens
  reflections were a stock picture or a whitish glare; arms stop short of the ear or lie over it.
  Judged by eye from screenshots, not measured
- **Source:** `docs/research/r5-hands-on-every-product.md` "Learned" 3;
  `docs/research/r7-snapchat-and-big-platforms.md` 1.5 and 2.2
- **Checked:** CONFIRMED for Fittingbox and Perfect Corp, docs/06; the rest judged by eye in the
  research file

### 8b. Measured numbers (MEASURED)

"Picture delay" is how far the try-on's camera picture is behind a plain video of the same
camera. "Glasses lag" is how far the glasses trail the face shown, on the smooth movements
only. "Tracking error" is the root-mean-square distance, in camera pixels, between where the
lenses sit and where the eyes truly are; the test face has its eyes 70 pixels apart.

**8.23** MEASURED: the measuring method was first proved on control pages with known answers
- **Evidence:** 17 of 18 control checks passed against limits written before the runs; the one
  failure: Chrome's "4x" CPU setting slowed the page 5.3 times, so CPU conditions are named by
  Chrome's setting, not as exact multiples
- **Source:** `results/rig/measure/control/check_controls-0611.txt`;
  `docs/research/r6-measurements.md` sections 2, 3, 7, 11
- **Checked:** 17 of 18 read in check_controls-0611.txt by checker v3 (docs/08); docs/06's final
  round saw only the 04:22 file

**8.24** MEASURED: Fittingbox start-up, head still (three runs)
- **Evidence:** 3.4 to 4.9 s from "I agree" to glasses; 14.9 MB downloaded by the first glasses,
  12.5 to 14.2 MB of it before "I agree"
- **Source:** `docs/research/r6-measurements.md` section 8
- **Checked:** CONFIRMED, docs/06

**8.25** MEASURED: Fittingbox shows half the camera's pictures and holds the picture back
- **Evidence:** 15 pictures a second (every second camera frame); picture delay 2.2 to 2.4 frames
  (72 to 81 ms); glasses lag 0 frames. Camera to glasses on screen: about 0.10 to 0.11 s (a real
  webcam's own delay and the screen's are not included)
- **Source:** `docs/research/r6-measurements.md` section 8
- **Checked:** CONFIRMED, docs/06

**8.26** MEASURED: Fittingbox tracking error
- **Evidence:** Still 0.3 px; nod 0.8 to 1.4; turn 1.3 to 2.2 (2 to 3.5% of the face size). The
  method's own floor: 0.05 to 0.21 px
- **Source:** `docs/research/r6-measurements.md` section 8
- **Checked:** CONFIRMED, docs/06

**8.27** MEASURED: Fittingbox gave the same head a different frame size in each session
- **Evidence:** Lens spacing 92.8, 88.1 and 83.6 px in three sessions (about 10% apart), against a
  true eye distance of 70 px; the lenses sit 9 to 13 px from the eye centres, mostly below and
  outside
- **Source:** `docs/research/r6-measurements.md` section 8; recomputed by the checker
- **Checked:** CONFIRMED, docs/06

**8.28** MEASURED: Fittingbox on the fast shake
- **Evidence:** Glasses missing in 67% to 83% of the shake pictures; gone 2.9 to 3.4 s each time; in
  every light
- **Source:** `docs/research/r6-measurements.md` section 8
- **Checked:** CONFIRMED, docs/06

**8.29** MEASURED: Fittingbox in other light
- **Evidence:** Side light: glasses lost for 2.9 s when the head turns toward the dark side. Dim and
  back light: no worse than front
- **Source:** `docs/research/r6-measurements.md` sections 8 and 8b
- **Checked:** CONFIRMED, docs/06

**8.30** MEASURED: Fittingbox under Chrome's simulated CPU slowdown (4x / 6x)
- **Evidence:** Start-up 7.9 / 10.8 s; 10 / 7.5 pictures a second; picture delay 197 / 292 ms; turn
  error 2.8 / 12.6 px
- **Source:** `docs/research/r6-measurements.md` section 8
- **Checked:** CONFIRMED, docs/06

**8.31** MEASURED: Fittingbox on Chrome's simulated "Slow 4G" network
- **Evidence:** About 95 s from opening the page to glasses (one run), including about 4 MB of the
  demo page's own pictures that a shop's page would not load
- **Source:** `docs/research/r6-measurements.md` sections 6 and 8
- **Checked:** CONFIRMED, docs/06, with the checker's note on the demo page's pictures

**8.32** MEASURED: Fittingbox's "under 400 milliseconds" claim
- **Evidence:** Holds if it means camera-to-glasses delay (about 0.1 s here); does not hold if it
  means time to first glasses (3.4 to 4.9 s); other meanings not measured
- **Source:** `docs/research/r6-measurements.md` section 8; Fittingbox's claim: "see glasses on the
  user's face under 400 milliseconds" (Luna page, row 2.3)
- **Checked:** CONFIRMED, docs/06

**8.33** MEASURED (one run): Auglio
- **Evidence:** 30 pictures a second; picture delay 1.73 frames (58 ms); glasses lag 0.25; turn /
  nod error 3.0 / 6.2 px; 0% missing in the shake; 7.9 s to glasses; 20.2 MB
- **Source:** `docs/research/r6-measurements.md` section 9
- **Checked:** CONFIRMED, docs/06

**8.34** MEASURED (one run): DeepAR ShopAR
- **Evidence:** 30 a second; 1.22 frames (41 ms); lag 0.12; turn / nod 2.8 / 17.3 px (the lenses sit
  above the eyes with the chin down); 0% missing; 6.1 s from opening the page; 6.6 MB
- **Source:** `docs/research/r6-measurements.md` section 9
- **Checked:** CONFIRMED, docs/06

**8.35** MEASURED (one run): Jeeliz
- **Evidence:** 30 a second; 2.19 frames (73 ms); lag 1.38; turn / nod 5.5 / 7.1 px; 0% missing; 2.9
  s; 7.2 MB
- **Source:** `docs/research/r6-measurements.md` section 9
- **Checked:** CONFIRMED, docs/06

**8.36** MEASURED (one run): Warby Parker
- **Evidence:** 30 a second; 1.01 frames (34 ms); lag 0.25; turn / nod 2.0 / 1.4 px; 0% missing;
  start 4.8 s or 11.2 s in two runs (not settled); 20.7 MB
- **Source:** `docs/research/r6-measurements.md` section 9
- **Checked:** CONFIRMED, docs/06

**8.37** MEASURED (one run): Acep TryLive
- **Evidence:** 30 a second; 0.73 frames (24 ms); lag 0.12; turn / nod 1.6 / 1.3 px on only about 10
  s of tracking; 36.0 s to glasses in this run; 12.9 MB
- **Source:** `docs/research/r6-measurements.md` section 9
- **Checked:** CONFIRMED, docs/06 (with the "few frames" caveat)

**8.38** MEASURED (one run): WebAR.rocks and VirtualTry, partly
- **Evidence:** 30 a second each; picture delay 0.32 (11 ms) and 1.44 frames (48 ms). Placement not
  valid: our lens finder cannot see tinted lenses or a clear lower rim
- **Source:** `docs/research/r6-measurements.md` section 9
- **Checked:** CONFIRMED, docs/06

**8.39** Not measured, with reasons on file
- **Evidence:** Camweara, GlamAR, Perfect Corp, KiXR, the other Shopify apps, Clearly, EyeBuyDirect,
  retailers reusing a measured engine; other products in other lights, on a slow CPU or network; a
  real webcam's and screen's delay; how real the glasses look; phones
- **Source:** `docs/research/skipped-and-why.md` (rows of 05:20 and 05:58)
- **Checked:** CONFIRMED that the reasons are recorded, docs/06

### 8c. What the tests say (JUDGEMENT)

**8.40** Start-up is slow for most products: from about 1 to 2 s (TryLive, one run) to about 39 s
(Zoff, one run on a busy laptop); Fittingbox needs 3.4 to 4.9 s and 14.9 MB (three runs), and about
95 s on simulated Slow 4G (one run)
- **Rests on rows:** 8.1 to 8.19, 8.24, 8.31

**8.41** Fittingbox's clearest failure is the fast head move, on its own demo, at Zenni and at
Mister Spex (Specsavers could not be placed; other sites not tested)
- **Rests on rows:** 4.15, 8.1 to 8.3, 8.28

**8.42** Fittingbox buys steadiness by showing every second picture and holding the picture back
about 2 frames; six others showed about 30 a second with less delay (one run each), so this laptop
allows it
- **Rests on rows:** 8.25, 8.33 to 8.38

**8.43** Turns and nods are where every product slips (1 to 17 px); still, tilt and near-far are
nearly perfect for the good ones
- **Rests on rows:** 8.26, 8.33 to 8.37

**8.44** Size is mostly a default, not measured: GlamAR uses 60 mm unless the shopper measures;
Perfect Corp shows "PD 65" before measuring; GlassFace's estimate drifted 11.5 mm; Fittingbox's
frame size changed about 10% between sessions on the same head
- **Rests on rows:** 8.6, 8.11, 8.17, 8.27

**8.45** Many failures are silent or misleading, and consent is handled very differently from site
to site
- **Rests on rows:** 4.16 to 4.21, 8.12, 8.15, 8.16, 8.18

**8.46** A weak CPU hurts a lot, and Chrome's slowdown cannot prove "runs on any PC": real low-end
devices must be tested
- **Rests on rows:** 8.30, section 0 limits

**8.47** The rig can now judge our own product the same way, frame by frame, against the truth
- **Rests on rows:** 8.23

## 9. Who to target first: the category and the audience

The category is fixed by the owner's goal: live 3D try-on for spectacles (prescription glasses
and sunglasses), not other products (section 1). The open question is which buyer to serve
first. Each option below has the evidence for it and against it.

**9.1** Option: Online eyewear sellers that buy their try-on (Zenni, Mister Spex, Specsavers run
Fittingbox: 5.2)
- **Evidence for:** At least one chose by a side-by-side test (5.1), so measured numbers can win. At
  Zenni and Mister Spex, Fittingbox took 6.7 to 12.4 s to glasses and dropped the glasses on the
  fast shake (8.2); at Specsavers about 27 s in back light (8.3). Its public plan stops at 200
  frames and 3,500 users a month; anything larger is a quote (6.3)
- **Evidence against:** Fittingbox has the frame library and chains as owners (5.3, 5.4); their 3D
  models may belong to the vendor, so switching costs them (2.12); none of them was asked
- **Rests on rows:** 5.1 to 5.4, 6.3, 8.2, 8.3, 2.12
- **Checked:** rows CONFIRMED as marked in them

**9.2** Option: Small sellers on Shopify
- **Evidence for:** Public prices and self-service (6.7); shops complain about the service of
  current apps (4.12)
- **Evidence against:** Crowded and cheap ($29 to $99 a month, 6.7); apps leave the store (4.11);
  few reviews per app, so probably few paying shops (a judgement from the research file, not
  checked)
- **Rests on rows:** 4.11, 4.12, 6.7
- **Checked:** partly not yet checked

**9.3** Option: The largest chains and sellers
- **Evidence for:** The money is there (6.5); the legal risk is theirs (2.10)
- **Evidence against:** They build their own (5.6, 5.7, 5.8) or own part of a vendor (5.4)
- **Rests on rows:** 2.10, 5.4, 5.6 to 5.8, 6.5
- **Checked:** CONFIRMED, docs/05

**9.4** Option: Use inside stores (on an ordinary tablet)
- **Evidence for:** Most glasses are bought in a store (2.25); stores are short of trained staff
  (2.18 to 2.21) and cannot stock every frame (2.23)
- **Evidence against:** Fittingbox itself says the in-store effect is "hard to measure" (2.24);
  in-store tools already exist (ZEISS's uses a nine-camera device, 2.23); no store manager was asked
- **Rests on rows:** 2.18 to 2.25
- **Checked:** CONFIRMED, docs/05

**9.5** Option: Sellers' own phone apps (a native kit)
- **Evidence for:** Fittingbox gives "no personalized support" for apps (2.14); Amazon's try-on
  lives only in its app (5.8)
- **Evidence against:** Each seller must ship our code inside its app; no seller's demand for this
  was found
- **Rests on rows:** 2.14, 5.8
- **Checked:** CONFIRMED, docs/05

**9.6** Option: Markets with cheap phones and slow networks
- **Evidence for:** Fittingbox recommends at least 4 Mbps (2.15); on our laptop it needed about 95 s
  to glasses on simulated Slow 4G (one run, 8.31) and showed 7.5 pictures a second at Chrome's
  simulated 6x slowdown (8.30)
- **Evidence against:** Local vendors already sell there (Camweara, KiXR, GlamAR: 5.10, 6.6, 6.8);
  nobody has measured any try-on on a real cheap phone, ours included
- **Rests on rows:** 2.15, 5.10, 6.6, 6.8, 8.30, 8.31
- **Checked:** CONFIRMED, docs/05 and docs/06

**Recommendation (JUDGEMENT).** Start with 9.1: online eyewear sellers that buy their try-on.
They already pay for it; at least one chose by a side-by-side test (5.1), and on their own sites
Fittingbox was slow to start and dropped the glasses on the fast shake in our tests (rendered head,
one laptop, one run per site; 8.2, 8.3). Offer them what the rig
can prove (10.1 to 10.3, 10.13), seller-owned 3D models (10.12), consent done right (10.9), and a
built-in A/B test (10.14). Add the in-store tablet mode (9.4) second, because it rests on the
same engine and the store is where most glasses are bought, in the US survey (2.25). Leave the largest chains
(9.3) and the cheap end (9.2) for later. Rests on rows 2.25, 5.1, 8.2, 8.3, 9.1 to 9.4, 10.1 to
10.3, 10.9, 10.12 to 10.14.

**Not known**, and it decides this choice: no seller or store manager was asked; what any
seller would pay is not known; how many sellers are unhappy with their current vendor is not
known; the size of each group is not known (section 12).

## 10. How to beat the existing companies

Each learning has its evidence and a target that the same test rig can check. The targets
are JUDGEMENT: set from what the best product did here, so that "better than Fittingbox" can
be proved on the same rig, frame by frame. Phones and real low-end computers are not measured
yet; every target needs that test too.

**10.1** Learning: Start fast and light
- **Evidence:** Fittingbox: 3.4 to 4.9 s and 14.9 MB to first glasses; about 95 s on simulated Slow
  4G. Jeeliz: 2.9 s and 7.2 MB; ShopAR 6.6 MB (rows 8.24, 8.31, 8.34, 8.35)
- **Target for our product (judgement):** First glasses under 1.5 s after the click; under 5 MB by
  the first glasses; usable on Slow 4G within about 15 s
- **Source:** `docs/04-PAINS-AND-SOLUTION.md` 4c; `docs/research/r6-measurements.md` sections 8, 9
- **Checked:** numbers CONFIRMED, docs/06

**10.2** Learning: Show every camera picture, with little delay
- **Evidence:** Fittingbox: 15 a second, picture held back 2.2 to 2.4 frames. Auglio, ShopAR, Warby
  Parker, TryLive, WebAR.rocks, VirtualTry: about 30 a second, 0.3 to 1.7 frames (one run each; rows
  8.25, 5.14)
- **Target for our product (judgement):** 30 a second; picture delay 1 frame or less; glasses lag
  0.25 frames or less
- **Source:** as above
- **Checked:** CONFIRMED, docs/06

**10.3** Learning: Never lose the face on fast head moves
- **Evidence:** Fittingbox loses the glasses in 67% to 83% of the shake pictures, about 3 s each
  time; four others lose none (rows 8.28, 5.15)
- **Target for our product (judgement):** 0% missing in the shake and under 5 px error there; back
  within 0.3 s if the face is ever lost
- **Source:** as above
- **Checked:** CONFIRMED, docs/06

**10.4** Learning: Train for large turns, nods and dark-side light
- **Evidence:** Every product slips on turns and nods (1 to 17 px; row 8.43). Google's face model
  card puts "faces > 80° rotated" out of scope (second-hand summary). One small study (one person,
  24 trials): at large angles Google's tracker had a mean error of 11.00 degrees on turns, against
  5.62 for a research method (3DDFA_V2). Published limits: "turn their heads up to 60 degrees side
  to side and 45 degrees up and down" (Perfect Corp); "Max angle [deg] 60" (DeepAR's glasses
  try-on); 80 degrees (Banuba, for its face tracking in general). No vendor's limit was tested by us
- **Target for our product (judgement):** Turn and nod error under 1.5 px on the rig
- **Source:** `docs/research/r6-measurements.md`;
  https://huggingface.co/litert-community/MediaPipe-FaceLandmarker (2026-12-10 23:49);
  https://pmc.ncbi.nlm.nih.gov/articles/PMC9502716/ (23:51)
- **Checked:** CONFIRMED, docs/05 and docs/06 (the study is weak: one person; its angle limits were
  not checked)

**10.5** Learning: Run well on weak devices
- **Evidence:** Fittingbox at Chrome's simulated 6x slowdown: 7.5 pictures a second, 292 ms picture
  delay, 12.6 px turn error (row 8.30). Chrome's slowdown does not reach background workers
- **Target for our product (judgement):** At 6x: 15 a second or more and turn error under 3 px; then
  the same on a real cheap Android phone and an old PC
- **Source:** `docs/04-PAINS-AND-SOLUTION.md` 4c
- **Checked:** CONFIRMED, docs/06

**10.6** Learning: Give true size by default, and the same size every time
- **Evidence:** Fittingbox sizes from an average by default (2.3) and rolled back its automatic size
  (4.4); its frame size changed about 10% between sessions on the same head (8.27). Google's iris
  method: the iris is "11.7 ± 0.5 mm"; 4.3% mean error in camera-to-face distance on over 200
  people, with the camera's focal length known. "About 2.6 mm on the pupil distance" is arithmetic,
  not a measurement
- **Target for our product (judgement):** The same head gets the same frame size in every session
  (within 2%); then a measured size error against a head of known size (needs a rig head in known
  millimetres, with open eyes)
- **Source:** Google research blog on MediaPipe Iris (research.google, 2026-12-10 23:49);
  `docs/04-PAINS-AND-SOLUTION.md` 4b row 5
- **Checked:** CONFIRMED, docs/05 (with its caution on the 2.6 mm)

**10.7** Learning: Serve people who wear glasses
- **Evidence:** Specsavers chose a vendor for glasses removal (5.1); every removal maker names cases
  where it fails (4.14); two retailers use a recorded video instead (2.5); Zenni says its try-on
  works "while wearing your current glasses"
- **Target for our product (judgement):** Order of risk: (a) a recorded video taken with glasses
  off, then watched with them on; (b) "try over your own glasses"; (c) live removal only after it
  passes rimless, tinted and turned-head cases on the rig
- **Source:** `docs/04-PAINS-AND-SOLUTION.md` 4b row 8
- **Checked:** facts CONFIRMED, docs/05; the order is JUDGEMENT

**10.8** Learning: Look like a photo by default, not as a paid extra
- **Evidence:** No product we tested drew a shadow on the face (8.22). Fittingbox's shadows come
  only "for Premium Experience licenses" (6.3); its patent describes lenses the picture shows
  through and shadows on the face
- **Target for our product (judgement):** Shadow on the face, lens look and arm-to-ear contact by
  default; judged blind against real photos
- **Source:** Fittingbox patent US10042188B2, https://patents.google.com/ (2026-12-10 23:49)
- **Checked:** CONFIRMED, docs/05 and docs/06

**10.9** Learning: Get consent right, and fail clearly
- **Evidence:** No consent at several products; Warby Parker tracks before its box is ticked (4.20);
  TryOnMe's wrong "allow permissions" message (4.17); GlassOn's demo fails with no error (4.16);
  class actions over face scans (2.10)
- **Target for our product (judgement):** The camera starts only after consent; works on a 640x480
  camera; every failure says what went wrong and what to do
- **Source:** `docs/04-PAINS-AND-SOLUTION.md` 4c
- **Checked:** CONFIRMED, docs/06

**10.10** Learning: Run from the seller's own web address
- **Evidence:** Vendor and social sites (snapchat.com, perfectcorp.com, Instagram, TikTok, Ray-Ban)
  are blocked on this PC's network; Fittingbox offers faster hosting as an extra module, "Premium
  Hosting" (its price is not on the page)
- **Target for our product (judgement):** Served from the seller's web address; no third-party
  domain needed while it runs
- **Source:** `docs/research/r7-snapchat-and-big-platforms.md` 1.2 and Part 2; Luna page (row 2.3)
- **Checked:** network blocks CONFIRMED, docs/06; Luna page CONFIRMED, docs/05

**10.11** Learning: Keep the face on the device
- **Evidence:** Amazon: "Your photos are stored only on your device and are not uploaded to or
  stored by Amazon"; Warby Parker says: "We do not store this data" (its claim). The law cases in
  2.10
- **Target for our product (judgement):** No face data leaves the phone or computer, and a network
  log can show it. Whether that is enough under the Illinois law is not known (section 12)
- **Source:** `results/rig/platforms/amazon/01_uk_virtualtryon.png`; Warby Parker's consent text in
  our test screenshot `results/rig/survey/warbyparker/front/b55_t044009.jpg` (rendered head, no real
  face); also `docs/02` 4.1 (owner's screenshot warbyparker_02_consent-text.png, not shared)
- **Checked:** Amazon CONFIRMED, docs/06; Warby Parker's words seen in the test screenshot by the
  lead; whether they are true is not checked

**10.12** Learning: Let the seller own its 3D frames, and make them fast
- **Evidence:** Sellers pay per frame and may not own the models (2.12); 1,000 frames took about a
  quarter (2.13). Fittingbox makes a frame from 2 photos in "less 1 minute", but "We cannot ensure
  quality rendering for thin-framed or rimless glasses, sports-style frames"
- **Target for our product (judgement):** The seller owns every model it pays for. Accuracy of our
  own photo-to-3D to be measured against a frame of known size (no number yet)
- **Source:** https://fittingbox.com/en/digital-frames/3d-digitization and its 3D-from-photo page
  (2026-12-11 00:17)
- **Checked:** CONFIRMED, docs/05

**10.13** Learning: Publish measured numbers
- **Evidence:** Not found by us: any vendor that publishes its delay (some publish frame rates and
  head-turn limits); a 2026 review of the field finds "no independent complete capture-to-display
  latency measurement"
- **Target for our product (judgement):** Run every release through the same rig and publish the
  numbers
- **Source:** https://www.mdpi.com/2079-9292/15/22/5282 (2026-12-10 23:53);
  `docs/research/r2-platforms-india-retailers.md` finding 4
- **Checked:** CONFIRMED, docs/05

**10.14** Learning: Let the seller prove the effect
- **Evidence:** The only A/B test found was reported by the vendor (2.17); Specsavers chose after a
  side-by-side test (5.1)
- **Target for our product (judgement):** A built-in A/B test in every install (half the shoppers
  with try-on, half without)
- **Source:** rows 2.17, 5.1
- **Checked:** CONFIRMED, docs/05

**What we will NOT claim as new**, because others already do it:

**10.15** JUDGEMENT: beating Fittingbox on frame rate and on the fast head move is not new
- **Evidence:** Auglio, ShopAR and Warby Parker already show 30 pictures a second, and they kept the
  glasses through the shake (5.14, 5.15)
- **Source:** `docs/04-PAINS-AND-SOLUTION.md` section 5, first point
- **Checked:** numbers CONFIRMED, docs/06

**10.16** COMPANY: face tracking is free
- **Evidence:** Google's MediaPipe face model: "License: apache-2.0", 3.76 MB, runs in a browser;
  Lenskart's own website loads it (CODE: "@mediapipe/face_mesh@0.4")
- **Source:** https://huggingface.co/litert-community/MediaPipe-FaceLandmarker (2026-12-11 00:17);
  lenskart.com/corporate/ourtech (2026-12-10 23:46)
- **Checked:** CONFIRMED, docs/05

**10.17** COMPANY: glasses removal, 3D from photos, room-light estimation, true size on Face ID
iPhones, and shadows already exist somewhere
- **Evidence:** Removal: Fittingbox, Perfect Corp, Snap (4.14). 3D from 2 or 3 photos: Fittingbox,
  Perfect Corp, Auglio, Camweara and others. Room light and an invisible head shape for the arms:
  Snap's template. True size: Snap "True Size is only supported on Apple devices that support Face
  ID". Shadows: Fittingbox, paid
- **Source:** rows 4.14, 6.3, 6.6, 10.12; developers.snap.com eyewear template (2026-12-11 00:12)
- **Checked:** removal, Snap and Fittingbox's 2 photos CONFIRMED, docs/05; the other photo-to-3D
  claims from the research files, not yet checked; Perfect Corp's photo-to-3D NOT FOUND by docs/05
  (its releases could not be opened)

**10.18** JUDGEMENT: what no product we tested does is all of these together, by default: a shadow
on the face, a size that is measured and stays the same, a fast start on a slow network, and clear
consent and failure messages. Whether shoppers or sellers will pay for that is not known
- **Evidence:** Rows 8.22, 8.27, 8.40, 8.45; no seller was asked (section 12)
- **Source:** `docs/04-PAINS-AND-SOLUTION.md` section 5
- **Checked:** a judgement; not checkable

## 11. Traps to avoid

Ideas that the evidence shows are traps. Each "trap" is our JUDGEMENT; the evidence beside it
is not.

**11.1** Trap (judgement): Building the product on a social platform (Snapchat, Instagram)
- **Evidence:** Snap closed its retail try-on unit (4.1); Meta shut all brand-made effects on 14 Jan
  2025 (4.3). Snap's web kit needs Snap's approval: "Camera Kit is available through an application
  and approval process". On the web Snap gives no true depth: "Face True Depth: Camera Kit Mobile
  Supported, Camera Kit Web Unsupported". snapchat.com, Instagram and TikTok are blocked on this
  PC's network
- **Source:** rows 4.1, 4.3; developers.snap.com compatibility page (2026-12-11 02:40); Snap Camera
  Kit blog, 5 May 2026 (saved `work/pages/` by the research agent);
  `docs/research/r7-snapchat-and-big-platforms.md` 1.2
- **Checked:** CONFIRMED, docs/05 and docs/08; network block CONFIRMED, docs/06

**11.2** Trap (judgement): Competing only on tracking smoothness
- **Evidence:** Others already show 30 pictures a second and keep the glasses on fast moves (10.15),
  yet Fittingbox is the one large chains chose and bought into (5.1 to 5.4). Snap: generative AI
  "made it harder for us to differentiate" (4.1)
- **Source:** rows 10.15, 5.1 to 5.4, 4.1
- **Checked:** CONFIRMED, docs/05 and docs/06

**11.3** Trap (judgement): Showing a size taken from an average, a gender or a default as if it were
the shopper's size
- **Evidence:** Fittingbox: average pupil distance by default (2.3), gender selection until Dec 2026
  (4.4). GlamAR: "Default PD: 60mm" (8.6). Perfect Corp: "PD 65" before anything is measured (8.17).
  Shoppers say the frame looks the wrong size (2.1); Clearly admits it (2.2)
- **Source:** rows named
- **Checked:** CONFIRMED, docs/05 and docs/06

**11.4** Trap (judgement): True size only where the phone has a depth camera
- **Evidence:** Snap: "True Size is only supported on Apple devices that support Face ID". Warby
  Parker's 2019 launch: "iPhone X or later" only (4.6). Topology's face scan: "Device with FaceID
  required"
- **Source:** developers.snap.com Lens Studio 4.55.1 eyewear template (2026-12-11 00:12); row 4.6;
  App Store "3-D Face Scan" (2026-12-10, `docs/research/r1-eyewear-specialists-and-open-source.md`)
- **Checked:** CONFIRMED, docs/05 and docs/08

**11.5** Trap (judgement): Making WebGPU (the newest browser graphics path) the base on Android
- **Evidence:** Google: WebGPU is on by default only "on devices running Android 12 and greater
  powered by Qualcomm and ARM GPUs". Share of world browser use with support: WebGPU 86.74% (plus
  3.25% partial), against WebGL 2 at 97.26% and WebAssembly SIMD at 96.75%
- **Source:** https://developer.chrome.com/blog/new-in-webgpu-121 (2026-12-11 00:09); caniuse data
  files (00:16)
- **Checked:** CONFIRMED, docs/05

**11.6** Trap (judgement): Counting on several processor cores inside a shop's page
- **Evidence:** Browser threads need shared memory, and "To use shared memory your document must be
  in a secure context and cross-origin isolated" (two special headers on the seller's site). A
  try-on added to a shop's page by one script line may not be able to set them, and then runs on one
  core (JUDGEMENT)
- **Source:**
  https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SharedArrayBuffer
  (2026-12-11 00:18)
- **Checked:** CONFIRMED, docs/05

**11.7** Trap (judgement): Treating Chrome's simulated slowdown as proof that it "runs on any PC"
- **Evidence:** Chrome's "4x" setting slowed the page 5.3 times; its slowdown does not reach the
  page's background workers (8.23, 8.46)
- **Source:** `docs/research/r6-measurements.md` sections 3 and 7
- **Checked:** CONFIRMED, docs/06

**11.8** Trap (judgement): Starting with live removal of the shopper's own glasses
- **Evidence:** Every maker names cases where its removal fails (4.14). A 2022 research method fails
  on "extreme head pose or eyeglasses with colored lenses". A 2026 preprint by Google authors runs
  at 27.68 frames a second, but measured on still face images, on hardware not named: not evidence
  for a phone. Not found by us: live removal that runs on a cheap phone
- **Source:** arxiv 2203.10474 (2026-12-11 00:09); https://arxiv.org/html/2608.20212 (00:17)
- **Checked:** CONFIRMED, docs/05 (with its caution on the preprint)

**11.9** Trap (judgement): Assuming that try-on raises sales, and selling on that
- **Evidence:** No independent controlled test found (2.27); the one A/B test was reported by the
  vendor (2.17). Fittingbox's 2017 article claims "increases customer conversion rate from 40% to
  60%" citing only "Research tells us". Vendor figures compare shoppers who chose to use try-on with
  those who did not; those shoppers were already more interested (JUDGEMENT)
- **Source:** rows 2.17, 2.27;
  https://www.aop.org.uk/ot/features/2017/12/29/how-do-i-use-virtual-technology-to-help-patients-choose-spectacles
- **Checked:** CONFIRMED, docs/05

**11.10** Trap (judgement): Building the engine first and leaving the 3D frame catalogue for later
- **Evidence:** "The real work is in building the 3D catalogue" (2.13); Fittingbox has 195,000+
  frames ready (5.3); a newcomer starts with none
- **Source:** rows 2.13, 5.3
- **Checked:** CONFIRMED, docs/05

**11.11** Trap (judgement): Training our own model on face datasets that forbid company use
- **Evidence:** 300-W: "Commercial use (i.e., use in training commercial algorithms) is not
  allowed"; CelebA: "non-commercial research purposes only"; FFHQ: CC BY-NC-SA 4.0; FLAME (all but
  "FLAME 2023 Open") forbids training commercial networks. Allowed: FLAME 2023 Open, Google's GNM
  head (Apache 2.0)
- **Source:** dataset and licence pages (2026-12-11 00:10 to 00:17); `docs/04-PAINS-AND-SOLUTION.md`
  4b row 9
- **Checked:** CONFIRMED, docs/05

**11.12** Trap (judgement): Competing on price
- **Evidence:** The low end is already about $1,000 a year (Camweara) and $29 to $99 a month on
  Shopify (6.6, 6.7); Amazon and Snap give it free (6.11)
- **Source:** rows named
- **Checked:** CONFIRMED, docs/05 (in part; see each row)

**11.13** Trap (judgement): Using market-size figures from paid market reports
- **Evidence:** One report says the market "was valued at $ 21.8 Billion in 2026"; the checker
  judged it not believable for this niche, and we use no number from it
- **Source:** verifiedmarketreports.com (2026-12-11 00:01)
- **Checked:** the checker's warning, docs/05

**11.14** Trap (judgement): Per-frame generative AI (making each video frame with a generative
model)
- **Evidence:** The frontier labs' live models take at most 1 picture a second or no video; their
  picture models take one request per picture, from under 2 s (Google's target for its fastest) to
  up to 2 minutes (OpenAI's upper bound); at list prices about $10.80 to $108 per shopper-minute;
  the face must leave the device; no maker promises the exact product (7.0, rows S1, S3, S5, S6).
  But a start-up already sells live generative try-on, at a speed it claims and we did not test
  (F1.12a, F8.1 to F8.4), so this gap may close
- **Source:** section 7
- **Checked:** see section 7 and `docs/08-REPORT-CHECK.md`

## 12. What is not proven, and what was not tested

**12.1** Not proven or not tested: Any try-on on a phone (Android or iPhone), or on a real low-end
computer
- **Why (evidence):** All tests ran on one laptop in Chrome; Chrome's simulated slowdown does not
  reach the page's background workers (8.23)
- **Source:** `docs/03-EXISTING-PRODUCTS.md` "Not answered yet"; `docs/research/r6-measurements.md`
  section 10
- **Checked:** CONFIRMED, docs/06

**12.2** Not proven or not tested: Speed of any try-on, ours or anyone's, in a browser on a cheap
Android phone
- **Why (evidence):** Not published by anyone we found; not measured by us
- **Source:** `docs/04-PAINS-AND-SOLUTION.md` section 6
- **Checked:** a "not found"

**12.3** Not proven or not tested: Snap's own eyewear template
- **Why (evidence):** snapchat.com and Snap's sample library are blocked on this PC's network
  ("Couldn't load sample projects"; its log: "Tls handshake failed")
- **Source:** `docs/research/skipped-and-why.md` (2026-12-11 03:03)
- **Checked:** CONFIRMED that it was blocked, docs/06

**12.4** Not proven or not tested: Measured numbers for Camweara, GlamAR, Perfect Corp, KiXR, the
other Shopify apps, Clearly, EyeBuyDirect, and the retailers that reuse an engine already measured
- **Why (evidence):** A reason is recorded for each (wrong button clicked twice, a product dialog
  instead of the try-on, a panel too small to read, a face scan needed at close range, a one-time
  store pass, long click paths, limited usage time)
- **Source:** `docs/research/skipped-and-why.md` (05:20 and 05:58)
- **Checked:** CONFIRMED that the reasons are recorded, docs/06

**12.5** Not proven or not tested: Size from the iris, and the arm hidden under hair
- **Why (evidence):** The test head has closed eyes and no hair
- **Source:** `scripts/rig/README.md`; `docs/03-EXISTING-PRODUCTS.md` "Limits of these tests"
- **Checked:** CONFIRMED, docs/06

**12.6** Not proven or not tested: How real each try-on looks
- **Why (evidence):** Judged by eye from screenshots only; no blind test against real photos was run
- **Source:** `docs/03-EXISTING-PRODUCTS.md` "Not answered yet"
- **Checked:** stated as a limit in the research files

**12.7** Not proven or not tested: The full delay a shopper feels
- **Why (evidence):** Our delay numbers leave out a real webcam's own delay and the screen's
- **Source:** `docs/research/r6-measurements.md` sections 1 and 8
- **Checked:** CONFIRMED, docs/06

**12.8** Not proven or not tested: Warby Parker's start-up time
- **Why (evidence):** Two runs gave 4.79 s and 11.15 s; the second is not explained
- **Source:** `docs/research/r6-measurements.md` section 9
- **Checked:** CONFIRMED as "not settled", docs/06

**12.9** Not proven or not tested: Most products were run once
- **Why (evidence):** Fittingbox was measured three times and Warby Parker's start-up twice (12.8);
  Fittingbox's three start-up runs differed by about 1.5 s (3.4 to 4.9 s), so small differences
  between products may be noise
- **Source:** `docs/research/r6-measurements.md` section 6; docs/06 round 9 row 7
- **Checked:** CONFIRMED, docs/06

**12.10** Not proven or not tested: Re-reading the measured screen pictures
- **Why (evidence):** The screen pictures were deleted after analysis (6.4 GB), so the step that
  reads them cannot be run again; the steps after it were re-run with the final scripts (controls
  again 17 of 18)
- **Source:** `docs/research/r6-measurements.md` section 11; `docs/03-EXISTING-PRODUCTS.md`
- **Checked:** CONFIRMED, docs/03 and docs/06

**12.11** Not proven or not tested: Sites blocked on this PC's network
- **Why (evidence):** Ray-Ban, Sunglass Hut, Ace & Tate, JINS, Titan Eye Plus, ModiFace, Visage
  Technologies, metadome.ai, perfectcorp.com, snapchat.com, Instagram, TikTok: the secure connection
  fails at the start
- **Source:** `docs/research/r2-platforms-india-retailers.md` "What I could not check";
  `docs/research/r7-snapchat-and-big-platforms.md` 1.2 and Part 2
- **Checked:** CONFIRMED for the ones re-tried, docs/06

**12.12** Not proven or not tested: What shoppers say on Reddit, Trustpilot and Quora, and on
LinkedIn and X
- **Why (evidence):** Reddit and Trustpilot forbid automated reading in their robots.txt files;
  Quora forbids its search, and search engines showed no Quora page; LinkedIn and X need a login.
  The only first-hand shopper posts read are App Store reviews
- **Source:** `docs/04-PAINS-AND-SOLUTION.md` "The biggest gaps"
- **Checked:** CONFIRMED, docs/05 (Trustpilot)

**12.13** Not proven or not tested: What sellers, store managers and shoppers would say, and what a
seller would pay
- **Why (evidence):** Nobody was asked. No post by a store manager or optician was found
- **Source:** `docs/04-PAINS-AND-SOLUTION.md` sections 4b row 12 and 6
- **Checked:** not asked

**12.14** Not proven or not tested: That try-on raises sales or cuts returns
- **Why (evidence):** No independent controlled test found; one A/B test reported by a vendor
  (2.17); no published return rate for glasses bought online
- **Source:** rows 2.17, 2.27
- **Checked:** CONFIRMED as corrected, docs/05

**12.15** Not proven or not tested: Whether keeping the face data on the device is enough under the
Illinois law; India's data protection law
- **Why (evidence):** Not checked; India's law could not be read from its text (the government page
  gave "404 Page not found")
- **Source:** `docs/04-PAINS-AND-SOLUTION.md` section 6; `docs/research/skipped-and-why.md`
  (2026-12-11 00:09)
- **Checked:** not checked

**12.16** Not proven or not tested: Whether a web page can get the camera's focal length, which the
iris method of true size needs
- **Why (evidence):** Not tested
- **Source:** `docs/04-PAINS-AND-SOLUTION.md` section 6
- **Checked:** not tested

**12.17** Not proven or not tested: Fittingbox's revenue; what large buyers pay Fittingbox or
Perfect Corp; whether Perfect Corp's going-private deal has closed; which clients made KiXR's
claimed 50 million sessions
- **Why (evidence):** Not public, by quote only, or not checked
- **Source:** rows 6.3, 4.9, 6.8
- **Checked:** not public or not checked

**12.18** Not proven or not tested: Lenskart's phone app: live or photo
- **Why (evidence):** Its own pages disagree (store listing: "upload your image"; technology page:
  "in real time"); no phone test was run
- **Source:** `docs/02-TRY-ON-EVIDENCE.md` 3.2
- **Checked:** CONFIRMED that they disagree, docs/05

**12.19** Not proven or not tested: Funding and shop reviews for every small company
- **Why (evidence):** Covered for the main names only
- **Source:** `docs/03-EXISTING-PRODUCTS.md` "Not answered yet"
- **Checked:** stated as a limit

**12.20** Not proven or not tested: Our own product
- **Why (evidence):** Nothing is built. Every target in section 10 is untested; the rig is ready to
  test it
- **Source:** `docs/04-PAINS-AND-SOLUTION.md` section 6
- **Checked:** nothing to check yet

**12.21** Not proven or not tested: Why frontier AI models have not replaced live try-on
- **Why (evidence):** Researched separately (r9) and merged as section 7
- **Source:** section 7
- **Checked:** merged

## 13. 4D (3D + time): what it is, and which deep problems it can solve

Added on 2026-12-11 (about 11:30), from two research files:
`docs/research/r10-what-is-4d.md` (what 4D means) and
`docs/research/r11-4d-fit-while-moving.md` (fit while the face moves, and whether 4D solves the
deep problems). The owner's question: "may by 4d research solve some deep level problem". These
statements were first written without a separate checker; checker v4 checked each one on
2026-12-11 from 11:47 (`docs/09-REPORT-CHECK-SECTIONS-13-15.md`), and each Checked line now gives
its verdict.

**13.1** 4D means 3D + time: a 3D shape that moves or changes, recorded or shown over time. It is
not a fourth direction in space
- **Evidence:** "adds the concept of time to a 3D representation to show how a scene changes over
  time"; a survey: "3D geometry evolving over time while exhibiting motion and interaction"
- **Source:** https://en.wikipedia.org/wiki/4D_reconstruction ; https://arxiv.org/pdf/2507.21045
  (search results, 2026-12-11 10:20)
- **Checked:** checked by checker v4 (docs/09): NOT CHECKABLE NOW (search-result text, no saved
  copy); the words match r10 section 1; no change

**13.2** 4D is worth it where something moves and a single 3D snapshot gives a wrong answer
because of that movement (JUDGEMENT, from the examples in the evidence)
- **Evidence:** Medicine: a normal 3D scan blurs a tumour that moves with breathing; 4D CT scans
  the whole breathing cycle ("erroneous anatomical information that propagates as a systematic
  error during planning and delivery"). Faces, as a camera-rig company says of itself: "A device
  that fits perfectly on a static 3D scan can shift, pinch, or lose optical alignment during
  natural daily use" (3dMD, which sells multi-camera hardware)
- **Source:** https://pmc.ncbi.nlm.nih.gov/articles/PMC4153750 (search result); https://3dmd.com/?p=6904
  (read 2026-12-11 10:26; saved `work/pages/3dmd.com/4d-3dmd-device-fit.txt`)
- **Checked:** CONFIRMED by checker v4 (docs/09): the 3dMD quote in the saved copy line 27, its
  multi-camera rigs line 47; the CT quote is search-result text, as said (earlier: the 3dMD quote
  read by the lead in the saved copy)

**13.3** A live try-on is already "3D over time" in the plain sense, so going from 3D to 4D is not
one switch
- **Evidence:** a live try-on finds the head's 3D position in every camera picture and draws the
  3D frame: 15 to 30 pictures a second in our measurements (section 8)
- **Source:** section 8 of this report
- **Checked:** CONFIRMED by checker v4 (docs/09): 15 a second for Fittingbox (row 8.25), 30 a second
  for six others (rows 8.33 to 8.38, one run each) (earlier: the numbers CONFIRMED, docs/06)

**13.4** Not found by us: any try-on product, or paper, that simulates or shows the virtual frame
moving on a face that is smiling or talking (a study of real eye-tracking glasses moving with speech
is in 13.5)
- **Evidence:** patents by Google, Bespoke (the publisher of Topology's app) and Amazon place the
  frame on a still head; Google's contact-point patents (US 11600051, 12718493) include a "device
  slippage tolerance"; Bespoke's US 9703123 balances gravity against grip until the frame comes to
  rest. Fittingbox's paid "Premium Positioning" is, by its own page, "A more accurate positioning of
  the temples of the frame when the face moves". Meta sold its display glasses only by reservation
  in a few stores, with a demo appointment, "to make sure customers get the glasses and band that's
  perfect for them" (Meta, quoted by Engadget, 30 September 2025)
- **Source:** `docs/research/r11-4d-fit-while-moving.md` statements 1.1 to 1.7, 1.12, 1.13 (saved
  patent copies in `work/pages/patents.google.com/`; Engadget saved
  `work/pages/www.engadget.com/engadget-meta-rayban-display-how-to-buy.txt` lines 117, 122, 124)
- **Checked:** checked by checker v4 (docs/09): PARTLY RIGHT; the "not found" narrowed to a
  simulated or shown try-on frame (13.5's study shows real glasses moving), Fittingbox's words given
  as its own claim, Meta's "only after an in-store fitting" changed to the Engadget page's words and
  date. Patent quotes found in the saved copies ("slippage tolerance" in both Google copies)

**13.5** Talking and raising the eyebrows move glasses-shaped devices on the face, but no study
found by us gave the slip in millimetres
- **Evidence:** one eye-tracking study (2020, four eye-tracking glasses set-ups): talking and
  raising the eyebrows moved the glasses enough to add 0.8 to 3.1 degrees of gaze error in two of
  the four set-ups; the other two "remained stable". A study measuring slip in millimetres was not
  found by us (three searches)
- **Source:** `docs/research/r11-4d-fit-while-moving.md` statements 1.11, 1.14 (saved
  `work/pages/pmc.ncbi.nlm.nih.gov/pmc7280360-eyetracker-slippage.txt` line 89)
- **Checked:** checked by checker v4 (docs/09): PARTLY RIGHT; added that the 0.8 to 3.1 degrees
  came from two of four set-ups (the other two stayed stable) and "by us (three searches)"

**13.6** COMPANY: sellers name the moving face as the moment glasses go wrong, and sell separate
frame lines for low nose bridges
- **Evidence:** Zenni: "The bottom of your glasses touches your cheeks when you smile or talk";
  "Your frames tend to slide down your nose throughout the day". Warby Parker, on its page about
  low-bridge sunglasses: on lower or flatter nose bridges "standard frames may slide, rest on the
  cheeks, or sit too low on the face"; "Your frames slide down within minutes, no matter how often
  you push them up"
- **Source:** https://www.zennioptical.com/blog/bridging-the-gap/ (read 2026-12-11 10:54 through
  the assistant's web reader; no saved copy); https://www.warbyparker.com/learn/low-bridge-fit
  (read 10:26; saved `work/pages/www.warbyparker.com/4d-warby-low-bridge.txt`)
- **Checked:** checked by checker v4 (docs/09): PARTLY RIGHT (small); Warby Parker quotes found in
  the saved copy lines 33 and 44, whose page is about low-bridge sunglasses (now said); the Zenni
  quotes NOT CHECKABLE NOW (no saved copy). Earlier: the Warby Parker quotes read by the lead

**13.7** How often fit goes wrong: only one number was found, from a company that sells fitting
technology
- **Evidence:** a 2019 online survey by Fuel3D of 4,536 adults in the UK and USA: "nearly half" of
  eyewear purchases are returned or adjusted for poor fit (one figure for both). A count of how
  many people have a low nose bridge (in India or anywhere) was not found by us (three searches)
- **Source:** 2020mag.com article on the Fuel3D survey (saved
  `work/pages/2020mag.com/2020mag-fuel3d-26-billion-poor-fit.txt` lines 75, 76); r11 4.5, 4.6
- **Checked:** checked by checker v4 (docs/09): PARTLY RIGHT (small); the survey's limits (UK and
  USA, returned and adjusted counted together) and "by us" added. Earlier: "nearly half" found by
  the lead in the saved copy; the survey itself not opened

**13.8** An ordinary camera can follow the cheeks and jaw every picture, but cannot measure the
nose-bridge shape with proof
- **Evidence:** Google's MediaPipe face tracker (Apache-2.0 licence, company use allowed) gives 52
  expression scores for every picture, called "52 ARKit expression blendshapes" (its page names
  jawOpen among them; Apple's ARKit set has cheek-raise scores, "cheekSquint"; that MediaPipe's 52
  are exactly Apple's names was not checked). On a public test of face shape from
  photos against real 3D scans (NoW, true size kept): the best result is 0.97 mm median error
  (TokenFace), MICA 1.08, DECA 1.35, and simply using the average FLAME face scores 1.49 mm
- **Source:** `docs/research/r11-4d-fit-while-moving.md` statements 2.1 to 2.4; NoW metrical
  leaderboard (saved `work/pages/now.is.tue.mpg.de/now-metrical-leaderboard.txt`)
- **Checked:** checked by checker v4 (docs/09): PARTLY RIGHT; "cheek-raise" is not on Google's
  page (no "cheek" in the saved guide), so the scores are now named as the page names them. NoW
  numbers re-read (saved copy lines 18, 30 to 31, 68 to 69); Apache-2.0 in the saved MediaPipe
  repository page line 104. Earlier: the NoW numbers read by the lead (lines 30 to 71)

**13.9** Three of the four single-camera 3D face methods whose licences were read, and every
moving-face dataset whose terms were read, forbid company use; so our own data would be needed
(JUDGEMENT)
- **Evidence:** DECA, MICA and EMOCA forbid company use; SMIRK's code is MIT; TokenFace's licence
  not checked. VOCASET, COMA, Multiface and FaceScape forbid company use; NeRSemble's terms were not
  on the page read, and D3DFACS was not checked
- **Source:** `docs/research/r11-4d-fit-while-moving.md` statements 2.5 to 2.7, 3.3 to 3.5 (saved
  licence copies in `work/pages/raw.githubusercontent.com/`, `voca.is.tue.mpg.de/`,
  `coma.is.tue.mpg.de/`, `github.com/facescape-github.txt`)
- **Checked:** checked by checker v4 (docs/09): PARTLY RIGHT; "most good methods" made "three of
  the four whose licences were read", NeRSemble and D3DFACS given as r11 states them. Licence words
  found in the saved copies (DECA, MICA, EMOCA line 2; SMIRK line 1; Multiface line 1; VOCASET line
  20; COMA line 11; FaceScape line 163)

**13.10** Our test head could be made to smile and talk with a head model that allows company use
(not tried: no files downloaded)
- **Evidence:** FLAME 2023 Open: "the right to share and adapt the model for any purpose, including
  commercial use" with credit (released November 2025); FLAME's skin texture is non-commercial.
  Google's GNM Head is Apache 2.0, with expressions, eyeballs, teeth and tongue
- **Source:** FLAME licence page (saved `work/pages/flame.is.tue.mpg.de/flame-model-license.txt`);
  `docs/research/r11-4d-fit-while-moving.md` statements 3.1, 3.2
- **Checked:** checked by checker v4 (docs/09): PARTLY RIGHT; heading said "can be made" for a
  step not tried, now "could be made (not tried)". FLAME words in the saved licence line 61, the
  November 2025 release in `flame-home.txt` lines 26 to 27, the texture's BY-NC-SA in
  `flame-texture-license.txt` line 15; GNM Head's Apache 2.0 and "eyeballs, teeth and tongue" in
  `work/pages/github.com/google-gnm-github.txt` lines 157, 168. Earlier: the FLAME licence words
  read by the lead

**13.11** JUDGEMENT: using time (4D) can help three deep problems (none of the three tested by us)
- **Evidence:** (1) **A personal face shape and size, kept and refined over a session and across
  visits.** This targets Fittingbox's size swing of about 10% across three sessions (8.27). A 2026 paper
  (RealDenseFace): "As more informative keyframes are added ... the neutral reconstruction error
  decreases", but its live speed, 84 pictures a second, was on an RTX 4090, a top desktop graphics
  card. (2) **Shaking without lag:** a speed-adaptive smoothing filter (the "One Euro filter",
  free under BSD and MIT licences) "to minimize jitter and lag"; a developer forum post asks how
  to stop face-mesh jitter. (3) **Fit while smiling or talking** (13.4 to 13.6): the failure
  happens while the face moves, so time is needed here; untested
- **Source:** https://arxiv.org/abs/2608.09238 ; https://gery.casiez.net/1euro/ ;
  `docs/research/r11-4d-fit-while-moving.md` statements 5.b, 5.d, 5.h (saved
  `work/pages/arxiv.org/realdenseface-arxiv-html.txt` lines 58, 342;
  `work/pages/gery.casiez.net/one-euro-filter-casiez.txt` lines 18, 21 to 23;
  `work/pages/groups.google.com/mediapipe-group-face-mesh-jitter.txt` line 40)
- **Checked:** checked by checker v4 (docs/09): PARTLY RIGHT; "truly helps" made "can help (none
  tested by us)", since one of the three is only shown on an RTX 4090 and one is untested; "between
  sessions" made "across three sessions". The RealDenseFace, One Euro and forum quotes found in
  the saved copies

**13.12** JUDGEMENT: 4D helps only partly with true size and the arms at the ears, and is ordinary
engineering for losing the face on fast moves
- **Evidence:** true size: many pictures reduce random error, but irises differ between people
  ("11.7 ± 0.5 mm", about 4%). Arms: Snap's template hides the arms behind an invisible head shape
  and Fittingbox sells paid arm positioning (both by their own pages; not tested by us). Fast
  moves: Auglio, DeepAR, Jeeliz and Warby Parker kept the glasses in the same fast shake (4.15;
  rendered head, one laptop); Fittingbox's changelog shows it tuning its recovery:
  "Adjustment on the delay of the recovering process when the tracking of the face is lost"
  (10.1.0, 2023-12-07)
- **Source:** rows 4.15, 10.6, 10.17; `docs/research/r11-4d-fit-while-moving.md` statements 5.a,
  5.c, 5.e
- **Checked:** checked by checker v4 (docs/09): PARTLY RIGHT (small); Snap's and Fittingbox's arm
  claims marked as their own, and the shake test's limits added. The changelog line is in the saved
  `fittingbox-help-changelogs.txt` line 462. Rows 4.15 and 10.17 were PARTLY RIGHT (small) in
  docs/08 and corrected there; row 10.6 as marked there

**13.13** JUDGEMENT: 4D does not solve realism or glasses wearers by itself; calling those "4D"
would be hype
- **Evidence:** realism is mostly a per-picture drawing problem (light, shadow, lens); time only
  keeps the light from flickering. For glasses wearers, recorded try-on lost to live (4.5), and
  live glasses removal broke in back light in our one run at Specsavers (4.19)
- **Source:** rows 2.9, 4.5, 4.19; `docs/research/r11-4d-fit-while-moving.md` statements 5.f, 5.g
- **Checked:** checked by checker v4 (docs/09): PARTLY RIGHT (small); "still broke in hard light"
  given its limits (one run, back light), as row 4.19 says. Rows 4.5 and 4.19 as marked there

**13.14** JUDGEMENT: what this means for designing our system
- **Evidence:** (a) Keep one personal face shape per shopper, refined over the session and stored
  for the next visit, so that the size should not jump (13.11; untested). (b) Smooth the tracking with a
  speed-adaptive filter (13.11). (c) The honest first version of "fit while moving" is a warning
  with its uncertainty, such as "likely to touch your cheeks when you smile", tested on a smiling
  test head built from FLAME 2023 Open or GNM Head (13.10), not an exact physics simulation; the
  area is patented around the edges (13.4). (d) Each frame in the catalogue would need fit data:
  bridge type, nose pads, weight (13.4, 13.6). (e) Own face data is needed, because most datasets
  forbid company use (13.9)
- **Source:** statements 13.4 to 13.13
- **Checked:** checked by checker v4 (docs/09): PARTLY RIGHT (small); a judgement, each point
  traced to 13.4 to 13.13; "so the size cannot jump" made "should not jump (untested)"

### 13b. Open 4D questions, answered or not (added 2026-12-11, 12:15)

From `docs/research/r16-4d-open-questions.md` (12:13). Checked by checker v5 (14:18 to 14:29;
record: round 2 of `docs/09-REPORT-CHECK-SECTIONS-13-15.md`); each Checked line gives its verdict
and what was changed.

**13.15** Google's face tracker already smooths its points over time with the "One Euro" filter,
for a single face, when it runs on video ("stream mode")
- **Evidence:** in its source code: "options.mutable_one_euro_filter()->set_min_cutoff(0.05f)",
  "set_beta(80.0f)", "set_derivate_cutoff(1.0f)"; the smoothing is switched on only for one face
  and only in "stream mode" ("Currently face landmarks smoothing only support a single face"). That
  stream mode means the VIDEO and LIVE_STREAM modes is a MediaPipe maintainer's wording about iOS
  1.2.3; r16 did not check the web modes line by line. How much shaking it removes: no measured
  jitter number found. The one number seen: a maintainer's check on one iPhone 12 (150 pictures)
  says that with smoothing and tracking on, "landmarks move about 35% less between frames"; that
  does not separate shaking from real head movement (checker's reading). Separately, two developers
  reported (2026) that Google's iPhone and iPad library gave in video mode the same points as for
  single photos, so no smoothing ran; on 16 Nov 2026 a MediaPipe maintainer replied "This is fixed
  in MediaPipe Tasks iOS 1.2.3" (Swift Package Manager only, not CocoaPods; not tested by us)
  (statement 15.2)
- **Source:** MediaPipe `face_landmarks_detector_graph.cc` and `face_landmarker_graph.cc` (read
  through api.github.com; saved `work/pages/api.github.com/mediapipe-face_landmarks_detector_graph.cc.txt`
  lines 160 to 168, `mediapipe-face_landmarker_graph.cc.txt` lines 462 to 474); MediaPipe issue
  #6393 (saved `work/pages/github.com/gh-mediapipe-6393.txt` lines 118, 140, 223 to 225)
- **Checked:** checked by checker v5 (docs/09, round 2): PARTLY RIGHT; the three settings and the
  single-face rule confirmed in the saved code; "in video mode" now marked as a maintainer's wording
  (iOS), "a developer" made "two developers", the iOS fix marked as the maintainer's word (Swift
  Package Manager only, not tested), and the maintainer's "35% less" movement number added, since
  the statement said no number exists

**13.16** Google's face tracker does not name the ears among its points, so hiding the frame's arms
behind the ears needs something of our own (the second half is JUDGEMENT, r16 6.1)
- **Evidence:** the model card's definition of face points gives examples: "such as lips or eyes
  corners, points on the eyebrows, irises and face contours and intermediate points on cheeks and
  forehead"; the word "ear" or "ears" does not occur in the card or in the saved Face Landmarker
  guide. It works on a "cropped face" and is "not suitable" for faces "looking away from the
  camera (more than 80°)". Its error by region, in tracking mode: South Asia 2.97% of the eye
  distance, all regions 2.62% (on the first picture: 3.49% and 3.24%). No Google sentence saying
  "ears excluded" was found
- **Source:** `evidence/sources/google-mediapipe-face-mesh-v2-model-card.pdf` (text extracted to
  `...pdf.txt`: lines 21, 85 to 86, 241, 252, 365 to 368); `docs/research/r16-4d-open-questions.md`
  Q6
- **Checked:** checked by checker v5 (docs/09, round 2): PARTLY RIGHT (small); every quote and
  number found in the extracted card text (no "ear" in card or guide, counted by script); the list
  of points marked as examples ("such as"), "tracking mode" added to the region errors, the
  heading's conclusion marked as judgement

**13.17** PAPER: using many pictures instead of one makes the same face method more accurate, but
nothing found by us does it live on a phone with a licence a company may use
- **Evidence:** Deng et al. 2019, the same method (its Table 5): 1.97 mm from single pictures, 1.78
  mm by plain averaging, 1.67 mm by learned combining; tested on rendered pictures of 3D scans (20
  head angles each of 53 people), a still face, not real webcam video. (Table 5 does not repeat the
  unit; mm is the unit of the paper's other tables: r16's reading.) Its code is MIT but needs the
  Basel Face Model 2009, whose licence was not read. RealDenseFace (2026): code and weights labelled
  MIT, but it needs `flame2023.pkl`, whose free licence forbids company use (a commercial licence
  can be asked for from the FLAME team); it was trained on three studio datasets, of which AVA-256
  ("cc-by-nc-4.0") and FaceScape forbid company use and NPHM's licence was not checked; and as
  published it needs an NVIDIA card (84 pictures a second on an RTX 4090; no laptop or phone speed
  given)
- **Source:** `docs/research/r16-4d-open-questions.md` Q3 and Q7; saved
  `work/pages/arxiv.org/deng2019-image-set-pdf.pdf.txt` lines 666 to 701;
  `work/pages/huggingface.co/realdenseface-model-README.md` lines 2, 36;
  `realdenseface-ava256-dataset-README.md` line 2; `work/pages/arxiv.org/realdenseface-arxiv-html.txt`
  lines 58, 154; `work/pages/api.github.com/realdenseface-readme.md` lines 44 to 45;
  `work/pages/flame.is.tue.mpg.de/flame-model-license.txt` lines 15 to 24, 51 to 52
- **Checked:** checked by checker v5 (docs/09, round 2): PARTLY RIGHT; every number and licence
  label found in the saved copies; NPHM, whose licence r16 did not check, was listed as
  non-commercial and is now marked not checked; the inferred unit, the rendered still faces, "found
  by us" and FLAME's paid licence route added

**13.18** PAPER: how far head-worn devices slip: on average 0.26 to 4.05 mm, measured on eye
trackers and smart glasses, not on ordinary spectacles
- **Evidence:** a 2026 motion-capture study (Niehorster et al., 35 people, 10 tasks, 2 eye trackers
  and 2 smart glasses), read as an abstract only: "Across tasks, average slippage ranged between
  0.26–4.05 mm and 0.10–1.81 deg. Slippage differed between tasks, but not headsets". Which task
  gave which number, and whether smiling was one of the tasks: not read (the full paper did not
  open). For ordinary spectacles and nose-pad pressure: no measured study found by us (three
  searches)
- **Source:** Lund University copy (saved `work/pages/lup.lub.lu.se/lund-slippage-head-worn-glasses-2026.txt`
  lines 30, 99); DOI 10.1145/3803534 (the ACM page did not open from this PC); r16 1.1, 1.3
- **Checked:** checked by checker v5 (docs/09, round 2): PARTLY RIGHT (small); the quote, the 35
  people, ten tasks, four devices, 2026 and the DOI found in the saved copy (lines 30, 57, 84, 100);
  "abstract only", "Across tasks", "which task gave which number: not read" and "found by us (three
  searches)" added

**13.19** How many people have a low nose bridge: still not found by us (five searches)
- **Evidence:** a 2005 study of 1,470 people (Farkas; read as an abstract only, which calls the
  study "clearly preliminary" and its samples "small") found the nose "very or extremely
  significantly wide" in Asian and Black groups against North American white people (width and
  length, not bridge height). An Indian study (Indian Journal of Ophthalmology 2023, 455 adults, a
  convenience sample, 72% from South India) gives nose width 15.6 ± 2.2 mm, frontal nose angle 29.4
  ± 2.7 degrees and a nose-bridge "crest angle" of about 38 ± 5 degrees, no bridge height, and says
  the frame "should set low and inclined". A share of people with a low bridge: not found by us
- **Source:** `docs/research/r16-4d-open-questions.md` Q2; saved
  `work/pages/avesis.omu.edu.tr/farkas-2005-international-facial-anthropometry.txt` line 40;
  `work/pages/pmc.ncbi.nlm.nih.gov/pmc10230005-indian-head-face-anthropometry-spectacle.txt` lines
  89, 113 to 118, 132, 133, 150 to 165, 428
- **Checked:** checked by checker v5 (docs/09, round 2): PARTLY RIGHT (small); every number and
  quote found in the saved copies; added: Farkas read as an abstract only and called "clearly
  preliminary" by its authors, the Indian sample's kind, the study's crest angle (a nose-bridge
  angle, left out before), and "found by us"

**13.20** The free head models and data: what is still unknown
- **Evidence:** FLAME 2023 Open is "the open release of FLAME 2023" (a 2026 paper's words, FLINCH;
  FLAME's own page: "Released FLAME 2023 Open Model ... (CC-BY-4.0)"); FLAME 2023 is the version
  with a "revised eye region" and has 100 expression components plus the jaw (FLINCH). Whether the
  Open file keeps the eyeballs, and its number of expression components, are not stated on any page
  read by us; the file needs a FLAME account to download, and was not downloaded. SMIRK's code is
  MIT, but its install script downloads FLAME 2020 (non-commercial; the ready model's output is
  FLAME 2020 values) and an EMOCA network, non-commercial, "used from SMIRK for expression loss" in
  training; the licences of its training data (LRS3, MEAD, CelebA, FFHQ) were not read. D3DFACS, in
  the form handed out by the FLAME team, is for "non-commercial scientific research" only (the
  original authors' own terms were not found); NeRSemble's terms sit behind a sign-in form and were
  not read, and its data repository gives no licence
- **Source:** `docs/research/r16-4d-open-questions.md` Q4 and Q5; saved
  `work/pages/flame.is.tue.mpg.de/flame-home.txt` lines 26 to 28, 50;
  `work/pages/arxiv.org/flinch-arxiv-html.txt` lines 240, 709;
  `work/pages/api.github.com/smirk-quick_install.sh` lines 6 to 16, 38 to 50; `smirk-readme.md`
  line 66; `work/pages/flame.is.tue.mpg.de/flame-data-license-d3dfacs.txt` lines 15 to 24;
  `work/pages/api.github.com/nersemble-data-readme.md` line 28, `nersemble-data-repo.json`
- **Checked:** checked by checker v5 (docs/09, round 2): PARTLY RIGHT; every quote found in the
  saved copies; "the open release" attributed to the FLINCH paper; "can only be seen by downloading"
  made "not stated on any page read by us"; SMIRK's EMOCA network is, by its install script, for the
  training loss, not a part the ready model runs; D3DFACS limited to the FLAME team's copy

**13.21** What is still open on 4D (JUDGEMENT, from 13.15 to 13.20 and r16's own list)
- **Evidence:** not found or not read: slip of ordinary spectacles in millimetres, nose-pad
  pressure, and whether smiling moves them (the 2026 slip study's per-task numbers were not read);
  the share of people with a low bridge; whether FLAME 2023 Open has eyeballs and how many expression
  components it has; NeRSemble's licence; the licences of NPHM, the Basel Face Model 2009, DINOv3,
  SMIRK's training data (LRS3, MEAD, CelebA, FFHQ) and the original D3DFACS release; a measured
  jitter reduction for face points (only a MediaPipe maintainer's "about 35% less" movement number
  on one iPhone, 13.15); a glasses try-on maker that names its smoothing; a live multi-picture face
  method that a company may use; and r11's open items that r16 did not take up. Not tested at all on
  our rig: a smiling test head, a stable personal face shape across sessions, smoothing. The
  hand-over-eyes test ended at 13:14 (14.13); at 14:23 (clock) no result of these 4D rig tests
  existed in `results/`. That they wait so that two timing tests do not run on the laptop at once is
  the lead's plan; no written plan for them was found by checker v5
- **Source:** statements 13.15 to 13.20; `docs/research/r16-4d-open-questions.md` ("What is still
  open on 4D after this", items 1 to 10)
- **Checked:** checked by checker v5 (docs/09, round 2): PARTLY RIGHT; a list of open items, now
  matched to r16's own list (licences, per-task slip numbers, the Open file's expression count, the
  smoothing makers and r11's leftovers had been dropped); the jitter item notes the maintainer's
  number; the planning sentence now says the hand test has ended and the 4D tests have not run

## 14. The idea of taking the virtual glasses off and putting them on with the hand

Added on 2026-12-11 (11:42 to 11:50). The owner's idea (11:20): "user can remove the eye glass on
realtime using the hand gesture so that he she can feel real he can remove, put just like normal
we are doing when we are physical taking the glass in the store ... at the end real and fast is
matter, how fast everything synchronize and how real it feel". Four researchers checked it in
parallel: does it exist (`docs/research/r13a-gesture-tryon-market-check.md`), is it technically
possible (`r13b-gesture-tryon-technical.md`), does it help shoppers and what the owner's own
hand-gesture project NEXA teaches (`r13c-gesture-tryon-user-value-and-nexa-lessons.md`, NEXA read
only), and the case against (`r13d-gesture-tryon-against-and-fit.md`). Nothing here was tested by
us. These statements were first written without a separate checker; checker v4 checked each one
on 2026-12-11 (`docs/09-REPORT-CHECK-SECTIONS-13-15.md`), and each Checked line now gives its
verdict.

**14.1** Not found by us: any glasses try-on where the shopper takes the virtual frame off or puts it
on by hand and the frame moves with the hand
- **Evidence:** no product, paper, patent, demo video or press story found. What is sold as "remove
  glasses" today erases the shopper's own real glasses by software (Fittingbox, Auglio, Even
  Realities). Store mirrors (Banuba, Perfect Corp) use gestures only as a touch-free remote for the
  menu. An old lapsed patent (US 8,919,955) uses the hand only to pick a frame from a list
- **Source:** `docs/research/r13a-gesture-tryon-market-check.md` ("Answer in short"; 1.4 for the
  mirrors: Banuba's page opened, Perfect Corp from a search snippet only; patent saved
  `work/pages/patents.google.com/r13d-patent-us8919955.txt`, "Expired - Fee Related")
- **Checked:** checked by checker v4 (docs/09): PARTLY RIGHT (small); the statement matches r13a,
  which says "These are searches, not proof"; added that Perfect Corp's mirror rests on a search
  snippet only. A web search finding nothing is not proof

**14.2** COMPANY: Snap has the parts, but only inside Snapchat or Snap's kit, not in a plain web page
- **Evidence:** Snap's Eyewear Try-On template: "Hand Occluder: Use hand segmentation to occlude the
  glasses when hands are in front of the glasses, to increase the realism of the experience". Its
  earring template tracks face and hand together; a "Grab Object with Hand" example moves an object
  with the hand. Snap also holds granted US patents near this (11,670,059: gesture changes AR on a
  worn item; 11,954,762: erases real glasses and puts virtual ones in their place; claims not read)
- **Source:** developers.snap.com eyewear template (saved
  `work/pages/developers.snap.com/r2-snap-eyewear-tryon.txt` line 122); r13a
- **Checked:** CONFIRMED by checker v4 (docs/09): "Hand Occluder" at saved line 122; the earring
  template saved (`snap-earring-try-on-template.txt`); the two patents' abstracts in r13a 4.1, 4.2
  with saved copies, labelled "claims not read" (earlier: the "Hand Occluder" sentence read by the
  lead)

**14.3** It looks buildable (JUDGEMENT, r13b), but we found no one who has shown it live on an
ordinary laptop or cheap phone
- **Evidence:** Google's hand model on a Pixel 6 phone: "17.12ms" on the processor, "12.27ms" on
  the graphics chip, per picture; with the face model, about 15 to 25 ms per picture (r13b's sum
  of Google's figures, not a measurement); at 30 pictures a second the whole budget is 33 ms. No
  published number for a cheap phone or an old laptop in a browser was found
- **Source:** https://ai.google.dev (MediaPipe Hand Landmarker page; saved
  `work/pages/ai.google.dev/mediapipe-hand-landmarker.html`, lines 6585 and 7507); r13b
- **Checked:** checked by checker v4 (docs/09): PARTLY RIGHT (small); "nobody has shown it" made
  "we found no one who has shown it" (r13b: "nobody has published a number that I found"). 17.12
  and 12.27 ms also in the text copy `mediapipe-hand-landmarker.txt` lines 191, 874, 875; the sum
  is r13b's arithmetic (r13b 1.6). Earlier: the two times read by the lead in the saved copy

**14.4** The hardest problem (JUDGEMENT, r13b): keeping the glasses steady while the hand covers
the eyes and nose, exactly where the face tracker reads the points the frame hangs on
- **Evidence:** a Hugging Face page summarising Google's face model cards (second-hand) lists faces
  "< 50% visible" as out of scope. A 2023 paper (Decaf) calls itself "the first method" to track a
  hand touching a face in 3D from one ordinary camera (the authors' claim); research methods for it
  are heavy (DICE, 2024: "interactive rate (20 fps) on an Nvidia 4090 GPU").
  One product even tells shoppers to "Wave your hand in front of the camera if the fitting is
  incorrect" (Acep TryLive), using the hand on purpose to reset its fit
- **Source:** Hugging Face copy of Google's face model page (saved
  `work/pages/huggingface.co/r4-hf-litert-facelandmarker.txt` line 267); r13b sections 2 and 4;
  r13a (DICE); r13d section 1 (TryLive)
- **Checked:** checked by checker v4 (docs/09): PARTLY RIGHT (small); "Google's face model page"
  made "a Hugging Face page summarising Google's model cards" (r13b 2.1 labels it second-hand),
  Decaf's "first method" marked as its authors' claim, the heading marked as r13b's judgement.
  "< 50% visible" at saved line 267; DICE's "20 fps" in r13a lines 175 to 176; TryLive's tip in
  r5 line 561 (our hands-on test). Earlier: "< 50% visible" read by the lead

**14.5** Drawing the fingers correctly in front of and behind a frame arm about 2 mm thick, in every
picture, at low cost: not found shown by anyone
- **Evidence:** Google's cut-out model that includes hands (a "body-skin" class) takes 71 ms (GPU)
  to 218 ms (CPU) per picture on a Pixel 6 (far over the 33 ms budget). A 2023 paper reports a hand
  cut-out made from Google's 21 hand points alone, running on phones without a graphics chip, used
  to hide virtual objects behind the hand (search summary only; its numbers not read). Not found by
  us: anything published showing a cut-out with fingers gripping a thin frame arm
- **Source:** r13b section 3 (3.3: saved `work/pages/ai.google.dev/check-r4-mp-image-segmenter.txt`
  lines 848, 897, 898; 3.5: search result, no copy)
- **Checked:** checked by checker v4 (docs/09): PARTLY RIGHT; "is not shown by anyone" made "not
  found shown by anyone", and r13b 3.5 (a low-cost hand cut-out, second-hand) added, since it
  bears on "at low cost". The 71 and 218 ms found in the saved copy

**14.6** How fast it must be to feel real: about 75 ms from movement to screen (one study, read
second-hand)
- **Evidence:** in a virtual-mirror study (Waltemate 2016, in a room-sized projection system, not
  on a laptop screen), movement and image stopped feeling "at the same time" above about 75 ms,
  and the feeling "I am moving this body" dropped above about 125 ms. A 2026 preprint on gesture
  try-on for clothes on a public screen (20 people in that part) found that "interaction
  fatigue is primarily driven by visuomotor latency rather than the physical act of gesturing". Fittingbox today: about 100 to 110 ms from camera to glasses on screen at
  15 pictures a second, before the webcam's and the screen's own delays (section 8, measured)
- **Source:** r13b section 5 (the Waltemate PDF copy came out damaged: second-hand); r13c; section 8
- **Checked:** checked by checker v4 (docs/09): PARTLY RIGHT (small); the study's setting (a CAVE,
  not a laptop) and the preprint's own words and size added. The preprint quote found in saved
  `work/pages/arxiv.org/arxiv-2608.23345v1-html.txt` line 82; the Waltemate figures NOT CHECKABLE
  NOW (search summary only, PDF copy damaged). Earlier: the Fittingbox numbers CONFIRMED, docs/06

**14.7** Lessons from the owner's own webcam hand-gesture project (NEXA, read only): light and
computer speed decide whether a hand gesture works at all
- **Evidence:** "bright + fast → 82–100% fired." "dim + fast → 0–31% fired"; "In dim light
  (~75–95) the moving hand blurs, MediaPipe returns 0 hands mid-swipe". Below 12 pictures a second
  recognition was switched off (0% fired). About 80% of failures were the person's timing, because
  they could not tell what state the system was in. NEXA tracked a hand in open air, never a hand
  touching the face, so these carry over in kind, not in number (r13c). Outside NEXA: a living-room
  study (Kinect body tracking, whole body, not a webcam) found one false trigger every 5.1 seconds
  per person, partly from touching oneself; touching the face sits right next to a "take off"
  movement (JUDGEMENT, r13c 4.2)
- **Source:** `D:\personal project\NEXA\dev\docs\SWIPE-FAILURE-PATTERN.md` lines 11, 14, 35, 36
  (read only); `D:\personal project\NEXA\dev\docs\lessons-learned.md` line 29; r13c 1.1, 1.2, 1.5,
  4.1, 4.2
- **Checked:** checked by checker v4 (docs/09): PARTLY RIGHT (small); the 5.1-second study marked
  as outside NEXA with its setting (Kinect, whole body), and r13c's own limit (open-air hand, not at
  the face) added. Re-read in the NEXA files (read only): SWIPE-FAILURE-PATTERN.md lines 11, 14
  ("suspends recognition entirely"), 35, 36; lessons-learned.md line 29 ("~80 % of failed
  interactions were timing"). Earlier: the 82–100% and 0–31% lines read by the lead

**14.8** Who it would help, and who not
- **Evidence:** helps most people who see well without glasses (sunglasses, first pair), on a laptop
  or a store screen (JUDGEMENT, r13c). Hard on phones: one hand holds the phone (Fittingbox, a
  seller, says "over 71% of eyewear shopping happens on smartphones in 2025", with no source on its
  page). People who need their glasses to see cannot see the screen once they take them off.
  Feeling real raises intention to buy in two studies (both read as abstracts only; intention, not
  purchases), but no study found by us tests taking virtual glasses off and on by hand, and no
  independent controlled test found by us shows try-on raises sales (rows 2.17, 2.27)
- **Source:** r13c ("Answer in short", 3.1, 3.2, 3.4, 5.1; saved
  `work/pages/fittingbox.com/fittingbox-mobile-conversions-blog.txt` line 48); r13d sections 1 and 2
- **Checked:** checked by checker v4 (docs/09): WRONG in one detail, corrected: r13c 3.1 and 3.2
  were both read as abstracts only, not one. Also "about 71%" made Fittingbox's "over 71%", and
  "no study" / "no independent test" made "found by us". Row 2.17 was PARTLY RIGHT in docs/08 (a
  2025 dissertation abstract exists), row 2.27 CONFIRMED (docs/08)

**14.9** JUDGEMENT: a hidden plus for glasses wearers
- **Evidence:** a shopper naturally takes off the real glasses by hand; a small "glasses on or off"
  check (a 2025 paper runs one on a Raspberry Pi 5; its speed figures were not read) can see that
  and only then show the virtual frame. That is easier than erasing real glasses that stay on the
  face, which each of the three makers whose words we read says fails in named cases (row 4.14)
  and which broke the face at Specsavers in our test (row 4.19; one run, back light)
- **Source:** r13b section 6 (6.2: saved `work/pages/www.mdpi.com/mdpi-2025-eyeglasses-detection-edge.txt`
  line 115); rows 4.14, 4.19
- **Checked:** checked by checker v4 (docs/09): PARTLY RIGHT (small); "every maker" made "each of
  the three makers whose words we read" (row 4.14 names Fittingbox, Perfect Corp, Snap), the
  Raspberry Pi paper's unread speed and row 4.19's limits added. Rows 4.14 and 4.19 as marked there

**14.10** Legal and patents: the hand is biometric data too, and close patents exist
- **Evidence:** Illinois' law ("scan of hand or face geometry") and Texas' law ("record of hand or
  face geometry") list the hand (wording from search results only; the state sites did not open).
  Granted patents near this: Snap (gestures at camera "mirror" screens, US 11,734,959 B2 and
  12,164,699 B2; plus 14.2) and Warby Parker (live glasses removal, US 12,694,442 B2), marked
  "Active" by Google Patents (its own status, not a legal conclusion); Huawei (hand over face as
  phone input, EP 3 847 531 B1, granted 2025, "Family has litigation"). Claims not read; no
  lawyer's check
- **Source:** r13d section 5 (saved `work/pages/patents.google.com/r13d-patent-us11734959-snap.txt`,
  `r13d-patent-us12164699-snap.txt`, `r13d-patent-us12694442.txt`); r13a 4.3 (saved
  `patent-EP3847531B1-hand-over-face.txt`)
- **Checked:** checked by checker v4 (docs/09): PARTLY RIGHT (small); "Active" was said of all
  four, but r13a gives no status for Huawei's patent (granted 2025-03-26), and the "Active" of the
  others is Google Patents' own label; now said so. Law wording stays search-result text, as said

**14.11** JUDGEMENT: split the idea in two
- **Evidence:** (A) **Now, in the core product: the hand is handled correctly.** A hand near the
  face must never make the glasses vanish, and the frame must be drawn behind the fingers. It is a
  known failure (14.4), Snap already does the drawing part (14.2), and it is "real and fast"
  itself. (B) **The take-off / put-on gesture: research after the core works.** No shopper or
  seller pain found asks for it, it fixes none of the measured weak points (section 10), the hand
  model (7,819,105 bytes, about twice the face model's 3,758,596, from the server's file headers
  saved by r13d; nothing downloaded) breaks the under-5 MB start target unless loaded later, and
  false triggers and dim light
  hurt it (14.7). Start it first as a touch-free mode for an in-store screen, loaded only when
  asked for
- **Source:** statements 14.1 to 14.10; r13d section 4 (sizes: saved
  `work/pages/storage.googleapis.com/r13d-model-sizes-headers.txt` lines 7, 12)
- **Checked:** checked by checker v4 (docs/09): PARTLY RIGHT (small); a judgement resting on 14.1
  to 14.10 and r13d 1.1, 1.2, 4.1; the model sizes, marked "not checked", are now checked in the
  saved headers (7,819,105 and 3,758,596 bytes). "Snap already does the drawing part" rests on
  Snap's own template page (14.2)

**14.12** JUDGEMENT: three small tests, with pass limits written before any run (none run yet)
- **Evidence:** (1) **On our rig:** add a hand covering the eyes for 1 s to the rendered head video;
  pass if the glasses are back within 0.3 s after the hand leaves and the frame is drawn behind the
  fingers (judged by eye). (2) **Cost:** the hand model may take at most 10% of the frame rate, which must stay at
  15 pictures a second or more at Chrome's 6x slowdown, and must not load before the first
  glasses. (3) **Five people, gesture against a plain button:** pass if at least 4 of 5 succeed
  within two tries on both a laptop and a phone held in one hand, nobody gets a false take-off in
  2 minutes of normal use, and at least 4 of 5 say it felt more like a store. Only a live A/B test
  on a seller's site could show it sells
- **Source:** r13d section 4 (4.3)
- **Checked:** checked by checker v4 (docs/09): PARTLY RIGHT (small); a plan, not run. Matches
  r13d 4.3 except that test (3) dropped "on both devices" (laptop and phone) and test (1) dropped
  "judged by eye"; both now added

**14.13** MEASURED and SEEN (test 1 of 14.12, run 11:47 to 13:14): none of the six products tested
draws the frame behind the fingers when a rendered hand covers the eyes of the rendered head; all
six draw it over the hand (each public demo with its default frame and settings)
- **Evidence:** a rendered 3D hand (free WebXR model, untextured, one skin colour) covers both eyes
  for about 1 s, 3 times per video, on the rendered head. Pass limits written at 12:06, before any
  run: (a) glasses back within 9 frames after the hand leaves; (b) at most 10% of the drawn frame
  on the hand; (c) not in a wrong place for 2 screens in a row. The method first passed 30 of 30
  control checks. Results (55 hand events): Fittingbox (4 runs): (a) PASS, back after 0 to 2
  frames; (b) FAIL, 68 to 75% of the frame drawn on the hand; (c) PASS; it kept following the head
  under the hand, also in its one turning-head run (head turned 10 to 11 degrees). Auglio: (a) PASS;
  (b) FAIL 86 to 96%; (c) PASS. Warby Parker: (a) PASS; (b) FAIL 70 to 74%; (c) PASS. DeepAR
  ShopAR: (a) PASS; (b) FAIL 59 to 77%; (c) FAIL in 6 of 6 (the frame shrinks, drops, tilts or
  vanishes under the hand). Jeeliz: (a) FAIL in 3 of 6 (back after 19, 35, 55 frames); (b) FAIL 37
  to 71% (its frame slides down onto the nose, partly over the fingers); (c) FAIL (its count also
  holds Jeeliz's face-search drawing; on the glasses alone (c) fails in the 4 events shown in its
  sheet). Acep TryLive: (a) PASS, two events exactly at the 9-frame limit while it showed only about
  7.5 pictures a second, so another load could change it; (b) FAIL 53 to 85%; (c) FAIL in 7 of 9.
  Limits of the test: one laptop with the owner's other programs running (machine load 41.5 to
  87.6%, so speeds are not comparable with section 8); a rendered, untextured hand in one pose
  (fingers together, from one side, both eyes, about 1 s), one rendered head, front light; one run
  per product except Fittingbox, and the turning head only on Fittingbox; whether a product has a
  hand option its demo does not switch on was not checked; no phones; WebAR.rocks not measurable
- **Source:** `docs/research/r15-test-hand-over-eyes.md`; results in `results/rig/hand/<product>/`
  (summary.json, frames.csv, sheet.png); controls `results/rig/hand/control/check_hand_controls-1229.txt`
- **Checked:** checked by checker v5 (docs/09, round 2): PARTLY RIGHT (small); every share, frame
  count and verdict recomputed from the 9 runs' summary.json (`scripts/checker/v5_hand_summaries.py`:
  55 judged events, all runs valid) and the 30 of 30 control file read; sheets of Fittingbox
  H-front-2 (the lead's 13:15 reading confirmed), ShopAR and Jeeliz opened. Changed: TryLive's lowest
  share 54 -> 53% (53.47), start 11:46 -> 11:47 (r15's clock), load 41.5 to 87.6%; limits added
  (default demo settings, one hand pose, turning head only on Fittingbox, TryLive's limit cases,
  Jeeliz's count)

**14.14** JUDGEMENT: what the test means for our product
- **Evidence:** keeping the glasses in place under a hand (passing both (a) and (c)) is already
  done by three of the six: Fittingbox, Auglio and Warby Parker (14.13); drawing the fingers in
  front of the frame is done by none of the six web demos in their default settings (Snap's
  eyewear template says it has a "Hand Occluder", but only inside Snapchat or Snap's kit; by its own
  page, not tested by us: 14.2). So "the hand in front of the frame, drawn right" is a visible,
  measurable gap where our product can be better than all six tested, and it is also the base the
  owner's take-off / put-on idea needs (14.11)
- **Source:** statements 14.2, 14.11, 14.13; r15 A.8
- **Checked:** checked by checker v5 (docs/09, round 2): WRONG (one number), corrected; "four of
  the six" -> "three of the six: Fittingbox, Auglio and Warby Parker" (recomputed: only these three
  pass both (a) and (c); r15 A.8 names the same three); Snap's point made "Snapchat or Snap's kit",
  by its own page, not tested; "all six" -> "all six tested"; the rest is a judgement

**14.15** MEASURED and SEEN: our own first prototype of the owner's idea takes the glasses off with
a pinch and puts them back on, in sync with the hand, when the rendered head faces the camera; it
fails 4 of its 8 pass limits (speed at normal and at Chrome's 4x slowdown, head turned 15 degrees,
one false take-off)
- **Evidence:** a web page on this laptop with Google's free face and hand trackers (MediaPipe,
  Apache 2.0) and a simple block-shaped 3D frame; tested on the rig with the rendered head and the
  free WebXR hand as the camera (no real person yet). Limits written before the runs. Head facing
  the camera: 5 of 5 take-offs and 5 of 5 put-backs in every run without slowdown (six runs); the
  drawn grab point 5.08 px (median) from the true pinch point, 8.23 px for 9 pictures in 10, 54 px
  in the worst single picture (eye distance about 70 px); delay behind the hand about 0 frames; from
  the camera picture's capture to the end of the page's drawing 45.7 ms median, 70.4 ms for 9
  pictures in 10 (run V2-P1; Chrome's fake camera; the screen's own delay not included; in
  screenshots the page's picture was 1 frame (median) behind a plain video of the same camera).
  Fails: about 21 to 24 pictures a second against the limit of 25 (face tracking 15 to 16 ms plus
  hand tracking 13 to 14 ms per picture), and 13 to 14 a second in runs later in the session (cause
  not found); with Chrome's 4x slowdown 5.5 to 12.4 a second with the trackers on the graphics chip
  (which the slowdown does not slow) and 4.7 on the processor, against the limit of 15; head turned
  15 degrees: 0 of 5 (one video) and 3 of 5 (another, the judged run), because the hand tracker
  read a closed pinch as open next to the face and at the picture's edge; the same second video
  gave 5 of 5 in two later runs with one rule change off and 3 of 5 in one with it on (r17 judges
  the difference as chance, which pictures got worked); 1 false take-off in 10 touch-only events
  (limit 0). About 27 MB to load. Not yet tried by a real person, on a real webcam, on a phone, in
  another browser, or in dim light
- **Source:** `docs/research/r17-prototype-hand-gesture-glasses.md` (sections 6, 8, 8.9, 10);
  results `results/proto/gesture-tryon/` (run V2-P1: summary.json, sheet.png; every run's
  summary.json); code `scripts/proto/gesture-tryon/`; start command
  `scripts/proto/start-gesture-tryon.ps1`
- **Checked:** checked by checker v5 (docs/09, round 2): WRONG (one count), corrected; the
  prototype fails 4 of 8 limits, not 3 (L8, the 4x slowdown, also fails: r17 8.9 and every slowed
  run's summary.json, 4.65 to 12.36 pictures a second); "camera to screen" made "capture to the end
  of the page's drawing" (app.js lines 498, 509; the screen's delay not in it); the later-session
  speed, the run-to-run spread on the turned head and "another browser" added. Every V2-P1 number
  recomputed from summary.json by `scripts/checker/v5_proto_summaries.py` (all 18 runs read); V2-P1's
  sheet opened: the lead's reading (off with the hand and back on, twice) is right

## 15. Development challenges: where builders of live try-on struggled, and what our design must do

**What this section is.** The owner's starting point (2026-12-11, 10:53, quoted in r12b): "till
now in this world very few people make this"; section 3 maps the makers we found. This section
collects where builders of live 3D glasses try-on lost time, grouped into deep problems, so that our
design can meet each one from the start. The owner asked for this on 2026-12-11 (10:53): "i just
want to identify the real pain while the development of this ... this thing i need to beforehand
understand when i am going to design the system".

**What it rests on, and its limits.** Desk research only: the builders' own changelogs, help
pages, blogs and patents (`docs/research/r12a-builders-own-records.md`, cited as "r12a 3.1"),
developers' public posts, GitHub issues, official docs and papers
(`docs/research/r12b-developers-struggles.md`, cited as "r12b 2.3"), and the 4D research
(`docs/research/r11-4d-fit-while-moving.md`, section 5). Nothing here was re-tested by us, except
what section 8 measured on one laptop. A changelog line shows that a fix was made, not whether
the problem is still open today. Statements from r11, r12a and r12b were not checked by a
checker unless the line says otherwise. Each "What our design must do" line is our JUDGEMENT.

**How each block reads.** The deep problem in one line; then who struggled with it (the strongest
quotes or numbers, each with its source); then whether using time ("4D", section 13) helps; then
what our design must do, as lines that a test can check; then what was checked.

**15.1** True size: the frame must show at its real size on this face, and at the same size
every time
- **Who struggled, with evidence:**
  - Fittingbox (which calls itself "the world leader in virtual fitting") added "a new size
    calculation to ensure the frame are displayed on the right scale" on 9 July 2025 (version
    10.10.1), and "Temporarly rolled back
    Automatic size guarantee feature due to performance issues on user detection" on 23 July
    2025 (version 10.10.4), 14 days later. Until December 2026 its size step asked for the
    shopper's gender (r12a 3.1; row 4.4; saved
    `work/pages/fittingbox.com/fittingbox-help-changelogs.txt` lines 176 to 192)
  - Google's free face tracker (MediaPipe) gave every face the same size, by its team's words in
    2021 (whether today's Face Landmarker still does was not checked). A MediaPipe team
    member (user "kostyaby"; not shown to be a Google employee) wrote in 2021: "during runtime we
    make sure that the scale of detected face is set to the scale of the canonical face model"
    and "all faces are assumed to have the same size" (r12b 2.3;
    https://github.com/google-ai-edge/mediapipe/issues/1868, saved
    `work/pages/github.com/gh-mediapipe-1868.txt` lines 136 and 153). Developers who asked on the
    three.js forum how to scale (2024) or place (2021) glasses on the face got no answer in the
    saved copies (r12b 2.1)
  - Fittingbox's own measuring tool: "±1 mm for 7 measure out of 10", and "some marginal
    deviation between two scans is expected" (Fittingbox's help pages; its own study, method not
    given; r12a 3.5). Warby
    Parker's patent: assuming an "average size" head "would generate unrealistic results" for
    smaller or larger heads (r12a 3.6)
  - Our own test (rendered head, one laptop): Fittingbox gave the same head a different frame
    size in each of three sessions, lens spacing 92.8, 88.1 and 83.6 px (about 10% from the first
    to the third; row 8.27); GlamAR shows "Default PD: 60mm" until the
    shopper measures (row 8.6)
- **Does 4D (using time) help?** Partly. Keeping one face shape for the whole session, refined
  as new head angles arrive and stored for the next visit, targets the 10% swing between
  sessions; the paper behind it ran live only on a top desktop graphics card (r11 5.b). Many
  pictures reduce the random error, but not the fact that irises differ between people (about
  4%), so time does not give true millimetres by itself (r11 5.c)
- **What our design must do (JUDGEMENT):**
  - Never use the face tracker's own scale as the size (r12b 2.3). Measure the size (iris over
    many pictures, or a card), then keep one size per shopper for the session and the next
    visit. Test: the same head gets the same frame size in every session, within 2% (row 10.6)
  - Show how sure the size is (for example "pupil distance 62 mm, about ± 2 mm") and say "size
    not measured" when measuring fails, never a silent default (rows 8.6, 8.17; r12a 3.5;
    r12b 2.8)
  - Measure the size error in millimetres on a test head of known size with open eyes (row
    10.6; the present test head has closed eyes, section 0)
- **Checked:** checked by checker v4 (docs/09): PARTLY RIGHT; "the market leader" and "The
  leader's" replaced by Fittingbox's own claim and name, the size swing given as the three
  measured sizes, the 2021 MediaPipe words put in the past with their limit, the two-scans line in
  Fittingbox's own words, the forum line made exact. Re-read in saved copies: changelog lines 186,
  192; release notes line 30; #1868 lines 136, 153; Fittingbox PD help pages; EP4136563 line 264;
  three.js 75783 and 28365. Earlier: the changelog lines and #1868 quotes verified by the lead;
  rows 4.4 (docs/05), 8.6, 8.17 and 8.27 (docs/06) CONFIRMED by a checker; r12b 2.8 not re-opened

**15.2** Tracking: the glasses must stay still when the head is still, follow fast moves without
lag, and come back at once if the face is lost
- **Who struggled, with evidence:**
  - Fittingbox changed what happens after the face is lost three times in about three months:
    "Adjustment on the delay of the recovering process when the tracking of the face is lost"
    (December 2023), "Adjustment of the number of retry" (January 2024), and a new call to
    "restart the VTO after it aborted" (March 2024) (r12a 1.2). In our test (rendered head, one
    laptop, three runs) it still lost the
    glasses in 67% to 83% of the pictures of a fast head shake, gone 2.9 to 3.4 s each time
    (row 8.28), while four other products kept them (row 4.15)
  - The free trackers smooth only a little, and the rest is left to each builder. On Google's
    tracker (Python face mesh, 2023) a MediaPipe collaborator wrote "Jittering behaviour is
    expected" and, while pointing to a smoothing tool in another Google example, "smoothing
    technique has not been implemented in face mesh example, You may need to define that
    explicitly"; the Jeeliz maintainer: "There is a slight stabilization for the pose inside the
    lib ... but you can implement your own if it is not enough" (r12b 1.2). WebAR.rocks's own README: "The output of
    the neural network is always noisy", and on fast moves "we favor responsivity against
    stabilization" (r12a 1.4). On iPhone and iPad, Google's app library gave in video mode exactly
    what it gives for single photos, so no smoothing ran (two developers' reports, 2026); on 16
    November 2026 a MediaPipe maintainer (who labels the issues) replied "This is fixed in
    MediaPipe Tasks iOS 1.2.3" (Swift Package Manager only,
    not CocoaPods; r12b 1.3; saved `gh-mediapipe-6393.txt` lines 118, 140, 223, 225)
  - Google's model card for its face mesh: "not suitable" for faces "looking away from the camera
    (more than 80°)", and "increase of 'jittering'" with poor light, noise and motion (r12b 1.8)
  - Our own test (rendered head, one laptop): turns and nods are where every product slipped, 1
    to 17 px (row 8.43; one run each except Fittingbox); Fittingbox lost the glasses for 2.9 s
    when the head turned toward the dark side in side light (row 8.29)
- **Does 4D (using time) help?** Partly. Coming back after a fast move is ordinary tracking from
  picture to picture, which four products already do (r11 5.a). A smoothing filter that adapts to
  speed (the "One Euro filter": strong smoothing when still, light when moving) is made "To
  minimize jitter and lag" (its authors), but, in r11's judgement, "cannot correct a placement
  that is wrong at a turned angle"; that needs the
  personal face shape of 15.1 (r11 5.d)
- **What our design must do (JUDGEMENT):**
  - Own the smoothing: a speed-adaptive filter on the head position, worked out from the rigid
    parts of one fixed personal face shape, so that eye moves and smiles do not move the glasses
    (r12b 1.5, 1.14). Test: picture delay 1 frame or less and glasses lag 0.25 frames or less on
    the rig (row 10.2)
  - Build the "face lost" path first, not as later tuning: search again at once from the last
    known place. Test: 0% missing in the rig's fast shake, back within 0.3 s if ever lost (row
    10.3)
  - Test turns, nods and dark-side light as named cases. Target: turn and nod error under 1.5 px
    on the rig (row 10.4)
- **Checked:** checked by checker v4 (docs/09): PARTLY RIGHT; "Shaking is left to each builder"
  narrowed (the free trackers smooth a little), the iPhone item now says a MediaPipe maintainer
  reports it fixed in iOS 1.2.3 (saved copy lines 218 to 225, read by checker v4; the fix itself
  not tested), the One Euro line uses its authors' words,
  the shake test's limits added. Re-read in saved copies: changelog lines 405, 438, 462; #4130 lines
  139, 162 to 163; Jeeliz #290 line 135; WebAR.rocks README line 311; Face Mesh V2 card lines 81 to
  101; #6393. Earlier: rows 4.15, 8.28, 8.29 and the numbers of 10.2 to 10.4 CONFIRMED (docs/05,
  docs/06); row 8.43 is a judgement on checked rows; r12b 1.5 and 1.14 not re-opened

**15.3** Placement and fit: the frame must sit on the nose and ears where this frame would really
sit on this face, without floating off or sinking in, also when the face moves
- **Who struggled, with evidence:**
  - Warby Parker pulled its first website try-on soon after launch; its e-commerce director:
    "getting fit right ... was a technical challenge that required a bunch of revisions" (row
    4.6; r12a 2.2)
  - Amazon's patent names the usual fault: overlaying the glasses "results in portions of the
    eyewear floating off the user's face or sinking into the user's face" (r12a 2.4). A vendor,
    Auglio, lists the same first: "Frames that float slightly away from the face" (r12a 5.5)
  - Warby Parker's patent: how a frame sits "is a function of the precise shape of the
    spectacles' face front and the three-dimensional shape of the customer's nose and bridge",
    so "typical features will give rise to unrealistic results" (r12a 2.3). Fittingbox added an
    option to "display glasses lower on the face" in July 2025 and "Improved initial frame
    positioning" in December 2026 (reasons not stated; r12a 2.1)
  - Google's ready-made head position tilted 3D objects when the face was not in the middle of
    the picture (one developer's report, 2023, then seen in Google's own demo too). In July 2025
    he wrote that Google's demo "no longer has the misalignment" while his own three.js setup
    still did; he was asked to try version 1.1.0, and the issue was closed for no reply ("stale"),
    so whether it is fixed is not known (r12b 2.2; saved `gh-mediapipe-4759.txt` lines 125, 216,
    305, 371, 393)
  - Our own test (rendered head, one laptop): Fittingbox's lenses sat 9 to 13 px from the eye
    centres, mostly below and outside (row 8.27); ShopAR's lenses sat above the eyes with the
    chin down, 17.3 px (row 8.34, one run)
- **Does 4D (using time) help?** Yes for the moving face, but untested: fit while smiling or
  talking is "the one deep problem that truly needs time", yet the inputs (exact bridge shape,
  skin grip, frame weight) cannot be measured from a webcam today (r11 5.h; rows 13.4 to 13.6).
  Placement that is wrong at a turned angle comes from a poor 3D face shape, whose cure is a
  personal face shape kept over the session (r11 5.d, 5.b)
- **What our design must do (JUDGEMENT):**
  - Place each frame by contact between its 3D shape and the shopper's own nose and ear shape,
    not by one fixed anchor point (r12a 2.3, 2.5); each catalogue frame carries fit data such as
    bridge type and nose pads (row 13.14). Test: on the rig head, whose 3D shape is known, no part
    of the frame floats off or cuts into the face at any angle, checked picture by picture
  - The first version of "fit while moving" is a warning with its uncertainty ("likely to touch
    your cheeks when you smile"), tested on a smiling test head before any claim (row 13.14)
  - Do not claim comfort; even a vendor says a try-on cannot show a pinch at the nose (r12a 2.6)
- **Checked:** checked by checker v4 (docs/09): PARTLY RIGHT; the MediaPipe head-position item
  corrected (one developer's report; by July 2025 Google's own demo no longer showed it; closed for
  no reply, fix not known; line 305 re-read by checker v4), "reasons not stated" added to
  Fittingbox's positioning changes. Re-read in saved copies: TechCrunch 2019 lines 67, 69;
  US11798248 line 169; Auglio line 68; US11783557 lines 260, 831; changelog line 200 and release
  notes line 35; Fynd line 39; #4759. Earlier: row 4.6 CONFIRMED (docs/05, docs/08); rows 8.27 and
  8.34 CONFIRMED (docs/06); rows 13.4 to 13.6 now checked by checker v4 (13.4 to 13.6 PARTLY RIGHT,
  corrected); r12a 2.5 checked only for its quote

**15.4** Arms, ears and hair: the frame's arms must go behind the ears and under the hair, and
stay hidden when the head turns
- **Who struggled, with evidence:**
  - Google's face points cover only the front of the face. A developer (2025): "the temples behind
    ears are still visible ... in side view". The MediaPipe team's reply: "Official examples for
    the new Face Landmarker are not yet available. Furthermore, our team currently lacks the
    bandwidth to address this request immediately" (2025; r12b 3.2;
    https://github.com/google-ai-edge/mediapipe/issues/5944)
  - Snap's eyewear template needs extra parts: "Mask head sides: Adds a 3D mask that will improve
    the occlusion of the glasses especially with hair and ears" (r12a 4.1). Zakeke offers to hide the arm ends,
    which "prevents any possible issues with temples being incorrectly positioned behind the ears
    on different head shapes" (row 4.13)
  - The invisible head used to hide the arms (an "occluder") also hid things it should not in two
    forum threads (three.js 2024, Babylon.js 2020); in the Babylon.js one a built-in switch had
    been suggested, "but I don't think it has been done yet" (r12b 3.1). A 2026 review: arms can
    flip into view as the head turns, "because changes in ordering can expose a temple that should
    remain hidden" (r12b 1.11); for hair crossing the rim the review found no validated method, and
    says this does not prove that none exists (r12b 3.4); a hair mask made picture by picture
    flickers, and the usual cure was "too computationally expensive" for phones, so Google's 2019
    paper fed in the previous picture's mask instead (r12b 3.7)
  - Our own test: arms stopped short of the ear or lay over it (row 8.22, judged by eye)
- **Does 4D (using time) help?** Partly. Building the sides of the head and the ear position from
  the pictures where the shopper turns, and keeping that shape, is plausible and partly sold
  already as a paid extra; no independent number was found (r11 5.e)
- **What our design must do (JUDGEMENT):**
  - Hide the arms with a whole invisible head that has ears, fitted to this shopper from the turn
    pictures, not with the front-only face mesh (r12b 3.2, 3.3; r11 5.e)
  - Keep the hide-or-show decision of each arm steady over time, so an arm never flickers into
    view on a turn (r12b 1.11). Test: the 45-degree turn of the rig as a named case, arm visible
    or hidden checked picture by picture against the known head
  - Hair is not testable on the present bald test head (section 0); a head with hair is needed
    before any claim about hair
- **Checked:** checked by checker v4 (docs/09): PARTLY RIGHT; "immediately" restored in the
  MediaPipe reply, Snap's exact words, "3D engines have no simple switch" narrowed to the one 2020
  Babylon.js answer, "not a solved, tested problem" changed to the review's "no validated method",
  Google's own hair-mask fix added. Re-read in saved copies: #5944 lines 107, 183; Snap template
  line 121 (r2) and 88 (r4); three.js 63140 line 40; Babylon.js 10407 line 11; MDPI review lines
  445, 491; hair paper line 40; Zakeke line 49. Earlier: row 4.13 CONFIRMED (docs/08); row 8.22
  CONFIRMED for Fittingbox and Perfect Corp (docs/06); r12b 3.3 and r11 5.e read in the research
  files only

**15.5** Realism: lenses, clear plastic, thin metal, the frame's shadow and the room's light must
look real, and still run fast on a phone
- **Who struggled, with evidence:**
  - Fittingbox's computer-graphics manager (April 2024): see-through surfaces such as "crystal
    frames and tinted lenses" drawn the usual way ("Alpha Blending") are "not very realistic"; he
    says Fittingbox "overcame this challenge" with its own material model. Frames of several
    layers are drawn layer by layer, back to front ("Depth Peeling"), and "One of the main challenges we
    faced was to make this fast for all the devices we target, especially on the mobile web
    platform"; frosted materials were still being worked on (r12a 5.6; saved
    `r12a-fb-expert-talks-rendering.txt` lines 51 to 60)
  - Fittingbox's frame shadows took three rounds (added October 2024, retuned December 2024, a
    missing-shadow fix January 2025) and are sold only "for Premium Experience licenses"; lenses
    needed a fix for reflections that were "too strong" and two fixes for tinted (photochromic)
    lenses (r12a 5.1, 5.2). In June 2026 it added a switch to show "lower quality frames in 3D
    Viewer" to some clients, reason not stated (r12a 5.3)
  - Developers: clear acetate frames drawn as see-through "loose the hinge" from the side (r12b
    4.1); a three.js glass setting hides other see-through parts behind a lens (r12b 4.2); thin
    objects and thin highlights "flicker" and look "jagged" unless more pixels are drawn, which
    costs drawing power (general three.js threads, not glasses posts; r12b 4.3); a large lighting picture (.hdr) was the cause found for
    random "context lost" crashes on iPhones in one thread (r12b 5.12)
  - Research: Meta's lab says relighting glasses like the room is "too expensive for real-time
    use" in its own model (r12b 4.9); a 2026 review lists frame, shadow, reflection and lens
    bending together, and matching the room's light, as open challenges (r12b 4.5)
  - Our own test: nothing we tested looks like a real photo; no frame shadow on the face (row
    8.22, judged by eye)
- **Does 4D (using time) help?** No. Realism is mostly a per-picture drawing problem (light,
  shadow, lens); time only keeps the light from flickering, and calling it "4D" would be hype (r11
  5.g; row 13.13)
- **What our design must do (JUDGEMENT):**
  - Plan quality levels per device from day one (shadow, lens look, edge smoothing), chosen by a
    measured speed check on the device, not by its name; Fittingbox added a lower-quality switch,
    for its 3D Viewer, only in June 2026 (r12a 5.3)
  - Shadow on the face, lens look and arm-to-ear contact by default, not as a paid extra (row
    10.8). Test: judged blind against real photos of the same frame
  - Own drawing rules for clear frames, lenses and thin metal, tested on named hard frames
    (clear acetate, tinted lens, thin metal, rimless) on both a laptop and a cheap phone; keep
    lighting pictures small (r12b 4.1 to 4.3, 5.12)
- **Checked:** checked by checker v4 (docs/09): PARTLY RIGHT; the Fittingbox interview split into
  what it says it overcame (see-through surfaces) and what it calls hard to make fast (Depth
  Peeling for layered frames; lines 53 to 56 re-read by checker v4), "in 3D Viewer" added to the
  lower-quality switch, the thin-object threads marked as general three.js threads, "the leader"
  replaced by Fittingbox. Re-read in saved copies: changelog lines 58, 123, 158, 251, 302, 305 and
  release notes line 126; three.js 76096, 47113, 42065, 30713; MEGANE line 863; MDPI review line
  661; Babylon.js 52293 line 15. Earlier: row 8.22 CONFIRMED for Fittingbox and Perfect Corp
  (docs/06); rows 10.8 and 13.13 as marked there; r11 5.g read in r11 only

**15.6** The 3D frame catalogue: every frame a shop sells needs a correct 3D model, at its true
size, before it can be tried on
- **Who struggled, with evidence:**
  - Fittingbox, which makes the 3D frames itself: "it usually requires 3 weeks after reception of
    the frames", "5.000 frames per month in average"; its 2-photo method: "We cannot ensure quality
    rendering for thin-framed or rimless glasses, sports-style frames" (r12a 6.6; row 10.12). A
    studio pipeline with its own tool builders and graphic artists (r12a 6.5). From January 2024
    to August 2026, 12 changelog entries were about frames with no 3D model ("frame not available",
    "unknown frame"; grouped by keyword script, rough; r12a 6.1; first entry version 10.2.0,
    "January 5th, 2024" in the saved release notes line 143)
  - Warby Parker in 2019: each frame needed "3D artists" and "lots of revisions to get it pixel
    perfect" (row 4.6; r12a 2.2). Fynd (GlamAR): "The real work is in building the 3D catalogue";
    more than 1,000 frames took a quarter (row 2.13)
  - Shops' own 3D frames can arrive at the wrong size: Zakeke tells shops "it's paramount that the 3D
    model uploaded inside the VTO has real dimensions" and to fine-tune each frame by hand with
    arrows and "+ and -" buttons (r12a 6.3). Jeeliz calls its 3D frame widget its "legacy
    solution"; its new one makes the 3D frames "from pictures extracted from the product page"
    (r12a 6.2)
  - In the free glasses try-on projects, adding or converting frame models was the most frequent
    theme: 18 of 75 issue titles, against 2 on tracking quality (counted by keyword script, rough;
    r12b 7.3). A 2024 paper: the thickest part of a frame is "usually less than 5 mm", with few
    textures, so scanning and photo methods struggle (r12b 4.12)
- **Does 4D (using time) help?** Not covered (r11 does not treat the catalogue), except that each
  frame would need fit data for placement (row 13.14)
- **What our design must do (JUDGEMENT):**
  - Design the catalogue pipeline with the engine, not after it (row 11.10): photo or file in,
    checked 3D model out, owned by the seller (row 10.12)
  - Check every model's size automatically against the frame's printed size (lens width, bridge,
    arm length) before it goes live; never place frames by hand one by one (r12a 6.3)
  - Give "no 3D model yet" a planned path for the shopper and a signal for the shop, from the
    first version (r12a 6.1). Test: our photo-to-3D accuracy against a real frame of known size,
    including a thin metal and a rimless frame (row 10.12)
- **Checked:** checked by checker v4 (docs/09): PARTLY RIGHT; "May 2024" was WRONG, corrected to
  January 2024 (release notes line 143: version 10.2.0, "January 5th, 2024", re-read by checker
  v4); "12 entries" (rough keyword grouping) and 18 of 75 reproduced with the project's own
  scripts; Jeeliz and Zakeke brought to their pages' words; "makes frames" made "makes the 3D
  frames". Quotes of r12a 6.2, 6.3, 6.5, 6.6 and r12b 4.12 found in the saved copies. Earlier: rows
  2.13 (wording corrected by docs/08) and 10.12 CONFIRMED (docs/05); rows 4.6 and 11.10 CONFIRMED
  (docs/05, docs/08)

**15.7** Devices, browsers and cameras: the try-on must work, or fail with a clear way out, on
every phone and computer, including iPhones, links opened inside apps, and the newest Android chips
- **Who struggled, with evidence:**
  - Google's free face tracker stops after the first few pictures on the newest Snapdragon phones
    (Galaxy S25 Ultra, OnePlus 13) when it runs on the graphics chip; a developer: "delegate:
    "CPU" resolves it on all affected devices"; still open 21 months after the report (r12b 5.6).
    It did not work in iPhone browsers for about two months in 2023 (r12b 5.5)
  - Links opened inside Instagram on iPhone or Facebook: "Live Try-on is disabled because of
    camera restrictions" (Auglio's table for its own try-on; Instagram on Android is listed without
    that note; r12a 10.5). In Apple's bug tracker: in an app's browser window "the
    frame remains black. No feedback to the user is given", and "regular users have difficulty
    finding or understanding why they have to click the little "Open in Safari" icon" (2018,
    fixed for Safari's own in-app window in iOS 13; r12b 5.9). Inside an Android app's web window
    the camera is refused unless the app's own code allows it: "If this method isn't overridden,
    the permission is denied" (Android's reference; r12b 5.15). Every iPhone browser is Safari's
    engine inside, outside the EU and Japan (r12b 5.24)
  - Fittingbox needed advance work for new iPhone systems, twice in its changelog (iOS 18 in
    September 2024; "Preventative fix for the new iOS version", March 2025), and black screens came back in three forms from 2024 to 2026 (r12a 7.3, 7.4).
    Banuba's changelog has 77 lines with "crash" and 11 with "memory leak" (counted by keyword
    script, rough; r12a 7.9). The browser can take the 3D drawing away at any time ("context
    lost"), and the page must rebuild it (WebGL specification; r12b 4.4, 5.12)
  - A vendor gave up full coverage: "testing every browser version and device combination is no
    longer feasible" (Auglio; r12a 12.3)
  - Our own tests: none on a phone (section 0); one product showed "allow permissions" although the
    camera was allowed, and worked after we lowered its camera request; that its picture-size
    request was the cause is not checkable (row 4.17)
- **Does 4D (using time) help?** Not covered by r11. Our reading: no; these are platform faults,
  not problems of movement over time (JUDGEMENT)
- **What our design must do (JUDGEMENT):**
  - Two tracking paths from day one, graphics chip and main processor, with a live check that
    switches when tracking stops (r12b 5.6). Test: on a real newest-Snapdragon phone and an old
    iPhone, glasses drawn within the start-up target and kept for the whole rig movement
  - Detect the in-app browser, the refused camera, the lost 3D drawing and the muted camera, and
    give a way out ("open in your browser", or a photo mode) instead of a black screen (r12b 4.4,
    5.9, 5.19; row 10.9). Test: each case on a list of real devices shows a message, never black
  - Open the camera once, accept 640x480, ask for more only as a wish (r12b 5.20, 5.22; row 4.17)
- **Checked:** checked by checker v4 (docs/09): PARTLY RIGHT; row 4.17's cause no longer stated as
  fact (row 4.17 says NOT CHECKABLE), Auglio's in-app line narrowed to its table, "each new iPhone
  system" made "twice" (r12a 7.3: Sep 2024 and Mar 2025), heading allows a clear way out. Quotes of
  r12a 7.3, 7.4, 10.5, 12.3 and r12b 4.4, 5.5, 5.6, 5.9, 5.15, 5.19, 5.20, 5.24 found in the saved
  copies; Banuba's 77 and 11 recounted. Earlier: row 4.17 as marked there (message seen, cause not
  checkable, docs/06); row 10.9 CONFIRMED (docs/06, docs/08); r12b 5.12 and 5.22 read in r12b only

**15.8** Speed: a small download, a fast start, and steady speed on weak, hot or battery-saving
devices
- **Who struggled, with evidence:**
  - Fittingbox worked on its start-up for three years: "cut down the starting time" (November
    2023), "reduce the size of the libraries" (September 2024), then a loading screen to "Reduce
    user uncertainty and abandonment" (July 2025), then "reduce waiting before shoppers can start"
    (December 2026) (r12a 7.1). It also needed a "Poor connection" pop-up and its threshold
    changed (r12a 7.2). Our test: 3.4 to 4.9 s and 14.9 MB to the first glasses (row 8.24, three
    runs), about
    95 s on Chrome's simulated Slow 4G (row 8.31, one run, including about 4 MB of the demo
    page's own pictures); most products we tested start slowly (row 8.40, mostly one run each)
  - With Google's free face tracker, about 15.5 MB must download before the first face is
    tracked (one developer's count, not re-measured by us; r12b 5.2). Since Chrome 86 the
    browser keeps a separate copy per site, so the same engine downloads again on every shop
    (r12b 5.28); Safari deletes a site's stored files after seven days of use without a visit
    (r12b 5.29). The first run is slow while the graphics programs are built (r12b 5.36, 6.6)
  - Tracking plus drawing can take the whole graphics chip: Jeeliz says of its widget "it is normal
    that the GPU is running at 100%", and that the page around it "can be laggy" (r12a 7.6; r12b
    6.1). Running a deep-learning model on the graphics chip in the browser made the page up to
    62.7% less smooth in one study (general models such as SSD-MobileNetV2, not a face model; r12b
    5.35). Phones slow down when hot (r12b 6.8, 6.12); iPhone's Low Power Mode caps drawing at 30
    pictures a second, on purpose (r12b 6.5)
  - A kit maker tests only on top phones (DeepAR's list has no low-cost phone; r12a 7.10). Our
    test: at Chrome's simulated 6x CPU slowdown Fittingbox fell to 7.5 pictures a second and a
    292 ms picture delay (row 8.30); a simulated slowdown is not a real weak device (row 8.46)
- **Does 4D (using time) help?** Not covered by r11. Our reading: no, because using earlier
  pictures adds computing rather than saving it (JUDGEMENT)
- **What our design must do (JUDGEMENT):**
  - Targets: first glasses under 1.5 s after the click and under 5 MB by then; usable on Slow 4G
    within about 15 s (row 10.1). Load in parts: a small model first, the rest while the shopper
    already sees glasses; build the graphics programs before the shopper clicks (r12b 6.6)
  - Run the face model on fewer pictures than are drawn and off the page's main thread, so the
    shop's page stays smooth (r12b 5.35, 6.1). Test: the shop page's own drawing rate with and
    without the try-on running, against a limit written before the run
  - Time every test over several minutes on real cheap phones, with the power mode named; the
    glasses must look right at 30 pictures a second (r12b 6.5, 6.8; row 10.5)
- **Checked:** checked by checker v4 (docs/09): PARTLY RIGHT; Jeeliz's words made conditional as in
  its README, the 62.7% study marked as general models, not a face model (saved
  `arxiv-2402.05981-dl-inference-in-web-browsers.txt` lines 112, 2059, re-read by checker v4), "kit
  makers" made one kit maker, "three runs" added. Fittingbox quotes of r12a 7.1 and 7.2 found in
  the saved release notes and changelog. Earlier: rows 8.24, 8.30, 8.31 and the numbers of 10.1 and
  10.5 CONFIRMED (docs/06); rows 8.40 (corrected by docs/08) and 8.46 are judgements on checked
  rows; r12b 5.2 (one developer's count), 5.28, 5.29, 5.36, 6.1, 6.5, 6.6, 6.8, 6.12 read in r12b
  only

**15.9** Glasses wearers: people who wear glasses cannot see well without them, and removing
their own glasses from the live picture is the hardest feature to keep working
- **Who struggled, with evidence:**
  - At Fittingbox, removing the shopper's own glasses had 13 changelog entries, 12 of them fixes,
    over 27 months; one fault ("removal was not properly applied when switching from 3D viewer to
    live mode") was fixed in June 2025 and again in August 2025 (grouped by keyword script, rough;
    r12a 8.1, 12.1). Its co-founder: "you don't have any clue about the color of the temples
    because you don't see it on the image", so removal must invent what the camera never saw
    (r12a 8.2)
  - Each of the three makers whose words we read names where its removal fails: Fittingbox
    "especially rimless frames" or "not facing the camera directly"; Perfect Corp on its old
    method: "smudged skin, or a distorted eye area"; Snap: "regular glasses (not shaded)" only (row
    4.14). A face-tracking kit maker, Banuba, added "Glasses detection" only in December 2025 (r12a
    8.3)
  - Why it matters: "If they take their glasses off, the screen turns blurry" (Perfect Corp),
    and sellers offer a recorded video instead (row 2.5). A 2020 paper: no try-on system it knew
    "considered processing in case users wear their own glasses" (the authors' claim; r12b 1.16).
    Thick frames made an older face tracker fail far more often (67.7% against 15.4%, but on
    different drivers, so not a paired test; r12b 1.17)
  - Our own test: at Specsavers (Fittingbox inside, with removal), in back light, the face showed
    as a smeared double copy with the glasses on the nose and mouth for several seconds (row 4.19,
    one run, judged by eye)
- **Does 4D (using time) help?** No, not by itself. A recorded moving head helps glasses wearers
  as an addition to live, not a replacement; live removal is the direct fix but broke in back
  light in our one run at Specsavers (r11 5.f, its JUDGEMENT; rows 4.19, 13.13)
- **What our design must do (JUDGEMENT):**
  - Do not start with live removal (row 11.8). Order of risk: a recorded video taken with glasses
    off and watched with them on; then "try over your own glasses"; live removal only after it
    passes rimless, tinted and turned-head cases on the rig (row 10.7)
  - Tracking must work with the shopper's own glasses on, including thick frames. Test: the rig
    head wearing a thick and a thin real-shape frame, with the same targets as 15.2
- **Checked:** checked by checker v4 (docs/09): PARTLY RIGHT; "every maker" made the three makers
  whose words were read, "large" dropped (no source), the 4D line keeps "one run, back light". 13
  removal entries, 12 saying "fix", reproduced with the project's changelog script; co-founder,
  Banuba (1.17.7, 19 Dec 2025) and 2020-paper quotes found in the saved copies. Earlier: rows 2.5,
  4.14 and the facts of 10.7 CONFIRMED (docs/05); row 11.8 CONFIRMED (docs/05, docs/08); row 4.19
  not checkable in full (docs/06); r12b 1.17 read in r12b only

**15.10** Work around the engine: fitting into the shop's page, the consent screen, the camera
request, translations and privacy fill more of Fittingbox's changelog than tracking does (rough
keyword count)
- **Who struggled, with evidence:**
  - Fittingbox's changelog, 228 entries from November 2023 to November 2026, grouped by a keyword
    script (rough; one group per entry): interface names changed in its 2023 rewrite 40, the shop
    screen around the try-on 32, fitting into the shop's own page 31, the consent screen 19,
    devices and browsers 18, translations 16, glasses removal 13, missing 3D frames 12, rendering
    11, face tracking and detection 8, true size 4 (r12a section 0). The engine itself may be
    under-described there ("Update of the VTO internal engine" is one line)
  - Twice a consent-screen fault hit the start of the try-on: "the disclaimer was, in rare cases, not
    displayed, which would prevent the experience from starting" (December 2023); "the VTO would
    not properly react to the consent notice being validated" (July 2024) (r12a 9.1)
  - Fittingbox broke its own interface for shops in 2023 (40 names added, renamed or replaced) and
    again in 2024, then added console checks and warnings for shops' developers who wire it up
    wrongly (r12a
    10.1, 10.2). In the free projects, setting the try-on up inside an app or website was the
    second theme, 17 of 75 issue titles (keyword script, rough; r12b 7.3)
  - The camera request: inside a shop's page as an iframe, the camera works only if the shop's
    page allows it (Chrome's documentation; r12b 5.21). Chrome's figures for all kinds of
    permission prompts on desktop: only 12% allowed when shown without a user action, 30% after
    one (not camera-only; r12b 5.30)
  - Privacy and platform risk: Google's iPhone and Android face libraries send usage data by
    default with no setting to turn it off (one issue and one contributor's answer; the web
    library not checked; r12b 5.11). Builders lost their effects when Meta closed Spark (row 4.3),
    and 8th Wall's builders lost editing and export on 28 February 2026, with hosting to end after
    28 February 2027, as Niantic winds it down (r12b 5.10)
  - Our own test: some products showed no consent before the camera, one ran behind its consent
    box before it was ticked (row 4.20); many failures were silent or misleading (row 8.45)
- **Does 4D (using time) help?** Not covered by r11. Our reading: no (JUDGEMENT)
- **What our design must do (JUDGEMENT):**
  - A small, versioned interface for shops that we never break, with a built-in self-check that
    tells the shop's developer what is wired wrong (r12a 10.1, 10.2). Test: the self-check catches
    a missing iframe camera permission and a wrong frame code
  - The camera is asked for only after the shopper presses "try on" and accepts a short consent
    sized for the smallest phone screen; a refused camera leads to a photo path (r12b 5.30; rows
    10.9, 4.20). Texts and translations are data, kept out of the code (r12a 11.3)
  - No face data and no usage data leaves the device unless the shop and the shopper agree; a
    network log must show it (row 10.11; r12b 5.11). Our own engine, not a platform that can close
    (rows 11.1, 4.3; r12b 5.10)
- **Checked:** checked by checker v4 (docs/09): PARTLY RIGHT; heading says Fittingbox (not "the
  leader") and "rough keyword count"; consent line, console-check line and 8th Wall line brought to
  the saved pages' words. The 228 entries and every group count reproduced with the project's
  changelog script; 17 of 75 reproduced; consent, web.dev (12%, 30%), MediaPipe #6397 and Niantic
  quotes found in the saved copies. Earlier: rows 4.3 (docs/08), 10.9 (docs/06, docs/08), 11.1
  (docs/05, docs/08) CONFIRMED; row 4.20 CONFIRMED for four products (docs/06); row 8.45 is a
  judgement on checked rows; row 10.11 as marked there; r12a 11.3 and r12b 5.21 read in the
  research files only

**15.11** Testing and measuring: there is no shared test for live try-on, and builders shipped
faults they could not see on their own devices
- **Who struggled, with evidence:**
  - The maintainer of WebAR.rocks: "AFAIK there is no performance benchmarks to compare different
    webar solutions ... The performance of the techs is highly platform dependant" (r12b 7.1). A
    2026 review: "No shared benchmark linking facial inputs and preparation outputs to physical
    frame-fit ground truth was identified" (r12b 2.7)
  - Phone-only faults stay open: the Jeeliz maintainer, on a fault seen only on Android: "I don't
    have an android phone to test ... You can also mail me a device with the issue"; an iPhone
    crash report was closed by a bot after Google wrote "We are not able to reproduce the issue"
    (r12b 7.2)
  - Snap: "The preview window in Lens Studio does not accurately reflect how a Lens will perform in
    a Web browser" (r12a 12.2). A Fittingbox fault came back after its fix (r12a 12.1). Fittingbox
    added field data over three years (events such as "initialization time", a "detectionFailed"
    signal, short surveys; r12a 11.2, 1.3); that this was to find problems on shoppers' devices is
    r12a's reading
  - What should be measured, says the review: "capture-to-display latency, initialization,
    dropped frames, and sustained operation", plus "tracking loss and recovery" (r12b 7.6); none
    of the five systems in its Table 4 has a complete camera-to-screen delay measured (r12b 6.9).
    Not found by us: any vendor that publishes its delay (row 10.13)
  - What we have: a test rig whose method passed 17 of 18 control checks with known answers (row
    8.23), with a rendered head on one laptop; no phones yet (section 0)
- **Does 4D (using time) help?** Not covered by r11. A smiling and talking test head, built from a
  head model that allows company use (FLAME 2023 Open), would let the rig test fit while the face
  moves (row 13.10)
- **What our design must do (JUDGEMENT):**
  - Every release runs through the same rig and its numbers are published (row 10.13); each fixed
    fault gets a rig case so it cannot come back unseen (r12a 12.1)
  - Add a bench of real devices before claiming "any device": cheap Android phones, the newest
    Snapdragon, old and new iPhones, an old PC, tested on beta phone systems too (r12a 7.3; r12b
    5.6, 7.2). Safari's built-in fake camera can run the camera path in automatic tests (r12b 7.5;
    it plays a test pattern, not a face)
  - Field data from day one, with consent: start-up time, tracking-loss count, device and browser,
    never the face (r12a 11.2; row 10.11)
- **Checked:** checked by checker v4 (docs/09): PARTLY RIGHT; "and is rarely measured" (not in the
  quoted review line) now rests on r12b 6.9, re-read by checker v4; the bot closing and the
  field-data sources corrected; "browsers' fake cameras" made Safari's. Quotes of r12b 7.1, 7.2,
  7.6, 2.7 and r12a 12.2 found in the saved copies. Earlier: rows 8.23 (docs/08), 10.13 (docs/05)
  CONFIRMED; row 13.10 now PARTLY RIGHT by checker v4 (licence words found)

**What this section did not answer.** No builder was interviewed; every struggle here is what
builders wrote in public. Warby Parker's own engineering post on placing the frame could not be
opened from this PC; Perfect Corp's release notes are blocked here; Stack Overflow could not be
read; no engineering post by Lenskart, Zenni, Camweara or KiXR about their struggles was found by
us (r12a and r12b, "Not found / not checked"). Whether each fixed fault is still fixed on today's
phones was not tested: nothing in this section was run on a phone. Reddit, Quora, X, Unity, ARKit
and ARCore forums and Snap's Camera Kit forum were not searched, and DeepAR's changelog was not
found (r12b and r12a, "Not found / not checked"). Section 15 was checked by checker v4 on
2026-12-11 (`docs/09-REPORT-CHECK-SECTIONS-13-15.md`); each Checked line gives its verdict.

**15.Z The deep problems ranked for our design (JUDGEMENT)**

Ranked by four things together: how many builders recorded the struggle, whether it is still
open, how much it hurts the two things the owner says matter most ("at the end real and fast is
matter", as quoted in `docs/research/r13c-...`), and how much it costs to add later instead of
designing it in.

1. **15.1 True size.** Still open even at Fittingbox: its automatic size was rolled back after 14
   days, and on our rig (rendered head, one laptop) its size swung about 10% between sessions; the
   free tracker's own scale was the same for every face (its team, 2021). Recorded by Fittingbox
   and forum developers and named in a Warby Parker patent; Jeeliz's free widget could not measure
   pupil distance (r12b 2.4). A wrong size makes the try-on untrue however well it is drawn. Time helps
   only partly.
2. **15.5 Realism.** The owner's "real". Nothing we tested looks like a photo (judged by eye);
   Fittingbox sells shadows only as an extra and called making its layered-frame drawing fast on
   the mobile web one of its main challenges; research lists it as open. It also pulls against "fast" on
   phones. Time does not help.
3. **15.8 Download and start-up speed.** The owner's "fast". Most products we measured start
   slowly (mostly one run each; Fittingbox 3.4 to 4.9 s and 14.9 MB in three runs); Fittingbox
   worked on it for three years; Chrome keeps a separate copy per shop and Safari deletes stored
   files after seven days without a visit, so first visits start cold. Open.
4. **15.7 Devices, browsers and cameras.** A running cost in the records of Fittingbox, Banuba,
   Auglio and Snap (r12a section 7, 10.5, 12.2, 12.3) and among users of Google's tracker, with faults
   open for
   months (the newest Snapdragon phones: 21 months). It decides "any user pc". It is also the
   biggest gap in our own evidence: no phone was tested.
5. **15.6 The 3D frame catalogue.** Not seen on screen, but without it there is no product: the
   most frequent theme in the free projects (rough keyword count), about 3 weeks per batch at
   Fittingbox (its own figure), and a newcomer starts with no frames (row 11.10).
6. **15.2 Tracking.** A must-have, not a place to win: four products kept the glasses through
   our fast shake (row 4.15, rendered head, one laptop). Turns and nods still slipped in every
   product measured on the rig (row 8.43), which ties it to 15.1 and 15.3.
7. **15.3 Placement and fit.** Warby Parker pulled its first web try-on, and its director named
   getting fit right as the first challenge; floating or sinking frames are still named as faults.
   Fit while smiling is, in r11's judgement, the one problem that truly needs time, but it is untested and its inputs
   cannot be measured from a webcam: a later step.
8. **15.4 Arms, ears and hair.** Open: arms can flip into view on a turn (r12b 1.11), and in our
   test they stopped short of the ear or lay over it (row 8.22, judged by eye); Snap's template
   hides them behind an invisible head shape and Fittingbox sells paid "Premium Positioning" of
   the arms, by their own pages; hair cannot be tested on our present head.
9. **15.10 Work around the engine.** The largest share of Fittingbox's changelog by a rough
   keyword count, so, as far as that count shows, it is where Fittingbox's recorded work went; but
   the fixes are known. Low risk, much time: cheap only if designed from day one.
10. **15.9 Glasses wearers and removal.** Fittingbox's most-fixed feature (12 of its 13 entries
    say "fix", the most of any group by a rough keyword count), still failing in named cases. Last for the first version because starting with live removal is a trap (row 11.8);
    a recorded video and "try over your own glasses" come first.

Not ranked: **15.11 Testing**, because it is how every other problem is proved. Build it first:
the rig exists for one laptop; a bench of real phones is missing.

## 16. Sources

Every web address used in sections 0 to 6 and 8 to 12, with when it was read (the time is from
`logs/fetch-log.csv`; "12-10" is 2026-12-10, "12-11" is 2026-12-11). A copy of each page is in
`work/pages/<site>/`. Project files and screenshots are named in the rows themselves. Sections
7, 13, 14 and 15 give their addresses in their own statements, with their saved copies.

**Company pages (COMPANY)**

- https://fittingbox.com/en/glasses-virtual-try-on/luna-virtual-try-on (read 12-10 23:50; rows 2.3,
  6.3, 8.32, 10.10)
- https://fittingbox.com/en/resources/help-center/changelogs (read 12-10 23:39; rows 4.4)
- https://fittingbox.com/en/resources/help-center/release-notes (read 12-10 23:39; rows 4.4, 4.15)
- https://fittingbox.com/en/resources/help-center/compatibility (read 12-10 23:32; rows 2.15)
- https://fittingbox.com/en/resources/help-center/vto-requirements (read 12-10 23:32; rows 2.15)
- https://fittingbox.com/en/resources/help-center/faq-why-isnt-frame-removal-applied (read 12-10
  23:36; rows 2.15, 4.14)
- https://fittingbox.com/en/resources/help-center/do-you-offer-support-for-native-integration-mobile
  (read 12-10 23:38; rows 2.14, 9.5)
- https://fittingbox.com/en/resources/blog/fittingbox-acquires-ditto (read 12-10 23:38; rows 2.11,
  5.4, 6.4)
- https://fittingbox.com/en/resources/blog/fittingboxs-2025-wrapped (read 12-10 23:39; rows 5.3)
- https://fittingbox.com/en/resources/blog/from-pioneer-to-global-player-in-eyewear-virtual-try-on-fittingbox-celebrates-20-years-of-innovation
  (read 12-10 23:39; rows 5.3)
- https://fittingbox.com/en/resources/faq-eyewear-virtual-try-on-technology (address as given by the
  checker) (read 12-10 23:48; rows 5.3)
- https://fittingbox.com/en/resources/case-studies/e-retailers/specsavers-about-glasses-virtual-try-on
  (read 12-10 23:56; rows 5.1, 3.11)
- https://fittingbox.com/en/resources/case-studies/e-retailers/smartbuyglasses-about-glasses-virtual-try-on
  (read 12-10 23:58; rows 4.5, 3.12)
- https://fittingbox.com/en/resources/case-studies/in-store/fielmann-measures-impact-of-virtual-try-on
  (read 12-11 00:06; rows 2.17)
- https://fittingbox.com/en/digital-frames/3d-digitization and .../3d-digitization/3d-from-photo
  (read 12-11 00:02 (checker 00:17); rows 6.3, 10.12)
- Fittingbox's Amazon certificate page (saved
  `work/pages/fittingbox.com/r2-fittingbox-amazon-certified.txt`) (read 12-10; rows 5.3)
- https://patents.google.com/patent/US10042188B2/en (read 12-10 23:49; rows 10.8)
- https://www.fielmann-group.com/en/news/detail/fielmann-announces-multi-million-investment-in-augmented-reality-leader-fittingbox/
  (read 12-10 23:51; rows 5.4)
- https://www.prnewswire.com/news-releases/1-800-contacts-announces-acquisiton-of-leading-virtual-try-on-technology-company-ditto-301394928.html
  (read 12-10 23:47; rows 2.11)
- https://newsroom.snap.com/ar-enterprise-strategic-review (read 12-10 23:46; rows 4.1, 11.2)
- https://newsroom.snap.com/sps2022arshopping (read 12-11 02:29; rows 5.9)
- https://developers.snap.com/lens-studio/4.55.1/references/templates/object/Try-On/eyewear-try-on
  (read 12-10 23:59 (checker 12-11 00:12); rows 4.14, 10.17, 11.4)
- https://developers.snap.com/camera-kit/ar-content/lens-studio-compatibility (read 12-11 02:40;
  rows 11.1)
- https://ar.snap.com/blog/guide-web-ar-camera-kit (read 12-11 02:28; rows 6.11)
- https://ar.snap.com/blog/snap-camera-kit-ar-sdk (read 12-11 02:29; rows 11.1)
- https://spark.meta.com/blog/meta-spark-announcement/ (read 12-11 08:03; rows 4.3)
- https://finviz.com/news/372586/perfect-corp-reports-unaudited-financial-results-for-the-three-months-and-six-months-ended-june-30-2026
  (read 12-10 23:40; rows 4.9, 6.1)
- https://www.financialcontent.com/article/bizwire-2026-10-20-perfect-corp-launches-genai-powered-glasses-removal-letting-glasses-wearers-try-on-new-frames-without-taking-theirs-off
  (read 12-10 23:41; rows 2.5, 4.14)
- https://www.financialcontent.com/article/bizwire-2026-7-10-perfect-corp-enters-into-a-definitive-agreement-for-a-going-private-transaction
  (read 12-10 23:41; rows 4.9)
- https://www.financialcontent.com/article/bizwire-2025-12-2-perfect-corp-partners-with-tom-ford-fashion-to-deliver-ultra-realistic-3d-virtual-try-on-for-luxury-eyewear-redefining-the-digital-shopping-experience
  (read 12-10 23:41; rows 5.5)
- https://apps.shopify.com/youcam-makeup-official (read 12-10 23:41; rows 6.2)
- https://auglio.com/en/best-virtual-try-on-eyewear-2026 (read 12-10 23:29; rows 3.1)
- https://auglio.com/en/news/article/112-how-to-switch-eyewear-virtual-try-on-providers (read 12-10
  23:49; rows 2.12)
- https://auglio.com/en/knowledge-base/article/8-the-live-mode-doesnt-work (read 12-10; rows 4.12)
- https://apps.shopify.com/magic-mirror-fashion-optics-jewelry (and its one-star reviews page) (read
  12-10 23:41; rows 4.12, 6.7)
- https://apps.shopify.com/lesslens-virtual-try-on (read 12-10 23:46; rows 2.12)
- https://apps.shopify.com/metadome-virtualtryon (read 12-10 23:49; rows 4.11)
- https://camweara.com/pricing/ (read 12-10 23:47; rows 3.3, 6.6)
- https://www.glamar.io/solutions/eyewear-virtual-try-on (read 12-10 23:50; rows 3.3)
- https://www.kiksarvr.com/eyewear/Virtual-Try-On-For-Eyewear.html (read 12-10 23:50; rows 6.8)
- https://spikesecure.com/ar-virtual-try-on-development/eyewear/ (read 12-10 23:50; rows 3.8)
- https://www.threekit.com/ and https://www.threekit.com/immersive-shopping-suite (read 12-10 23:49;
  rows 4.7)
- https://zakeke.zendesk.com/hc/en-us/articles/14416061856796-Virtual-Try-On and .../10423358715036
  (read 12-10 23:48; rows 4.13)
- https://github.com/jeeliz/jeelizGlassesVTOWidget (read 12-10 23:55; rows 4.10)
- https://github.com/lastcode802/glassarview (commit feed) (read 12-10 23:56; rows 4.10)
- https://github.com/WebAR-rocks/WebAR.rocks.face (read 12-10 23:55; rows 3.5)
- https://ai.google.dev/edge/mediapipe/solutions/vision/face_landmarker (read 12-10 23:48; rows 3.5)
- https://huggingface.co/litert-community/MediaPipe-FaceLandmarker (read 12-10 23:49; rows 10.4,
  10.16)
- https://research.google/blog/mediapipe-iris-real-time-iris-tracking-depth-estimation/ (read 12-10
  23:48; rows 10.6)
- https://developer.chrome.com/blog/new-in-webgpu-121 (read 12-10 23:54; rows 11.5)
- https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SharedArrayBuffer
  (read 12-10 23:55; rows 11.6)
- https://raw.githubusercontent.com/Fyrd/caniuse/main/features-json/ (wasm-simd, webgl2, webgpu)
  (read 12-10 23:53 to 23:55; rows 11.5)
- https://flame.is.tue.mpg.de/modellicense.html; https://ibug.doc.ic.ac.uk/resources/300-W/;
  https://mmlab.ie.cuhk.edu.hk/projects/CelebA.html; https://github.com/NVlabs/ffhq-dataset (read
  12-10 23:50 to 12-11 00:03; rows 11.11)
- https://sell.amazon.com/tools/3d-ar (read 12-11 00:02; rows 5.8)
- https://www.zennioptical.com/help/frames-fitting/virtual-try-on (read 12-10 23:54; rows 2.4, 5.2)
- https://www.clearly.ca/thelook/?p=24086 (read 12-10 23:44; rows 2.2, 2.5)
- https://www.clearly.ca/en-ca/c/virtual-mirror (read 12-10 23:57; rows 5.7)
- https://www.glasses.com/gl-us (read 12-10 23:57; rows 5.7)
- https://www.eyebuydirect.com/virtual-try-on (read 12-10 23:59; rows 2.5)
- https://www.misterspex.de/brillen/ (read 12-11 00:00; rows 5.2, 3.10)
- https://www.zoff.co.jp/shop/ (read 12-11 00:00; rows 5.12, 3.14)
- https://www.owndays.com/sg/en/ (read 12-11 00:00; rows 3.15)
- https://www.visionexpress.in/ (read 12-10 23:51; rows 5.10)
- https://www.lenskart.com/corporate/ourtech (read 12-10 23:46; rows 10.16)
- https://allmind.ai/earnings/event/bt_WRBY_2023_Q3 (Warby Parker's results call) (read 12-10 23:46;
  rows 2.17, 2.22, 5.6)
- https://optical.org/resource/goc-research-reveals-impacts-of-commercial-pressures-on-optical-professionals-and-launches-thematic-review.html
  (the UK regulator) (read 12-10 23:47; rows 2.21)
- https://www.zeiss.com/vision-care/int/about-us/newsroom/news-overview/2022/background-article-zeiss-virtual-try-on.html
  (read 12-10 23:49; rows 2.23)

**Filings (FILING)**

- https://www.sec.gov/Archives/edgar/data/1504776/000150477624000006/wrby-20231231.htm (Warby
  Parker, annual report 2023) (read 12-10 23:46 (saved copy re-read 12-11 08:01); rows 2.19, 6.5)
- https://www.sec.gov/Archives/edgar/data/1899830/000110465922112496/tm2227810-1_f1.htm (Perfect
  Corp, F-1, 2022) (read 12-10 23:52; rows 4.9)

**Papers (PAPER)**

- https://pmc.ncbi.nlm.nih.gov/articles/PMC10389117/ (pupil distance apps, 44 people) (read 12-10
  23:41; rows 2.7)
- https://mackinstitute.wharton.upenn.edu/2018/offline-showrooms-and-customer-migration-in-omni-channel-retail/
  (Management Science 2018) (read 12-10 23:39; rows 2.16)
- https://pmc.ncbi.nlm.nih.gov/articles/PMC9502716/ (head-turn study, one person) (read 12-10 23:51;
  rows 10.4)
- https://www.mdpi.com/2079-9292/15/22/5282 (review of eyeglasses try-on, 2026) (read 12-10 23:53;
  rows 10.13)
- https://ar5iv.labs.arxiv.org/html/2203.10474 (glasses removal, 2022) (read 12-10 23:58; rows 11.8)
- https://arxiv.org/html/2608.20212 (video glasses removal preprint, 2026) (read 12-10 23:59; rows
  11.8)

**Press and law firms (PRESS)**

- https://www.quarles.com/newsroom/publications/seventh-circuit-narrows-bipa-healthcare-exemption
  (read 12-10 23:42; rows 2.10)
- https://www.biometricupdate.com/202409/vto-tool-liability-defense-rejection-underscores-uncertainty-and-risk-in-bipa-litigation
  (read 12-10 23:42; rows 2.10)
- https://www.afslaw.com/perspectives/alerts/biometric-privacy-class-actions-take-aim-virtual-try-retailers
  (read 12-10 23:43; rows 2.10)
- https://blogs.duanemorris.com/classactiondefense/2025/12/30/seventh-circuit-affirms-certification-of-bipa-class-comprised-of-customers-who-used-amazons-virtual-try-on-tool/
  (read 12-10 23:43; rows 2.10)
- https://www.healio.com/news/optometry/20240321/survey-shows-most-optical-products-purchased-in-store
  (read 12-10 23:41; rows 2.25)
- https://glance.eyesoneyecare.com/stories/2025-08-27/new-tvc-survey-reveals-tariff-and-inflation-impact-on-ecps/
  (read 12-10 23:47; rows 2.18)
- https://www.hrkatha.com/news/learning-development/lenskart-virohan-to-collaborate-bridge-gap-in-indias-eyecare-workforce/
  (read 12-10 23:55; rows 2.20)
- https://independentstrong.reviewob.com/index.php/2026/05/06/from-inventory-burden-to-bespoke-edge-a-one-of-one-optical-model/
  (read 12-10 23:47; rows 2.23)
- https://www.noibu.com/blog/podcast/glassesusa-guy-haimovitch-ecommerce-innovation (read 12-10
  23:50; rows 2.23)
- https://www.aop.org.uk/ot/features/2017/12/29/how-do-i-use-virtual-technology-to-help-patients-choose-spectacles
  (read 12-10 23:49; rows 2.24, 11.9)
- https://digitalterminal.in/tech-companies/fynd-brings-3d-virtual-eyewear-try-on-to-vision-express-india-with-glamar
  (read 12-10 23:50; rows 2.13, 5.10)
- https://technuter.com/e-commerce/fynd-powers-virtual-try-on-at-vision-express-with-glamar-tech.html
  (read 12-10 23:50; rows 2.13)
- https://yourstory.com/2019/08/reliance-stake-google-backed-fynd (read 12-10 23:52; rows 5.10)
- https://inc42.com/buzz/lenskart-ditto-3d-face-modelling/ (read 12-10 23:46; rows 4.5)
- https://inc42.com/buzz/exclusive-mirrar-bags-funding-to-help-retail-brands-deploy-3d-and-360-degree-shopping-experiences/
  (read 12-10 23:52; rows 6.9)
- https://inc42.com/buzz/pointai-bags-inr-47-cr-to-take-its-virtual-try-on-offering-global (read
  12-10 23:52; rows 6.10)
- https://techcrunch.com/2012/04/26/ditto-picks-up-3-million-from-august-capital-others-for-its-virtual-3d-eyeglasses-sales-site/
  (read 12-11 00:07; rows 4.5, 6.9)
- https://techcrunch.com/2019/02/04/warby-parker-dips-into-ar-with-the-launch-of-virtual-try-on
  (read 12-10 23:54; rows 4.6, 5.6)
- https://techcrunch.com/2021/05/13/walmart-acquires-virtual-clothing-try-on-startup-zeekit/ (read
  12-10 23:53; rows 4.8)
- https://techcrunch.com/2018/11/26/banuba-raises-7m-to-supercharge-any-app-or-device-with-the-ability-to-really-see-you
  (read 12-10 23:39; rows 6.9)
- https://techcrunch.com/2025/05/15/doji-raises-14m-to-make-virtual-try-ons-fun-through-ai-avatars
  (read 12-10 23:52; rows 6.10)
- TechCrunch page on Zelig (Nov 2023), opened by the checker (its address is not in the fetch log
  under that name) (read 12-11 00:22; rows 6.10)
- https://insideretail.asia/2021/07/20/snap-bets-on-ar-shopping-in-latest-acquisition/ (read 12-10
  23:49; rows 4.2)
- https://www.retailgazette.co.uk/blog/2025/04/zalando-acquires-deepar (read 12-10 23:44; rows 6.9)
- https://news.mtn.co.kr/news-detail/2022110709322675930 (read 12-10 23:53; rows 5.13)
- https://www.verifiedmarketreports.com/product/virtual-glasses-try-on-market/ (used only as a
  warning) (read 12-11 00:01; rows 11.13)

**Posts (POST)**

- https://apps.apple.com/us/app/zenni-try-on-buy-glasses/id1524212453?see-all=reviews (read 12-10
  23:40; rows 2.1, 2.8, 2.26)
- https://apps.shopify.com/magic-mirror-fashion-optics-jewelry/reviews?ratings%5B%5D=1 (read 12-10
  23:41; rows 4.12)

**Our own evidence (SEEN, MEASURED)**: the owner's screenshots in
`evidence/screenshots/2026-12-10/` (kept on the owner's machine only: they show a real face);
the hands-on screenshots in `results/rig/survey/`,
`results/rig/platforms/` and `results/rig/snap/`; the measurements in `results/rig/measure/`;
the write-ups `docs/research/r5-hands-on-every-product.md`, `docs/research/r6-measurements.md`,
`docs/research/r7-snapchat-and-big-platforms.md`; the checks `docs/05-CLAIM-CHECK.md` and
`docs/06-HANDS-ON-CHECK.md`.

FINISHED 08:15; section 7 merged by the lead by 08:21; checker corrections applied from 08:13
to 08:38; the checker's last pass ended 08:38:30 (see `docs/08-REPORT-CHECK.md`: 0 wrong,
0 unsupported; 69 of 69 corrections present; what it did not check is listed there).

