# Research part 2: cross-category platforms, Indian companies, retailers' own try-on

Started 2026-12-10, 23:38, by research agent 2 of 3. This file grows company by company.
The owner can open it at any time; the table below is kept current.

Labels (same as `docs/03`): COMPANY (its own page), PRESS, BLOG (vendor comparisons and
list articles: weak), POST (X, LinkedIn, Quora, Reddit, review sites), JUDGEMENT (my
reading), NOT VERIFIED. A vendor's page about a rival is BLOG.

Page copies are in `work/pages/<site>/`, every name starting `r2-`. Each request is in
`logs/fetch-log.csv`. Demos were NOT tested with a camera here: the lead researcher tests
every demo on one setup.

## Table of all companies

"Live" = the frame follows the face on live camera video. "Photo" = one still picture.

| # | Company | Kind | Live or photo | Platforms | Demo URL | Price public? | Status of my check |
|---|---|---|---|---|---|---|---|
| 1.1 | Perfect Corp (YouCam), Taiwan | cross-category platform | both | web, app SDK, kiosk, WeChat | perfectcorp.com/business/showcase/eye-wear (not opened: site blocked from this PC) | Shopify only (379 / 569 dollars a month) | own site not readable; press releases and filings read |
| 1.2 | Banuba (TINT), Dubai/Cyprus | developer kit + no-code widget | both | web, Shopify, iOS, Android, more | https://demo.tintvto.com | yes (99 to 799 dollars a month by sessions) | done |
| 1.3 | DeepAR / ShopAR, London (Zalando) | developer kit + 3D platform | live | web, iOS, Android, macOS | shopar.ai glasses link (see 1.3) | SDK by monthly users; ShopAR no | done |
| 1.4 | Visage Technologies | developer kit | not checked | not checked | not checked | not checked | own site blocked from this PC |
| 1.5 | Snap (Camera Kit, Lens Studio template), USA | developer kit | live | Snapchat, iOS, Android, web | none found | not found | done; closed its retail try-on unit 2023 |
| 1.6 | Kivisense, France/China | cross-category platform | live (claimed) | web, mirror | none found (form only) | no | done |
| 1.7 | Zakeke | customiser with try-on add-on | live | phone browser | not found | yes (40 to 230 dollars a month) | help centre read |
| 1.8 | Threekit, USA | no longer sells try-on | - | - | - | - | done |
| 1.9 | Vertebrae, USA | bought by Snap 2021 | - | - | - | - | done |
| 1.10 | metadome.ai | not checked | not checked | Shopify app withdrawn | not checked | not checked | own site blocked; G2 refused |
| 1.11 | ModiFace (L'Oreal) | beauty; no glasses found | - | - | - | - | site blocked from this PC |
| 2.1 | Camweara (Modaka), Bengaluru | cross-category platform | both | web (Shopify, WooCommerce, Magento) | https://camweara.com/camweara-demos/ | yes (990 / 2,400 dollars a year) | done |
| 2.2 | GlamAR (Fynd, Reliance), India | cross-category platform | both | web, iOS, Android, tablet, mirror | https://www.glamar.io/demo-store/eyewear | no (quotation) | done |
| 2.3 | mirrAR, Bengaluru | cross-category (jewellery first) | live + static | web, app, store | form only | no | done |
| 2.4 | KiXR, Bengaluru | started eyewear; now cross-category | live | web, iOS, Android | https://www.kiksarvr.com/eyewearVTO/index.html | no | done (clients not named) |
| 2.5 | SpikeSecure, Cartoon Mango | agencies (build to order) | - | - | - | yes (in `docs/02`) | owner's check, not repeated |
| 3.1 | Warby Parker | retailer's own (in-house) | live | web, iOS, Android | product page "Try on virtually" | - | site refused; press read |
| 3.2 | Zenni | retailer, uses Fittingbox | live or photo | web | product page "Try On" | - | done (CODE) |
| 3.3 | Lenskart | retailer's own, on Google MediaPipe | web: photo; app: conflict | web, app | product page | - | done; app not opened |
| 3.4 | EssilorLuxottica brands | group's own "Virtual Mirror" | live | web, iPad in store | Clearly product page "Try them on" | - | Clearly, Glasses.com done; Ray-Ban blocked |
| 3.5 | Specsavers | retailer, uses Fittingbox | live | web, 11 countries | - | - | site refused; Fittingbox case read |
| 3.6 | SmartBuyGlasses | retailer, uses Fittingbox | live | web, 30+ countries | - | - | site refused; Fittingbox case read |
| 3.7 | GlassesUSA | retailer, builder not shown | live | web, iPhone app | product tile "Live Try On" | - | done |
| 3.8 | Vision Express India | retailer, uses GlamAR | live | web | product page | - | done (CODE) |
| 3.9 | EyeBuyDirect | retailer, builder not shown | live, video or photo | web | https://www.eyebuydirect.com/virtual-try-on | - | partly (second page refused) |
| 3.10 | Mister Spex | retailer, uses Fittingbox (was Ditto) | live | web | menu "Virtuelle Anprobe" | - | done (CODE) |
| 3.11 | Ace & Tate | Luna per a search; not verified | - | - | - | - | site blocked |
| 3.12 | Zoff | retailer, uses Auglio | live | web | "VIRTUAL FITTING" | - | done (CODE) |
| 3.13 | JINS | - | - | - | - | - | site blocked |
| 3.14 | Owndays | Lenskart's script | as Lenskart | web | product page | - | done (CODE) |
| 3.15 | Titan Eye+ | not found | - | - | - | - | site blocked; Product Hunt refused |
| 3.17 | Amazon | marketplace's own engine; free to sellers | live | iOS and Android app only | amazon.co.uk/virtualtryon (list) | free to sellers | done |

## Part 1. Cross-category platforms and developer kits

### 1.1 Perfect Corp (YouCam), Taiwan

Read 2026-12-10, 23:38 to 23:42.

**Could not read its own site.** Every page on perfectcorp.com and ir.perfectcorp.com
failed from this PC with an SSL error ("WRONG_VERSION_NUMBER"), by the script, by Chrome
headless, and by WebFetch. Business Wire refused (HTTP 403), Barchart gave a bot check,
Retail Dive refused (403). So the facts below come from Perfect Corp's own press releases
as reprinted on financialcontent.com and finviz.com (the company's words, so labelled
COMPANY, read through a reprint), and from its Shopify listing.

- Owner and money:
  - COMPANY (Shopify listing, `work/pages/apps.shopify.com/r2-shopify-youcam.txt`): address
    New Taipei, Taiwan. Founded: not read on its own page.
  - COMPANY (results release for April to June 2026, finviz reprint,
    `work/pages/finviz.com/r2-finviz-perfectcorp-q2-2026.txt`): revenue "$16.3 million for
    the three months ended June 30, 2026, remaining stable"; six months $34.3 million (+5.9%);
    net income $1.3 million in the quarter. Two signs of strain: "Key Customers" (brands
    paying over $50,000 a year) fell to **113 from 139** a year before, "primarily due to
    customer downgrades in service subscription spending"; app subscribers fell to 820,000
    from 960,000, "attributable to the increased competition".
  - COMPANY (release of 10 July 2026, financialcontent reprint,
    `r2-perfectcorp-going-private-2026.txt`): agreed to be taken private by ProjectNY, a
    company controlled by founder and CEO Alice H. Chang, at "US$2.00 in cash per share";
    expected to close "during the last quarter of 2026"; then delisted from the New York
    Stock Exchange. Paid from the company's own cash. Not checked: whether it has closed.
- Kind: cross-category platform (makeup, hair, skin, jewellery, watches, glasses). Its
  revenue and its subscribers are mostly the consumer YouCam apps (release above).
- What it does for glasses (COMPANY, release of 20 October 2026,
  `r2-perfectcorp-glasses-removal-2026.txt`):
  - live try-on "on both mobile and desktop browsers"; also apps (YouCam SDK), "in-store
    kiosks, and WeChat Mini Programs"; also works on uploaded photos;
  - 3D from photos: "only 3 product photos (front, left temple, and right temple) ... with
    no 3D modeling or scanning";
  - pupil distance: "measures the distance between the shopper's pupils in about 2 seconds
    after the camera turns on and suggests the right frame size, with no ruler needed";
  - removes the shopper's own glasses with generative AI "in real time", replacing an
    older mask-and-blur method that, in its own words, "often leaves a faint outline of the
    old frame, smudged skin, or a distorted eye area, and it struggles with thick frames,
    tinted lenses, and lens glare";
  - **documented limit:** "Shoppers can turn their heads up to 60 degrees side to side and
    45 degrees up and down".
  - COMPANY (release of 2 October 2025, `r2-perfectcorp-13000-skus-2025.txt`): a library
    of "over 13,000 pre-digitized glasses" a brand can pick from. (Fittingbox claims
    195,000+; see `docs/03`.)
- Demo: named in its release as https://www.perfectcorp.com/business/showcase/eye-wear .
  Not opened: the site does not load from this PC.
- Price (COMPANY, Shopify listing "YouCam Virtual Try-On", read 23:41): Essential plan
  about Rs 35,050 a month (about 379 dollars) for "100 SKUs", Premium about Rs 52,621 a
  month (about 569 dollars) for "300 SKUs"; 14-day trial. Enterprise: not public.
- Named glasses client: Tom Ford Fashion (COMPANY, release of 2 December 2025,
  `r2-perfectcorp-tomford-2025.txt`): sunglasses "in real time using any standard web
  browser", with "precise PD (pupillary distance) calculation". Its "network of over 800
  global brand partners" is for all categories, not glasses.
- What users say: Shopify listing shows 2 reviews; one (2020) praises it for makeup; one
  (July 2025) says "There is no free plan". Too few to judge. POST and X/LinkedIn not read.
- Advantages: 3 photos per frame and a ready library (COMPANY); glasses removal by
  generative AI (COMPANY); runs in browser, app, kiosk and WeChat (COMPANY).
- Disadvantages: Shopify price per 100 SKUs is high for a small shop (COMPANY, the listing);
  head-turn limit of 60 degrees side and 45 up and down (COMPANY); key business customers
  falling (COMPANY, results); company going private, so its future plans are not public
  (COMPANY).
- JUDGEMENT, what to learn: the glasses-removal problem is real enough that a listed
  company named the old method's faults in public: thick frames, tinted lenses, glare.
  A better product must let glasses-wearers keep their glasses on. Also: head-turn limits
  are published numbers here; we should publish ours and beat them.

### 1.2 Banuba, Dubai and Cyprus (team from Belarus)

Read 2026-12-10, 23:38 to 23:40.

- Owner and money:
  - COMPANY (`work/pages/www.banuba.com/r2-banuba-company.txt`): "Founded in 2016";
    "Banuba FZCO (Dubai, UAE) and Banuba (Cyprus) Limited (Larnaca, Cyprus). 70+ employees,
    31 patent applications"; CEO Dmitry Ogievich.
  - PRESS (TechCrunch, 26 November 2018, `work/pages/techcrunch.com/r2-techcrunch-banuba-2018.txt`):
    "a further $7 million in funding ... This move will take its total funding to $12
    million"; founding investor Viktor Prokopenya. No later round found by me (one search).
- Kind: developer kit (Face AR SDK) plus a no-code try-on widget called TINT for many
  categories (makeup, skin, glasses, contact lenses, hair, hats, jewellery).
- What it does for glasses (COMPANY, glasses page, `r2-banuba-glasses-vto.txt`, and its
  guide, `r2-banuba-how-to-build-glasses.txt`):
  - "real-time 3D augmented reality ... rather than overlaying frames on a still photo";
    also photo mode; web widget, Shopify app, and native SDK for Android, iOS, Flutter,
    React Native, Windows, Mac, Unity.
  - 3D from photos: "three photographs (left, body, right) plus brand, SKU, and a catalog
    image ... No 3D modeling step"; "New collections go live in under 48 hours"; "22,000+
    digitized products" (all categories, not only glasses).
  - pupil distance "from the camera alone, with no ruler, reference card"; detects and
    removes the shopper's own glasses; lens segmentation; frame colour detection.
  - face mesh of "3,308-vertex"; a setting stops the shopper "in a scene too dark to track".
- Its own speed numbers (COMPANY, technical specification,
  `work/pages/docs.banuba.com/r2-banuba-tech-spec.txt`): face tracking 25 frames a second
  on low-end Android, 30 on high-end Android and iOS; head angle to 80 degrees; distance to
  170 cm (Android) and 230 cm (iOS). Its own warning: "Lab figures, so re-measure on your
  device mix." No delay (latency) number published.
- Documented limits (COMPANY, guide): web needs HTTPS and "WebGL 2.0 or higher"; supports
  "the last two major Safari and iOS versions plus the last five versions of Chrome, Opera,
  Edge, and Samsung Internet"; a wrong SKU format on Shopify "is the most common reason a
  try-on button never appears"; the theme preview does not show the camera. TINT's own docs
  site (tintvto.com/docs) disallows reading in its robots.txt, so not read.
- Free demo: https://demo.tintvto.com (called "Banuba glasses try-on demo" on its page).
  Free trial: 7 days. Needs a camera; sign-up not known until tested.
- Price (COMPANY, glasses page): 99 dollars a month for 1,000 try-ons, 299 for 3,500, 799
  for 15,000, enterprise custom; Shopify app 249 to 1,299 dollars a month. Priced by
  try-on sessions, not by number of frames.
- Named glasses clients: none named on the glasses page ("Hundreds of Leading Brands").
  Its strongest case study is makeup (Océane, Brazil), which its own guide says "is a makeup
  deployment rather than an eyewear one".
- What users say (POST, Shopify listing, `r2-shopify-banuba-tint.txt`): 4.0 from 5
  reviews, 20% one-star; reviewers praise support, one says it had "problems with it
  working" before support helped. Launched on Shopify 3 April 2025.
- About rivals (BLOG, its own guide): says Fittingbox's "one native SDK is iOS-only
  (FBxSDK, requiring iOS 17+ and Xcode 26+), and pricing is contact-sales".
- Advantages: published prices; published frame rates and angles; self-service 3-photo
  upload (all COMPANY).
- Disadvantages: no glasses client named; frame rates are lab numbers; no frame catalogue
  of its own, so a seller of other brands must photograph every frame (its own guide says
  then "Fittingbox is the better call").
- JUDGEMENT, what to learn: pricing by try-on session, published openly, is a clear
  difference from Fittingbox's "contact sales". Publishing frame rate per device class is
  the honest way to make a speed claim; we should publish delay (latency), which nobody
  here does.

  Banuba's own "Known Issues" page (COMPANY, read 23:43,
  `work/pages/docs.banuba.com/r2-banuba-known-issues.txt`) admits three web faults: in
  Safari from 15.3 the video "freezes" when the tab is hidden, "no known workaround"; a page
  "consumes too much memory" and can crash if the player is not destroyed; "Effect
  animations are delayed in Safari", a known Safari bug with a work-around.

### 1.3 DeepAR (and its ShopAR), London; owned by Zalando since April 2025

Read 2026-12-10, 23:42 to 23:44.

- Owner and money:
  - COMPANY (about page, `work/pages/www.deepar.ai/r2-deepar-about.txt`): "2018 DeepAR
    launched"; teams in "London, Zagreb, Porto and Barcelona"; claims "100 million Monthly
    users" (of all its apps, all effects). Legal name in its footer: "I Love Ice Cream Ltd."
  - PRESS (Retail Gazette, 7 April 2025,
    `work/pages/www.retailgazette.co.uk/r2-retailgazette-zalando-deepar.txt`): "Zalando has
    acquired augmented reality specialist DeepAR"; it "will remain an independent company";
    Zalando wants it for "producing 3D assets at scale". Price not given.
  - Funding before that: not found by me on any page I could open (a database site gives a
    small 2019 seed round; NOT VERIFIED).
- Kind: developer kit (DeepAR SDK) plus a no-code product platform (ShopAR) for 3D
  viewers, try-on, product videos and photos. Glasses are one category beside shoes,
  watches and makeup.
- What it does for glasses (COMPANY, `r2-deepar-vto.txt`, `r2-deepar-glasses.txt`): "AR
  Glasses try-on which works for both shades and prescription glasses"; web, iOS, Android,
  macOS. 3D models: "Pick from our massive AR model library, or our in-house team of
  designers can rapidly create high quality bespoke assets" (made by its staff; price and
  time not public). Pupil distance: not mentioned on the pages I read.
- **Published numbers for its glasses try-on** (COMPANY, performance page, read 23:43,
  `work/pages/docs.deepar.ai/r2-deepar-performance.txt`), all in a web browser:
  iPhone 13 Pro Safari 60 frames a second (capped), Galaxy S23 Chrome 60 (capped), Pixel 8
  Chrome 30, Galaxy S21+ Chrome 30, MacBook Pro Safari 60 (capped). "Max angle" 60 degrees
  on every device; "Max distance" 150 to 160 cm. It says the values are "for reference only".
  No delay (latency) figure.
- Documented limits (COMPANY, `r2-deepar-sysreq.txt`): iOS 12.4+, Android 6.0+; web Chrome
  66+, Firefox 60+, Safari 11.1+, Edge 42+. A search result quotes its browser page on a
  Safari 17 bug making private browsing slow, fixed in its web SDK 5.5.0; that page was not
  opened by me.
- Free demo: its glasses page links to a demo at
  https://www.shopar.ai/collection/glasses?product=64ef6a1267b04264b123ff80&mode=ar (and
  "Prada Glasses Ad" and "Ralph Lauren Sunglasses" demos; these names are demos on its page,
  not proven clients). Needs a camera; no sign-up seen in the link.
- Price (COMPANY, `work/pages/developer.deepar.ai/r2-deepar-pricing.txt`, rendered): free
  "up to 10 MAU" (monthly active users); paid tiers by monthly users up to 100,000+; the
  dollar amounts are in a slider and did not show as text. ShopAR price: not public.
- Named clients: Zalando and Graff (jewellery) quoted on shopar.ai (COMPANY,
  `work/pages/www.shopar.ai/r2-shopar-home.txt`). No glasses client named on its own pages.
- JUDGEMENT on care: its live glasses page still carries placeholder text, "Lorem ipsum
  dolor sit amet" under a "sneaker templates" heading (COMPANY, `r2-deepar-glasses.txt`).
  Glasses look like a side line next to its 3D-asset business.
- Advantages: publishes frame rate, angle and distance for glasses on named phones (COMPANY);
  web, iOS, Android; free tier for developers.
- Disadvantages: 60-degree head-turn limit (COMPANY); 3D models made by hand by its team
  (COMPANY); no pupil distance found; now part of a fashion retailer, so eyewear is unlikely
  to be its focus (JUDGEMENT).
- JUDGEMENT, what to learn: DeepAR and Perfect Corp both stop at about 60 degrees of head
  turn; Banuba says 80. A side view at 90 degrees, with the arm behind the ear, is where
  Fittingbox looked best in the owner's test (`docs/02` section 4.2). That is a measurable
  target.

### 1.4 Visage Technologies (developer kit; country not verified)

Read attempt 2026-12-10, 23:45. **Its own site could not be read from this PC.** Every
request to visagetechnologies.com fails at the start of the secure connection (curl:
"SEC_E_INVALID_TOKEN"; Python and WebFetch: "WRONG_VERSION_NUMBER"). The same happens with
perfectcorp.com and fashionunited.uk. JUDGEMENT: something on this PC's network path (a
filter or security program) answers those sites in place of the real server; it is not the
site refusing. I did not change any setting.

- What a search listed (search titles only, so NOT VERIFIED): an eyewear page
  ("visagetechnologies.com/application-fields/virtual-eyewear") and case studies titled
  "Cosium: Virtual eyewear try-on", "Acep TryLive: Virtual glasses try-on for web and
  retail" and "VirTry: A virtual fitting room for glasses and headphones". If true, Visage
  is the face-tracking engine under two of the eyewear names in `docs/03` (Acep TryLive,
  VirTry). That is worth checking from another network.
- Everything else (kind, price, demo, limits): not checked.

### 1.5 Snap (Camera Kit and the Lens Studio "Eyewear Try-On" template), USA

Read 2026-12-10, 23:45 to 23:46. Snap is a large listed company; funding is not the point
here.

- Kind: developer kit. A brand or agency builds the try-on in Lens Studio; it runs inside
  Snapchat, or inside the brand's own app or website through Camera Kit (iOS, Android, web).
- What the template does (COMPANY, developer page,
  `work/pages/developers.snap.com/r2-snap-eyewear-tryon.txt`):
  - live; "Camera Kit Web: fully supported", "Camera Kit Mobile: fully supported";
  - light: "Light Estimation: The Dynamic Environment map generates an environment map in
    real time from some input—usually the Device Camera Input", so the frame takes light
    from the room;
  - "Mask head sides: Adds a 3D mask that will improve the occlusion of the glasses
    especially with hair and ears"; "Hand Occluder" hides the frame behind the hand;
  - glasses removal: "currently will target regular glasses (not shaded)";
  - 3D models: the developer imports a 3D model and must "Adjust your new model transform
    so it is positioned and scaled correctly" by hand. No photo-to-3D service.
  - **true size is limited:** "Usually, in Try-On mode, glasses automatically resize to
    match the user's face." True size (1 unit = 1 cm) "is only supported on iPhones with
    Face ID ... It is not available on iPads ... or on Android devices." So on Android and
    on the web the frame is stretched to fit the face, and the shopper cannot judge size.
  - Pupil distance: not on this page.
- **Snap closed its try-on business for retailers.** COMPANY (Snap newsroom, CEO's note of
  27 September 2023, `work/pages/newsroom.snap.com/r2-snap-ares-review.txt`): "We have made
  the difficult decision to wind down our AR Enterprise business." Its reasons, in its own
  words: "we needed to invest incrementally to support web-based augmented reality which is
  both technically complex and less-engaging for our customers"; "the advent of generative
  AI has made it easier for companies of all sizes to create try-on experiences for their
  customers and made it harder for us to differentiate our offering"; and its own business
  performance. "approximately 170 team members will no longer work at Snap." Camera Kit
  stays.
- Free demo: none for glasses found by me on Snap's pages; the template is a sample project
  inside Lens Studio (free download, needs a developer to build).
- Price: Camera Kit price not on its home page (`r2-snap-camerakit-home.txt`); not found by
  me.
- Advantages: room-light estimation, hair and hand occlusion, glasses removal, all built in
  (COMPANY).
- Disadvantages: no true size outside iPhones with Face ID; removal does not handle tinted
  glasses; 3D models placed by hand; no try-on business for retailers since 2023 (COMPANY).
- JUDGEMENT, what to learn: (1) Snap, with Snapchat's tracking, found web AR "technically
  complex" and gave up selling it to retailers: the web is the hard part and the part that
  matters to sellers. (2) Its stated reason, that generative AI makes try-on easy to copy,
  is a warning: a better product must beat on things that are hard to copy (true size on
  any phone, speed on low-end phones, a frame catalogue), not on looks alone.

### 1.6 Kivisense, France and China

Read 2026-12-10, 23:46 to 23:47.

- Owner: COMPANY (`work/pages/tryon.kivisense.com/r2-kivisense-tryon.txt`): "Copyright ©
  2026 Kivisense SAS"; "Offices: Paris | Chengdu | Beijing | Shanghai". Its Chinese site
  (`work/pages/www.kivisense.com/r2-kivisense-home.txt`) sells a WebAR builder called
  Kivicube. Founded and funding: not found by me.
- Kind: cross-category platform (clothes, shoes, bags, watches, jewellery, glasses). Shoes
  and clothes lead its pages; its Shopify app is for shoes only ("Kivisense Virtual Try On
  Shoes", seen in search results).
- Glasses (COMPANY, `r2-kivisense-eyewear.txt`): "Hyper-realistic 3D models and AI-driven
  AR create lifelike glasses visuals in real time"; "measuring pupil distance and analyzing
  face shapes"; "lens reflections"; also an in-store "AR magic mirror". How frames become 3D,
  speed, accuracy: no numbers.
- Its general claims (COMPANY, home): "Zero-Lag Interactive Performance", "1,000,000,000+
  AR SCANNINGS". No measurement given for either.
- Price (COMPANY, FAQ): "subscription plans based on the credits consumed"; figures not
  public; its /pricing/ page gave 404.
- Clients for glasses: none proven. Its case study "Gucci Virtual Eyewear Try-on – Can't
  Believe This ROI" (`r2-kivisense-gucci-blog.txt`) describes Gucci's try-on but does not
  say Kivisense built it. JUDGEMENT: a blog about someone else's product, framed like a case
  study.
- Demo: no glasses demo link found on its pages ("Request A Demo" form only).
- JUDGEMENT, what to learn: "Zero-lag" is claimed with no number. Our speed claims must be
  numbers with the method, or they read the same as this.

### 1.7 Zakeke (product customiser with a try-on add-on)

Read 2026-12-10, 23:48. Its help centre was read; its main site was not opened (country
and funding not checked).

- Kind: cross-category platform. Its main product is a 2D/3D product customiser for
  shops; try-on is an add-on for "Eyewear, Headwear, Footwear and Jewelry" (COMPANY, help
  article updated 17 November 2026, `work/pages/zakeke.zendesk.com/r2-zakeke-help-vto.txt`).
- Glasses: phone only: "try a product on their body via their own mobile phones" (the
  shopper on a computer is sent to the phone). Pupil distance: "AI-powered tool". 3D: the
  shop uploads its own 3D model, or picks one "from the Asset library, if available".
- **Documented limits** (COMPANY, `r2-zakeke-help-vto-3d.txt`):
  - the shop must scale each model to "real dimensions" against a reference head, and then
    "fine tune" each frame by hand on its own face with arrows and +/- buttons;
  - **"Temple mode for Eyewear ... Selecting the "Hidden" mode allows you to hide the final
    part of the glasses temples arms ... This ensures a consistent appearance and prevents
    any possible issues with temples being incorrectly positioned behind the ears on
    different head shapes."** That is a vendor admitting that arms behind the ears go wrong
    on some heads, and offering to hide them.
- Price (COMPANY, help article): add-on by products and views a month: 5 products and 500
  views 40 dollars; 10 and 1,500, 90 dollars; 50 and 2,500, 120 dollars; 100 and 5,000,
  230 dollars; more by contact.
- Demo, clients for glasses, speed claims: not found on the pages read.
- JUDGEMENT, what to learn: the arm at the ear is a known weak point across vendors (also
  Warby Parker's arm drawn over the hair in the owner's test, `docs/02` 4.1). A product that
  gets the arm right on every head shape, without hand tuning per frame, removes work the
  shop now does by hand.

### 1.8 Threekit (USA): no longer sells try-on

Read 2026-12-10, 23:48 to 23:49.

- COMPANY (`work/pages/www.threekit.com/r2-threekit-home.txt`): its home page and its old
  "immersive-shopping-suite" address both now show "AI-Native CPQ for Manufacturers"
  (software to configure and quote products). No "try-on", "glasses" or "AR" words found on
  either page.
- JUDGEMENT: Threekit appears in vendors' lists of try-on rivals, but its own site has
  moved away from it. A list article that names it is out of date.

### 1.9 Vertebrae (USA): bought by Snap in 2021

Read 2026-12-10, 23:49.

- PRESS (Inside Retail Asia, 20 July 2021,
  `work/pages/insideretail.asia/r2-insideretail-snap-vertebrae.txt`): "Snap Inc has bought
  up Vertebrae, a tech business that helps brands create 3D models of their products".
  Snap's retail try-on unit was closed in September 2023 (see 1.5). A search result says
  Vertebrae powered try-on for MOSCOT eyewear; that page (Retail TouchPoints) refused the
  script (HTTP 403, bot check), so NOT VERIFIED.
- JUDGEMENT: no longer a separate company; not a live competitor.

### 1.10 metadome.ai (formerly Adloid, per a CB Insights address seen in search)

Read attempt 2026-12-10, 23:49.

- Its own site could not be read from this PC (same failed secure connection as 1.4).
- COMPANY (Shopify, `work/pages/apps.shopify.com/r2-shopify-metadome.txt`): "Metadome
  Virtual Try-On ... This app is not currently available on the Shopify App Store."
- G2 reviews page refused the script (HTTP 403). A search summary quoted a G2 reviewer that
  it "does not work quite well in real life" and is weak on low-end devices: NOT VERIFIED.
- Country, glasses features, price: not checked.

### 1.11 ModiFace (L'Oréal)

Read attempt 2026-12-10, 23:50. modiface.com and loreal.com both fail from this PC (same
secure-connection failure). One search found only makeup, hair and skin try-on, and no
glasses try-on: not found by me. JUDGEMENT: probably not a glasses competitor; not proven.

### 1.12 Other names found while searching (not checked; for the eyewear-specialist list)

Shopify App Store search results (titles only, NOT VERIFIED): "Virtual Try Glasses"
(VirtualTry), "GlassFace Try-On" (Lingquay), "LessLens: Glasses Try-On", "Stillsweb
Eyewear VirtualTryOn", "TryOnMe Glasses by AI", "TouchTry Eye Fit", "Jeeliz Live Virtual
Try-On", "GlassOn", and "Auglio Eyewear Virtual Try-On". These are eyewear-only Shopify
apps; they belong to the eyewear-specialist part of the study.

## Part 2. Indian companies

### 2.1 Camweara (Modaka Technologies Pvt. Ltd.), Bengaluru, India

Read 2026-12-10, 23:47 to 23:48. Not in the earlier list of Indian names in `docs/02`
section 8; found under "cross-category platforms" in `docs/03`. It is Indian.

- Owner: COMPANY (Shopify listing, `work/pages/apps.shopify.com/r2-shopify-camweara-lowest.txt`):
  address "Jayanagara 9th Block, Bengaluru, KA, 560041, IN"; site footer "© 2026 Modaka
  Technologies Pvt. Ltd."; phone "+91" and a US number. COMPANY (about page): "Founded in
  2017". Claims "200+ brands across 20+ countries" (all categories). Funding: not found by
  me (one look at its pages only).
- Kind: cross-category platform (jewellery first, then eyewear, watches, clothes, shoes).
- Glasses (COMPANY, `work/pages/camweara.com/r2-camweara-eyewear.txt`): "Real-time
  virtual try on", "Automatic PD measurement", "2 Images to 3D Try On": "Upload front &
  side images or GLB files"; "Specs AI to convert eyewear images to 3D models instantly"
  (Shopify listing). Web only: "100% browser-native (WebAR) ... Safari, Chrome, or any
  mobile browser on iOS, Android, and Desktop"; Shopify, WooCommerce, Magento, custom sites.
  Claims setup "less than 60 minutes". The pricing page says "Video & Photo modes".
- Its own statement of the buyer's pain (COMPANY, eyewear page): "Too Many Returns",
  "PD Confusion: Inaccurate pupillary distance values may lead to prescription errors",
  "Slow Product Launches: Creating 3D models manually for every frame delays your
  go-to-market speed."
- Price (COMPANY, `r2-camweara-pricing.txt`): Starter "$990/ Year" for 300 products;
  Growth "$2400/ Year" for 3,000 products; Enterprise custom above 200,000 visits a month;
  "For eyewear, 2 USD/model will be charged" for making each 3D frame. Shopify: from about
  Rs 3,607 a month; Starter about Rs 8,323, Growth about Rs 18,496 a month.
- Named glasses clients (POST, its Shopify reviews): Square Eyes Vision (children's
  eyewear, New Zealand), Style-On Eyewear (United Kingdom). Both praise the support team.
- Reviews: 5.0 from 66 on Shopify, 97% five-star, no one- or two-star (read sorted by
  lowest rating). Listed on Shopify since 30 June 2021.
- Free demo: https://camweara.com/camweara-demos/ (section "Eyewear Try-On"); Shopify
  demo store linked from the listing. Needs a camera; sign-up not known until tested.
- Speed, accuracy, realism: no numbers published on the pages read.
- Advantages: the cheapest public price found so far for live glasses try-on with pupil
  distance (COMPANY); 2 dollars per frame to make the 3D model (COMPANY).
- Disadvantages: no published accuracy or speed; jewellery-first; glasses clients are
  small shops.
- JUDGEMENT, what to learn: an Indian company already sells live glasses try-on with
  pupil distance to shops abroad, at about 1,000 dollars a year. So the owner's point 3
  ("in India nobody has properly built live 3D try-on") needs care: someone in India has
  built and sells it; whether it is "proper" (Fittingbox-level) is not tested yet. Price
  alone will not win: the low end is already cheap.

### 2.2 GlamAR (Fynd; legal name Shopsense Retail Technologies), India; majority owned by Reliance

Read 2026-12-10, 23:50 to 23:53.

- Owner and money:
  - COMPANY (`work/pages/www.glamar.io/r2-glamar-eyewear.txt`): footer "© 2026 Shopsense
    Retail Technologies | #MadeInIndia".
  - PRESS (YourStory/PTI, 5 August 2019, `work/pages/yourstory.com/r2-yourstory-reliance-fynd.txt`):
    Reliance Industries agreed to buy into Shopsense Retail Technologies, "which runs
    Fynd, for up to Rs 295.25 crore", giving "87.6 percent of equity share capital".
    So GlamAR is part of Reliance's retail technology arm. Its own revenue: not found by me.
- Kind: cross-category platform (makeup, skin analysis, jewellery, watches, furniture,
  glasses, virtual stores).
- Glasses (COMPANY, eyewear page and SDK page `r2-glamar-eyewear-sdk.txt`): "real time
  using camera-based AR"; "through a live camera or their images"; platforms "Android, iOS,
  Web, In-store Tablet, In-store Mirror, Unity AR"; "PD measurement tools". Its own eyewear
  page hedges on pupil distance: "Some systems also allow PD (Pupillary Distance)
  measurement."
- How frames become 3D: GlamAR makes them as a service: "AR Try-On plans assume you
  already have AR-ready 3D models. Don't have 3D models yet? Explore 3D model creation
  pricing" (COMPANY, `r2-glamar-pricing-tryon.txt`). PRESS (Digital Terminal, 23 September
  2026, `work/pages/digitalterminal.in/r2-digitalterminal-glamar-visionexpress.txt`): for
  Vision Express it "converted more than 1,000 eyewear styles from existing 2D product
  assets into production-ready 3D models"; Fynd's own officer: "Converting more than a
  thousand Vision Express frames into production-ready 3D models within a quarter".
  **So about 1,000 frames took about three months.**
- Documented limit (COMPANY, SDK page FAQ): "lighting conditions, reflective surfaces, or
  cluttered spaces may degrade the SDK's tracking accuracy."
- Price (COMPANY): plans Starter, Growth, Scale with 10,000 / 50,000 / 1,00,000 views a
  month and 50 / 100 / 500 SKUs; prices by quotation only. 3D model making: by quotation,
  "based on product category ... and the number of SKUs".
- Named glasses clients:
  - Vision Express India (PRESS above; and the Vision Express site itself loads a script
    named "GlamAR Try on" on its product pages and has a "Virtual Try-On" menu item, read
    23:51, `work/pages/www.visionexpress.in/r2-visionexpress-in-home.html`). Usage: "around
    3,900+ virtual try-on interactions" since going live; "top 11 frames account for close
    to 34% of all try-on activity".
  - Low Cost Glasses, United Kingdom, online only (COMPANY, Fynd customer story,
    `work/pages/www.fynd.com/r2-fynd-story-lowcostglasses.txt`): "monthly orders increase
    from 350 to over 500+". The company's figure; no method given.
- Free demo: "Eyewear Demo Store" at https://www.glamar.io/demo-store/eyewear (linked from
  its eyewear page). Needs a camera.
- Its own claims: "94% average increase in conversion", "40% average decrease in returns"
  (COMPANY, no method or source given).
- Advantages: owned by a large retail group; makes the 3D catalogue for the buyer;
  web, apps and in-store (COMPANY).
- Disadvantages: prices hidden; 3D catalogue slow (about 1,000 frames a quarter, PRESS);
  pupil distance hedged on its own page; low usage at its flagship eyewear client (3,900
  try-ons, PRESS).
- JUDGEMENT, what to learn: the bottleneck the Fynd officer names himself is "building the
  3D catalogue", not the live tracking. A product that turns a frame into a good 3D model in
  minutes, not weeks, attacks the slowest step.

### 2.3 mirrAR (StyleDotMe), Bengaluru, India (earlier Delhi), US office in New Jersey

Read 2026-12-10, 23:51 to 23:52.

- Owner and money:
  - COMPANY (`work/pages/www.mirrar.com/r2-mirrar-about.txt`): "Launched in Delhi,
    Styledotme ... Pivoted to mirrAR in 2018, an AR platform ... for jewellery retailers";
    "Our HQ moved to BLR"; "Today we work with 50+ enterprise clients"; footer "© StyleDotMe
    2023", address Edison NJ.
  - PRESS (Inc42, 6 November 2023, `work/pages/inc42.com/r2-inc42-mirrar-funding.txt`):
    "secured INR 13 Cr ($1.75 Mn) ... in a strategic funding round led by a New York-based
    IT company, Diaspark Inc."; "With an eye on an ARR of $1.5 Mn"; clients named are
    jewellers (Tanishq, Titan, Kalyan Jewellers, Senco).
- Kind: cross-category platform, jewellery first.
- Glasses (COMPANY, `r2-mirrar-glasses.txt`): "AI 3D Try-On For Glasses", "real-time AI-
  powered face scanning", "both static and 3D views", face-shape frame suggestions, a lead
  form inside the try-on. Its accuracy claim: "true-to-scale and highly accurate eyewear
  fitting experience", no number. Pupil distance: not on this page (a search summary says
  another mirrAR page mentions it: NOT VERIFIED).
- Set-up time (COMPANY): "about 15 working days for us to complete testing & taking the
  integration live". Requirements: "A modern web browser (Chrome, Safari, Edge, Firefox)",
  HTTPS.
- Price: not public. Named glasses clients: none on the glasses page. Demo: "Try Demo"
  buttons lead to a request form (`#request-demo-form`), not a live demo.
- JUDGEMENT, what to learn: small (target ARR 1.5 million dollars across all categories,
  PRESS); glasses are a side line to jewellery. Not a strong glasses competitor.

### 2.4 KiXR (KiKsAR Technologies Pvt. Ltd.), Bengaluru, India

Read 2026-12-10, 23:51 to 23:52. **The most glasses-focused Indian company found so far.**

- Owner: COMPANY (`work/pages/www.kiksarvr.com/r2-kixr-eyewear.txt`): "© Copyright 2024
  KiKsAR Technologies Private Limited", address Whitefield, Bangalore 560066. Funding: not
  found by me (one search).
- History (COMPANY, `r2-kixr-about.txt`): "Aug 2018 Founded"; "April 2019 Launches SaaS
  platform, with first offering as Virtual Try-On for Eyewear"; "June 2020 Acquires 15
  clients in Eyewear Virtual Try-on, market leadership in India"; "August 2021 ... Eyewear
  measurements – PD, Segment height, Pantoscopic tilt, Vertex Angle"; later jewellery,
  shoes, furniture, metaverse. Team "175+".
- Kind: started as an eyewear specialist; now a cross-category 3D and metaverse company.
- Glasses (COMPANY, eyewear page): "Our patented technology powered with fitment, PD and
  styling"; 3D from "two pictures"; web, mobile web, iOS and Android SDKs; "The only
  condition is your device should have a webcam or a front camera." "Pay only for the
  active SKUs."
- **Its own size claims (COMPANY):** "KiXR created 70,000+ 3D Virtual Eyewear Try-on
  models and delivered 50Mn+ VTO sessions in eyewear alone"; "50+ global installations,
  Market leader in India"; "14 countries". Its own funnel figure: "250% increase in user
  engagement, 18% chose to engage further with brand, 3% resulting in conversions". None
  of these names the clients.
- Privacy (COMPANY): "KiXR's never stores any user photographs".
- Free demo: https://www.kiksarvr.com/eyewearVTO/index.html (linked "Try Now" on its
  eyewear page; not opened). Price: not public.
- Named glasses clients: none named on the pages read. Who produced 50 million eyewear
  sessions is the open question.
- JUDGEMENT, what to learn: KiXR measures more than pupil distance (segment height,
  pantoscopic tilt, vertex), which an optician needs for lenses. If its 50-million claim is
  true, a large Indian eyewear seller is behind it; finding out which one is the next
  check. The owner's point 3 must now say: in India, KiXR and Camweara sell live glasses
  try-on; GlamAR runs one for Vision Express; none is shown yet to equal Fittingbox.

### 2.5 SpikeSecure (Coimbatore) and Cartoon Mango (Bengaluru): software agencies

Not re-read by me. `docs/02` section 8 already has the owner's check: both build
try-on to order (SpikeSecure Rs 4 to 10 lakh, 8 to 10 weeks; Cartoon Mango Rs 10 to 25
lakh for one category). Neither has a product. One search found no SpikeSecure eyewear
page (not found by me).

### 2.6 Other Indian names seen while searching (not checked)

- Webkul (Noida), a blog "AI Glasses Try-On with Real-Time PD Measurement" (search title
  only, NOT VERIFIED whether it is a product or an article).
- Lenskart's own technology page (lenskart.com/corporate/ourtech): see Part 3.



## Part 3. Retailers' own try-on, and who powers it

How "who built it" was found: where a retailer's own pages could be read, I searched the
page's code for the names of try-on vendors and libraries (Fittingbox, Ditto, Perfect Corp,
Banuba, GlamAR, MediaPipe and others). A vendor's name inside the retailer's own code is
strong evidence; it is labelled CODE below. CODE shows what the page loads, not who wrote
it.

### 3.1 Warby Parker (USA): built in-house

Read 2026-12-10, 23:53 to 23:54.

- warbyparker.com refused the script (robots.txt HTTP 403; the help page came back as an
  empty shell even in Chrome). Not tried again.
- PRESS (TechCrunch, 4 February 2019, `work/pages/techcrunch.com/r2-techcrunch-warbyparker-2019.txt`):
  "The tech was built on Apple's ARKit, and the feature is only available to users on the
  Warby Parker iOS app on an iPhone X or later." "Warby Parker ... attempted to implement a
  virtual try-on feature on its website, but pulled the feature shortly after it debuted."
  "The technology Warby Parker built uses a proprietary algorithm". Its e-commerce director:
  "getting fit right ... was a technical challenge that required a bunch of revisions."
- Today: live on the website too (SEEN by the owner, `docs/02` 4.1); its consent text says
  "2D measurement technology". Phone app on iPhone and Android (search summary of its help
  page; the page itself refused me).
- JUDGEMENT, what to learn: Warby Parker pulled its first web try-on, then started on
  iPhones with a depth camera only. A big, rich retailer found a phone-wide, browser-wide
  try-on hard. That is the gap: true fit on any camera, not only depth-camera iPhones.

### 3.2 Zenni Optical (USA): Fittingbox

Read 2026-12-10, 23:54.

- COMPANY (help page, `work/pages/www.zennioptical.com/r2-zenni-help-vto.txt`): live "in
  real time via your camera", or "Upload Photo"; phone or computer; "You can even keep your
  current glasses on". Pupil distance: enter it, or "hold a credit card-sized card against
  your forehead for reference". Its own caveats: "Keep in mind that the Virtual Try-On
  representation may vary. We recommend checking the frame measurements"; "While our 3D
  Virtual Try-On is excellent for finding your perfect style, we recommend checking the
  frame measurements for the most accurate fit." Tips: good light, plain background, "tuck
  your hair behind your ears". Browser: "We recommend using Mozilla Firefox or Google
  Chrome".
- CODE (same page's code): 182 product entries carry a "fittingBoxId"; the try-on window is
  "i18n.common.fittingBox.modal.title: Virtual Try-On"; lens tint pictures sit under a
  "fittingbox/" folder. So Zenni's web try-on runs on Fittingbox. (Fittingbox owns Ditto,
  the company Zenni's blog named earlier, `docs/03`.)
- JUDGEMENT, what to learn: even with Fittingbox, Zenni tells shoppers the size may not be
  right and to check measurements, and asks for a credit card on the forehead for pupil
  distance. True scale without a card is still not solved for the biggest US online seller.

### 3.3 Lenskart (India): website photo try-on built on Google MediaPipe; app listing says "upload your image"

Read 2026-12-10, 23:54 to 23:55.

- COMPANY (technology page, `work/pages/www.lenskart.com/r2-lenskart-ourtech.txt`): "Our
  virtual try-on uses AR to let you see how frames look on your face in real time".
- COMPANY (Google Play listing, read 23:55, `work/pages/play.google.com/r2-playstore-lenskart.txt`):
  "3D Try On - ... Click and upload your image from your mobile camera, try on the eyewear
  you like online". The listing's other text is old (it mentions work from home and "these
  trying times").
- SEEN (owner's test, `docs/02` 3.1): the website takes one still photo.
- **Conflict:** Lenskart's technology page says "real time"; its Play Store text and the
  owner's website test say a photo. The app itself was not opened by anyone here.
- CODE (the same Lenskart page's code): the web try-on loads
  "static.lenskart.com/media/desktop/web_tryon/lk_aronhome_4.js" and Google's open-source
  "@mediapipe/face_mesh@0.4" and "@mediapipe/selfie_segmentation" from a public code
  server (jsdelivr). It still uses the name "Ditto" for a saved face: "Create New Ditto",
  "My Dittos", and the instruction "Face a light source, align your face, take off your
  glasses, and tuck your ha[ir]". JUDGEMENT: Lenskart's web try-on is its own script
  ("lk_" names, its own server) on top of Google's free face-mesh library, keeping the
  "Ditto" word from its 2016 Ditto deal (`docs/02` 3.5). No Fittingbox code found on this
  page. Fittingbox's or Ditto's code in the app: not checked.
- What users say (POST, Play Store review, 8 December 2026, one of the top shown): ordering
  fails with "session is expired", and support's answer is "to change a device". Not about
  try-on, but about reliability.
- JUDGEMENT, what to learn: India's largest eyewear seller asks shoppers to take their
  glasses off and builds on a free Google library. Glasses removal and live tracking are
  what it lacks on the web.

### 3.4 EssilorLuxottica brands (Ray-Ban, Oakley, Sunglass Hut, Glasses.com, Clearly and others): the group's own "Virtual Mirror"

Read 2026-12-10, 23:55 to 23:58.

- ray-ban.com, sunglasshut.com and pretavoir.co.uk fail from this PC (same secure-
  connection failure as 1.4). So Ray-Ban's own page was not read.
- CODE (Clearly Canada, `work/pages/www.clearly.ca/r2-clearly-virtual-mirror.html`):
  "VM_SCRIPT_SRC":"https://vmmv.luxottica.com/v/5.6/index.umd.js",
  "VM_SERVER":"https://vmcore.luxottica.com"; also a frame advisor from
  "frameadvisor.luxottica.com". COMPANY (same page): "Virtual Mirror. Test out hundreds of
  different styles using your phone or webcam"; click "Try them on", allow camera, choose
  frame colour and lenses, take a photo.
- CODE (Glasses.com, `work/pages/www.glasses.com/r2-glassescom-us.html`): the same
  "vmmv.luxottica.com/v/5.6/index.umd.js".
- PRESS-like (Luxottica webinar page, 13 October 2020, `work/pages/www.bigmarker.com/r2-bigmarker-luxottica.txt`):
  in-store "Smart Shopper"; "The Virtual Try On with integrated camera is available on
  iPad"; shoppers can scan a QR code to try on by phone.
- JUDGEMENT: the world's largest eyewear group runs one try-on of its own make, hosted on
  its own domain, across its brands. Who wrote it (its staff or a vendor) is not shown.
  Ray-Ban using the same script: likely, NOT VERIFIED.

### 3.5 Specsavers (UK and 10 more countries): Fittingbox

Read 2026-12-10, 23:56.

- specsavers.co.uk gave a bot check (HTTP 403, "Just a moment..."). Not tried again.
- COMPANY of Fittingbox, with Specsavers' own director quoted (`work/pages/fittingbox.com/r2-fittingbox-case-specsavers.txt`,
  rendered): "Specsavers has implemented Fittingbox virtual try-on on all its online
  optical stores across 11 countries." Specsavers' Director of Strategic Development, in
  that interview:
  - why: "when you're a prescription wearer and you have glasses, you see yourself blurry
    ... now Fittingbox have the removal tool"; "the only provider of this removal tool"
    (his words; not checked against Perfect Corp's and Banuba's removal, see 1.1 and 1.2);
  - the choice was tested: "we put it into one market - in our Dutch business - and we
    tested the performance side by side ... we're able to see an incremental improvement in
    every metric"; then all markets;
  - the industry's choice: "Do you have a recorded try-on or a live try-on?" and "a live
    try-on is really accessible because it's easy to use";
  - shoppers mostly browse online and buy in the store.
- JUDGEMENT, what to learn: a large chain picked a vendor on two things: glasses removal
  for strong prescriptions, and a measured A/B test in one country. A new product must be
  ready for that kind of side-by-side test and win on numbers.

### 3.6 SmartBuyGlasses (30+ countries): Fittingbox, after an older recorded try-on

Read 2026-12-10, 23:57 to 23:58.

- smartbuyglasses.com gave an empty bot-check page (HTTP 202). Not tried again.
- COMPANY of Fittingbox, with SmartBuyGlasses' Head of Digital quoted
  (`work/pages/fittingbox.com/r2-fittingbox-case-smartbuyglasses.txt`): on "over 40 web
  domains across more than 30 countries"; "We've actually migrated from our legacy recorded
  Virtual Try-On technology to Fittingbox's live Virtual Try-On"; goals: more of the
  catalogue covered, live instead of recorded, faster digitising with "Fittingbox's 3D
  Studio Boxes" set up "in our warehouse". **Problems he names:** customising the look;
  "a few iterations before finding the right approach that balances page load speed and VTO
  seamlessness"; "trade-offs between the high dimensionality of our tracking data and the BI
  system's limitations"; reconfiguring its photo studio for the Studio Boxes with "ongoing
  support calls ... until it worked". First set-up "about two weeks".
- Other Fittingbox clients quoted on the same page: Eyerim, Fielmann Group, KITS.
- JUDGEMENT, what to learn: even Fittingbox's satisfied client names page-load weight,
  analytics limits and a hardware photo studio as the pain. A lighter script and a 3D
  capture that needs no special studio are openings.

### 3.7 GlassesUSA (USA, owned by Optimax per its App Store listing): live, builder not shown

Read 2026-12-10, 23:56 to 23:57.

- COMPANY (App Store, `work/pages/apps.apple.com/r2-appstore-glassesusa.txt`): "Only for
  iPhone"; "See how the frames look on your face in real time"; a version note: "Check out
  the improved Live Try-On for a true-to-life fit". 4.8 from 13K ratings (whole app).
- COMPANY (eyeglasses list page, `work/pages/www.glassesusa.com/r2-glassesusa-eyeglasses.txt`):
  "Live Try On" on product tiles (web).
- CODE: no vendor name found; a feature switch named "vtoInHouseRec" is in the page's
  settings. JUDGEMENT: hints at its own try-on work; NOT VERIFIED.

### 3.8 Vision Express India: GlamAR (see 2.2)

CODE (its own site, read 23:51): a script named "GlamAR Try on" is loaded on product pages,
and the menu has "Virtual Try-On". PRESS: about 3,900 try-ons since launch (23 September 2026
article). The site runs on Fynd's commerce platform (CODE: "Fynd Cash", "Fynd Trusted
Gateway" in its code).

### 3.9 EyeBuyDirect (USA): live, video or photo; builder not shown

Read 2026-12-10, 23:59. A second page of its site then refused (HTTP 403, "Access Denied").

- COMPANY (`work/pages/www.eyebuydirect.com/r2-eyebuydirect-vto.txt`): "** Please make sure
  you're not wearing any glasses when you're trying on glasses virtually." Three modes:
  "Real-time Try On using your camera"; "If you can't see yourself clearly, you can also
  record a short video of yourself and try the glasses on the recorded video"; or "Try On
  with an image". Pupil distance: a separate guide, not inside the try-on.
- CODE: no vendor name on that page. Builder: not found by me.
- JUDGEMENT: the "record a video because you can't see without your glasses" mode is a
  work-around for not having glasses removal.

### 3.10 Mister Spex (Germany): Fittingbox

Read 2026-12-11, 00:00.

- COMPANY (`work/pages/www.misterspex.de/r2-misterspex-brillen.txt`): menu "Virtuelle
  Anprobe" (virtual try-on) next to "Zu Hause anprobieren" (try at home).
- CODE (same page): a "fittingboxApiKey" setting and switches "disableFittingbox":false,
  "pdpDisableFittingboxToggle"; its menu tracking still names the link "ditto-try-on-pg".
  So Mister Spex runs Fittingbox, and earlier ran Ditto (now Fittingbox's). (The key itself
  is not copied here.)

### 3.11 Ace & Tate (Netherlands): Luna, per a search result; not verified

Read attempt 2026-12-11, 00:00. aceandtate.com fails from this PC (secure-connection
failure). A search found a Luna case study "Ace & Tate Case Study" (luna.io/?p=6017); that
address now opens Luna's home page, which lists only "myRx Lens Scanner", "myRx PD Reader"
and "myRx Refraction Exam", with no try-on product (COMPANY, `work/pages/luna.io/r2-luna-case-aceandtate.txt`).
JUDGEMENT: Luna (named in `docs/03` as an eyewear specialist) seems to have moved from
try-on to measurement tools; NOT VERIFIED. Ace & Tate's present try-on: not checked.

### 3.12 Zoff (Japan): Auglio

Read 2026-12-11, 00:00.

- CODE (`work/pages/www.zoff.co.jp/r2-zoff-co-jp-shop.html`): a "VIRTUAL FITTING" block
  with a button of class "auglio-tryon-btn" and a script from "//m.auglio.com/...". So
  Zoff's try-on is Auglio's, as Auglio itself claims (`docs/03`).

### 3.13 JINS (Japan)

jins.com fails from this PC (secure-connection failure). Not checked.

### 3.14 Owndays (Japan; majority owned by Lenskart since 2022): Lenskart's own script

Read 2026-12-11, 00:00 to 00:01.

- CODE (Owndays Singapore site, `work/pages/www.owndays.com/r2-owndays-com-sg-en.html`):
  loads "https://static.lenskart.com/media/desktop/web_tryon/lk_aronhome_1.js" and Google
  MediaPipe selfie segmentation, with the same text as Lenskart: "Face a light source,
  align your face, take off your glasses, and tuck your hair behind your ears".
- PRESS (TechCrunch, 30 June 2022, `work/pages/techcrunch.com/r2-techcrunch-lenskart-owndays.txt`):
  "India's Lenskart is buying a majority stake in Japan's Owndays"; the deal "values ...
  Owndays at $400 million" (a person familiar, per TechCrunch).
- JUDGEMENT: Lenskart's try-on serves Owndays too, so its reach is wider than India. Owndays
  shoppers in Singapore and elsewhere also must take their glasses off.

### 3.15 Titan Eye+ (India)

titaneyeplus.com fails from this PC; Product Hunt (which a search says has a listing
"Virtual Try On for Eye Wear" built for Titan EyePlus) refused the script (HTTP 403). Who
built Titan Eye+'s try-on: not found by me. mirrAR's blog and KiXR's "market leader in
India" both hint at Titan; neither names it on pages I read. NOT VERIFIED.

### 3.16 Fittingbox's own list of retail clients (for the Fittingbox researcher)

COMPANY of Fittingbox (case studies page, rendered, `work/pages/fittingbox.com/r2-fittingbox-case-studies.txt`):
Hoya Vision Care, SelectSpecs, SmartBuyGlasses, Specsavers, Fielmann ("A/B testing on 5
million visited pages"), Project Lobster, KRASS Optik, GreyHounders, Le Petit Lunetier,
Swiss Eyewear, Transitions, Iris Optique, Eyerim, De Rigo, Afflelou, KITS. Quotes there:
Fielmann "conversion of sunglasses purchases goes up to 2x to 3x more than without VTO";
Eyerim "the uplift of conversion rate is stable around 90%" (clients' figures as Fittingbox
prints them).

### 3.17 Amazon (USA and Europe; Japan per r1): its own try-on, free to every seller, phone app only

Read 2026-12-11, 00:02 to 00:03. Added at the coordinator's request.

- Live or photo, where:
  - COMPANY (About Amazon UK, 16 August 2022, `work/pages/www.aboutamazon.co.uk/r2-aboutamazon-uk-vto-sunglasses.txt`):
    "Virtual Try-On for Eyewear can be accessed via www.amazon.co.uk/virtualtryon"; "Over
    1500 sunglasses styles are available this summer across Europe"; "After opening the
    Amazon Shopping App on iOS devices ... tap on the 'Virtual Try On' button on the product
    detail page, point the front camera on their mobile device at their face". So: live, on
    the phone app.
  - COMPANY (amazon.co.uk/virtualtryon today, read 00:02, `work/pages/www.amazon.co.uk/r2-amazon-uk-virtualtryon.txt`):
    "1-12 of 284 results for Virtual Try On" in Fashion.
  - COMPANY (Sell on Amazon, `work/pages/sell.amazon.com/r2-amazon-sell-3d-ar.txt`):
    "Customers see View in Your Room and Virtual Try-On options on the Amazon shopping app
    for enabled products when using iOS and Android devices that support augmented
    reality." Not on the desktop website, per this page.
  - PRESS (r1's file): Zoff's Amazon Japan store has it, "only from smartphones and tablets".
- Who built it: Amazon's own ("Amazon's AR shopping technology", Amazon Fashion's
  president, quoted by TechCrunch, 2 November 2022, `work/pages/techcrunch.com/r2-techcrunch-snap-amazon-2022.txt`:
  "Millions of customers regularly use Amazon's AR shopping technology ... with Virtual
  Try-On for Eyewear being a long-time customer favorite"). 3D models come from the brand or
  from outside makers:
  - COMPANY (Sell on Amazon): upload models that meet "additional technical requirements
    and image requirements for 3D eyewear", or find makers under "3D Product Modeling" in
    Amazon's Service Provider Network, or scan the product with the Amazon Seller app.
  - COMPANY of Fittingbox (12 June 2025, `work/pages/fittingbox.com/r2-fittingbox-amazon-certified.txt`):
    "the first eyewear specialist to be certified by Amazon as a trusted 3D content
    provider"; it makes the model, Amazon runs the try-on. It also reports: "Amazon observed
    a x2 increase in purchase conversions when customers used Augmented Reality (AR) like
    virtual try-on" (Amazon's figure as Fittingbox prints it). Same page: Fittingbox
    "generates more than 215 million virtual fittings per year".
  - r1 found Smart Engineer (Japan) doing the same job for Zoff on Amazon Japan.
- Price to the seller (COMPANY, Sell on Amazon FAQ): "There is no cost for adding 3D
  models and augmented reality to your Amazon product listings." (The seller still pays for
  the 3D model if made by an outside maker, and a Professional seller plan.)
- Also inside Snapchat: PRESS (TechCrunch, 2022): Amazon Fashion eyewear (Maui Jim,
  Persol, Oakley, Ray-Ban, Costa Del Mar) as Snapchat Shopping Lenses, built "by using
  Amazon's existing 3D models".
- **Legal risk, the biggest one found:** PRESS (Duane Morris law firm, 30 December 2025, read
  by r3, `work/pages/blogs.duanemorris.com/r3-duanemorris-amazon-vto-class.txt`): in
  Svoboda v. Amazon the US Seventh Circuit on 17 December 2025 "affirmed an order granting
  class certification in a case alleging that Amazon's 'virtual try-on' technology violated
  the Illinois Biometric Information Privacy Act"; the plaintiffs say Amazon's VTO overlays
  "makeup and eyewear products" on users' faces; the class covers users "in Illinois on or
  after September 7, 2016" and "contained over one hundred thousand individuals". See
  `docs/research/r3-pains-funding-posts.md` B6. Outcome of the case: not known to me.
- JUDGEMENT, what to learn:
  1. The largest online store gives glasses try-on away free to every brand that uploads a
     3D model. A small brand selling on Amazon has no reason to pay a try-on vendor for
     Amazon; the paid market is the brand's own website and stores.
  2. Even Amazon keeps it to the phone app with AR support, not the desktop website.
  3. A try-on that reads face geometry can bring a class action of 100,000+ people. A new
     product should keep face data on the device, ask for consent, and be able to prove it.

### What Part 3 shows, in one table

| Retailer | Live or photo (own words) | Built by | Evidence |
|---|---|---|---|
| Warby Parker | live, web and app | in-house (iPhone ARKit first, 2019) | PRESS |
| Zenni | live or photo | Fittingbox | CODE |
| Lenskart | website: one photo (SEEN); app listing: "upload your image"; tech page: "real time" | in-house script on Google MediaPipe; "Ditto" name kept | CODE, COMPANY |
| Owndays | same as Lenskart | Lenskart's script | CODE |
| EssilorLuxottica brands (Clearly, Glasses.com; Ray-Ban likely) | live | group's own "Virtual Mirror" (vmmv.luxottica.com) | CODE |
| Specsavers | live | Fittingbox | COMPANY of Fittingbox, client quoted |
| SmartBuyGlasses | live (was recorded) | Fittingbox | COMPANY of Fittingbox, client quoted |
| Mister Spex | live | Fittingbox (was Ditto) | CODE |
| Zoff | live | Auglio | CODE |
| GlassesUSA | live (iPhone app, web) | not shown | COMPANY |
| EyeBuyDirect | live, recorded video, or photo | not shown | COMPANY |
| Vision Express India | live | GlamAR | CODE, PRESS |
| Amazon | live, phone app only (iOS, Android with AR) | Amazon's own engine; 3D from brands or certified makers (Fittingbox, Smart Engineer) | COMPANY, PRESS |
| Ace & Tate, JINS, Titan Eye+ | not checked | not found | sites blocked or refused |

JUDGEMENT: among the sellers checked, Fittingbox powers four (Zenni, Specsavers,
SmartBuyGlasses, Mister Spex); the two largest eyewear groups (EssilorLuxottica, Lenskart
with Owndays), Warby Parker and Amazon built their own. Big sellers build; mid-size sellers buy
Fittingbox. A new product sells to the second group, or must be so much better that the
first group stops building.

## What I could not check, and why

Finished 2026-12-11, 00:03. 96 page copies saved under `work/pages/*/r2-*`.

1. **Sites that fail from this PC** (the secure connection breaks at the start: curl says
   "SEC_E_INVALID_TOKEN", Python and WebFetch say "WRONG_VERSION_NUMBER"; other sites work
   at the same moment): perfectcorp.com and ir.perfectcorp.com, visagetechnologies.com,
   metadome.ai, modiface.com, loreal.com, ray-ban.com, sunglasshut.com, pretavoir.co.uk,
   fashionunited.uk, aceandtate.com, jins.com, titaneyeplus.com. JUDGEMENT: a filter on this
   PC's network path; I changed no setting. These need reading from another network, or by
   the owner in his own browser.
2. **Sites that refused** (bot check or 403; not tried again by another route):
   warbyparker.com, specsavers.co.uk, smartbuyglasses.com, eyebuydirect.com (second page),
   businesswire.com, barchart.com, retaildive.com, retailtouchpoints.com,
   mobileworldlive.com, g2.com, producthunt.com. Banuba's TINT docs (tintvto.com/docs) are
   disallowed by its robots.txt.
3. **Not found by me** (one or two searches each): funding for KiXR, Camweara, Kivisense,
   Zakeke; DeepAR's funding before Zalando; Camera Kit's price; who built GlassesUSA's,
   EyeBuyDirect's and Titan Eye+'s try-on; who wrote EssilorLuxottica's "Virtual Mirror";
   which clients produced KiXR's claimed 50 million eyewear sessions; whether Perfect Corp's
   going-private deal has closed.
4. **Not opened by anyone:** Lenskart's phone app (live or photo is still a conflict:
   its technology page says "real time", its Play Store text says "upload your image").
5. **No demo tested:** as asked, every demo URL is for the lead researcher's single test
   setup. Demo URLs found: Banuba https://demo.tintvto.com ; DeepAR/ShopAR (link in 1.3);
   Camweara https://camweara.com/camweara-demos/ ; GlamAR
   https://www.glamar.io/demo-store/eyewear ; KiXR
   https://www.kiksarvr.com/eyewearVTO/index.html ; Perfect Corp
   https://www.perfectcorp.com/business/showcase/eye-wear (blocked from this PC).
   Retailer pages to test: Zenni, Clearly (Virtual Mirror), Mister Spex, Zoff, Owndays,
   Vision Express India, GlassesUSA (web "Live Try On"), EyeBuyDirect.
6. **Posts on X, LinkedIn, Quora, Reddit:** not read here (needs login, and it is the third
   researcher's part, `docs/research/r3-pains-funding-posts.md`). Only reviews shown on
   Shopify, Google Play and the App Store were read.
7. Visage Technologies, metadome.ai and ModiFace: only search titles; everything about them
   is NOT VERIFIED.

## The five findings that matter most for a better product (JUDGEMENT, from the evidence above)

1. **Glasses removal is what wins big buyers.** Specsavers' director says it chose
   Fittingbox for its removal tool, after an A/B test in one country (3.5). Perfect Corp
   rebuilt its removal with generative AI in October 2026 and named the old method's faults
   itself (1.1). Snap's removal skips tinted glasses (1.5). Lenskart, Owndays and EyeBuyDirect
   still tell shoppers to take their glasses off (3.3, 3.9, 3.14).
2. **True size is not solved for the ordinary phone or browser.** Snap gives true size only
   on Face ID iPhones (1.5); Warby Parker started on depth-camera iPhones only (3.1); Zenni,
   on Fittingbox, asks for a credit card on the forehead and says the size "may vary" (3.2).
3. **The 3D catalogue is the slow, costly step, not the tracking.** Fynd took about a
   quarter for 1,000 Vision Express frames and its officer calls the catalogue "the real
   work" (2.2); SmartBuyGlasses had to rebuild its photo studio for Fittingbox's capture
   boxes (3.6); Zakeke shops hand-tune each frame and may hide the arms (1.7). Everyone
   else now sells "3 photos to 3D" (Perfect Corp, Banuba, Camweara at 2 dollars a frame).
4. **Published limits give targets to beat:** head turn 60 degrees side (Perfect Corp,
   DeepAR), 45 up and down (Perfect Corp), 80 (Banuba); 25 to 60 frames a second on named
   phones (Banuba, DeepAR). Nobody publishes delay (latency). Measuring and publishing delay
   and full side-view tracking would be a first.
5. **The market is splitting:** big sellers build their own (EssilorLuxottica, Lenskart,
   Warby Parker, Amazon, which gives it free to every seller); mid-size sellers buy
   Fittingbox (Zenni, Specsavers, SmartBuyGlasses, Mister Spex); cheap platforms fill the
   bottom (Camweara 990 dollars a year). Snap left the business in 2023 saying web try-on is
   "technically complex" and generative AI makes try-on easy to copy; Threekit left too;
   Perfect Corp lost key business customers (139 to 113). And a try-on that reads faces can
   bring a class action of 100,000+ people (Amazon, 3.17). A new product must win on what
   is hard to copy: removal, true size on any phone, fast 3D catalogue, privacy on the device.
