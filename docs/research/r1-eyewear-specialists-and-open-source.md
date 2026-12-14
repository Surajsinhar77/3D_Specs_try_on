# Eyewear try-on specialists and free code: research note r1

Started 2026-12-10, 23:38; first full pass finished 2026-12-11, 00:00. Pages read on
2026-12-10 unless said otherwise.

Scope: companies whose main product is glasses try-on, Fittingbox's ownership, money,
prices, clients and reviews (not its technology), and free or open-source code for
glasses try-on. Demos are NOT tested here with a camera: the lead researcher tests every
demo on one setup. Here only the demo's URL and what it needs are recorded.

Labels: COMPANY (its own page), PRESS, BLOG (vendor comparison or list article: weak),
POST (X, LinkedIn, Quora, Reddit, review site), JUDGEMENT (my reading), NOT VERIFIED.
Page copies are in `work/pages/<site>/` under names starting `r1-`; each request is in
`logs/fetch-log.csv`.

## Table of all companies

| Company | Kind | Live or photo | Platforms | Demo URL | Price public | Status of my check |
|---|---|---|---|---|---|---|
| Fittingbox (France) | eyewear specialist, market leader | live (and recorded, from Ditto) | web, in-store, apps for shops | lead covers it | Shopify plans only ($59 to $199 a month); big clients by quote | business side: own pages, Shopify, press, aggregator read; G2 refused |
| Ditto (USA) | eyewear specialist; now part of Fittingbox | recorded video, not live | web | none; no own site (ditto.com is now another company) | no | press + Fittingbox pages read: product folded into Fittingbox |
| Auglio (Slovakia) | eyewear first, also cosmetics, jewellery, wigs | live (a client also mentions "static" pictures) | web plugins (Shopify, WooCommerce...) | auglio.com/en/demo-store/eyewear | yes on Shopify ($49 to $369 a month; full 3D from $35 a frame) | own pages, help centre, Shopify reviews read |
| GlassOn (Vietnam, SK-Global) | eyewear specialist | live | web plugins (Shopify, PrestaShop, WordPress, Magento); old iPhone app | Shopify "View demo store"; links on glasson.sk-global.biz | yes on Shopify (free, $49, $199 a month; +$1 per human 3D fix) | own page, Shopify, App Store read |
| Glazfit (France?) | face-tracking engine (kit) per listings | not known | web | not found | no | own site refused (403); not read |
| TryItOn Eyewear (USA) | a glasses shop, not a supplier | not known | web | none | n/a | aggregator only |
| Lookable (USA) | an optician shop, not a supplier | not known | shop + web | none | n/a | aggregator only |
| Ditar (Belgium) | agency + in-store tools for opticians | live (its claim) | web, in-store | none; "Book a demo" | no | own pages + aggregator read |
| BluePrintLAB (South Korea) | was face scan + try-on + 3D printing | not known | not known | none | no | own domain lost; status unknown |
| Rendered Fits | clothing try-on, not glasses | photo (selfie) | Shopify | n/a | yes ($39 to $999 a month) | own page read: not glasses |
| Ecom Design Lab (Germany?) | AI fashion photos, not glasses | photo | web | n/a | not read | site did not answer |
| Acep TryLive (France) | eyewear specialist for opticians | live (web) + in-store | web, phone browser, in-store screens | aceptrylive.com/online-demo/ | no | own pages read |
| Smart Mirror (ABS, Acep's US arm) | in-store measuring device | in-store photos, iPad | iPad, shop screen | none | no | from search summaries only |
| Luna | its try-on now part of Fittingbox | live | web | fittingbox.com | no (Fittingbox bundles) | Fittingbox's Luna page read |
| TRYME | not found | | | | | not found by me |
| Fitting Monster | not found | | | | | not found by me |
| VirTry (DMR Co., Ltd) | consumer iPhone app | live | iPhone only | App Store | free | App Store page read |
| Lurma Optic, Araya, Ideofit | not found | | | | | not found by me |
| Topology (USA) | custom-fit glasses + face-scan platform for shops | 3D scan (FaceID), then try-on | iPhone with FaceID, retail iPad, shop websites | App Store "3-D Face Scan" | no (2017: frames $495 to $800) | App Store, press, aggregator read; own site failed (SSL) |
| Rounz (South Korea, ESTsoft) | a glasses shop app built on live try-on; B2B to optical shops | live | phone app (iOS listing seen) | the app | n/a (a shop) | press read; App Store refused (429) |
| Smart Engineer (Japan) | 3D maker for Amazon's own glasses try-on | live (Amazon page) | Amazon on phone/tablet only | Zoff's Amazon store | no | press read |
| Jeeliz (France, WebAR.rocks) | eyewear specialist | live | web, Shopify | "Try Our Live Demo Now" on jeeliz.com | yes ($299, $499 a month; Shopify free to ~$199) | own page, GitHub, Shopify read |
| 7 small Shopify apps (Virtual Try Glasses, Stillsweb, GlassFace, LessLens, TryOnMe by AI, Eye Fit, AI Frame) + 2 removed (NexusMedia, Geenee) | small eyewear specialists (AI Frame is all categories) | mostly live (AI Frame: generated images) | Shopify | each listing's "View demo store" | yes ($20 to $648 a month) | listings read |

## Findings, company by company

### Fittingbox (business side only)

The lead researcher covers its technology and help centre. Here: owner, money, prices,
clients, reviews.

- Country, founded, founders: France (Labège, near Toulouse), 2006, Benjamin Hakoun (CEO)
  and Ariel Choukroun (CTO). COMPANY, 20-year page, 29 June 2026, read 2026-12-10
  ([link](https://fittingbox.com/en/resources/blog/from-pioneer-to-global-player-in-eyewear-virtual-try-on-fittingbox-celebrates-20-years-of-innovation)).
- Size: "more than 160 employees worldwide, with offices in France, the United States and
  Bulgaria"; try-on sessions "from just 10 million in 2016 to an estimated 370 million in
  2026, representing nearly 1 million try-ons every day"; 3D frames made per year "88,000
  pairs today"; "a portfolio of 59 international patents". COMPANY, same page.
- 2025 numbers: "307 Million Virtual Try-Ons in 2025", "9.8 try-ons per second", "272K
  digital frames were tried", "200K+ PD Measurements performed in 2025". COMPANY,
  [2025 Wrapped](https://fittingbox.com/en/resources/blog/fittingboxs-2025-wrapped), read 2026-12-10.
- Owners: the founders "will remain the largest shareholders". Fielmann Group ("the leading German
  optical retailer", in Vision Monday's words) investor and board member since 2018; JINS (Japan) since 2021;
  CNT Holdings (parent of Luna, which owned Ditto) became a shareholder with a board seat in
  October 2023. COMPANY,
  [Ditto acquisition page](https://fittingbox.com/en/resources/blog/fittingbox-acquires-ditto),
  18 October 2023, read 2026-12-10.
- How the money came: the JINS deal in 2021 let the early venture funds (Kreaxi, LBO France)
  sell out, "while the founders used the opportunity to strengthen their equity position".
  The money is from optical retailers buying in, not from a big venture round. PRESS,
  [Vision Monday, 22 September 2021](https://mobile.visionmonday.com/technology/article/jins-invests-in-fittingbox-joins-fielmann-as-an-investor-as-the-digital-eyewear-company-eyes-further-expansion/).
- Total raised: "$2.9M over 4 rounds", the last a "Shareholder Liquidity" on
  28 September 2021. Aggregator, [CB Insights](https://www.cbinsights.com/company/fittingbox/financials),
  read 2026-12-10. Other aggregators give $3.6M and $7.2M (search results only, not
  opened). Revenue: €9.7M in 2022 per Businesscoot (search result only, NOT VERIFIED).
- Why it got money (JUDGEMENT from the above): its investors are its own big customers
  (Fielmann, JINS) and a rival's owner (CNT/Luna). They bought a stake in a supplier they
  depend on. It grew on revenue, not on venture money.
- Ditto: bought October 2023 ("Fittingbox's first acquisition"). Ditto brought "recorded"
  try-on (a short video of the head, then frames drawn on it) next to Fittingbox's "live"
  one; patents rose to 25 with Ditto's. COMPANY, acquisition page.
- Price, public only for its Shopify app: Bronze, Silver, Gold. Shopify shows them in INR
  for an Indian reader: ₹5,456.34, ₹9,155.56, ₹18,403.60 a month at "1 INR = 0.0108 USD",
  which is about $59, $99, $199 a month (my arithmetic). Limits: "Up to 10 active products,
  Up to 500 unique users by month" (Bronze); 50 products and 1,500 users (Silver); 200
  products and 3,500 users (Gold); "14-day free trial". Annual: "save 17%". COMPANY on
  [Shopify App Store](https://apps.shopify.com/glasses-virtual-try-on-by-fittingbox), read 2026-12-10.
  Prices for large retailers: by quote only, not found public by me.
- JUDGEMENT on the price: a cap of 200 frames and 3,500 users a month on the top public
  plan means any real shop with a big catalogue must go to a quote. The public plan is for
  small shops only.
- Named clients (COMPANY, 20-year page): "Afflelou and Atol in France, Fielmann in Germany,
  UK major retailer Specsavers, Zenni in the USA, luxury brands from Kering to LVMH, ...
  Marchon and lens manufacturers such as Zeiss and Hoya". Case studies page also names
  SelectSpecs, SmartBuyGlasses, Fielmann (A/B test "on 5 million visited pages"), Project
  Lobster, KRASS Optik, GreyHounders, Le Petit Lunetier, Swiss Eyewear
  ([case studies](https://fittingbox.com/en/resources/case-studies)). In 2021: "Dior, Maui
  Jim and Transitions" (PRESS, Vision Monday 2021).
- Other products (COMPANY): "Frame Removal ... launched in 2022 at CES", which lets a
  wearer try frames without taking off his own glasses; Fittingbox Footwear (shoes).
- Reviews:
  - Shopify: 4.8 from 13 reviews (10 five-star, 3 four-star), all from small shops (180
    Eyewear, INDY Sunglasses, Yoovy). I searched the whole review page for "however",
    "but", "issue", "problem", "slow", "expensive", "accurate": 0 lines matched. POST,
    [reviews](https://apps.shopify.com/glasses-virtual-try-on-by-fittingbox/reviews), read 2026-12-10.
  - G2: refused my reader (HTTP 403, "Please enable JS"). Search results show 3 reviews,
    about 4.0. Not read.
  - Capterra: 0 user reviews (search result only).
  - Trustpilot, Reddit: no review or complaint of Fittingbox's try-on found by me (two
    searches).
- Advantages (with evidence): biggest scale on record (307 million try-ons in 2025);
  biggest frame library; big-name clients; money from its own customers, so stable;
  Frame Removal is unique (its claim).
- Disadvantages (with evidence): public price only for up to 200 frames; everything bigger
  by quote; almost no public user reviews, so its weak points are not visible from outside.
- JUDGEMENT, to learn: Fittingbox wins on the 3D frame library and on being owned by its
  clients, not only on the tracking. A better tracker alone does not beat it; the cost and
  speed of turning a frame into 3D matters as much.

### Ditto (USA): no longer a separate product

- Status: the eyewear Ditto no longer has its own website. `ditto.com` today belongs to a
  different company, an edge database for shops and the military ("Ditto - Resilient Edge
  Device Connectivity"). Read 2026-12-10, `work/pages/www.ditto.com/r1-ditto-home.txt`.
  No current Ditto-branded try-on page found by me (two searches).
- History:
  - Founded 2011 (COMPANY, Fittingbox's acquisition page: "Since it was founded in 2011").
    Co-founder and CEO Kate Doerksen; based in Oakland, California (PRESS, below).
  - August 2021: bought by 1-800 Contacts (owned by KKR since 2020); "more than 60 million
    people per year have benefited" from Ditto's try-on (1-800 Contacts' claim); terms not
    disclosed. PRESS, [Vision Monday, 7 October 2021](https://visionmonday.com/business/article/1800-contacts-acquires-ditto/), read 2026-12-10.
  - January 2022: merged with 6over6, Premium Vision and ExpressExam into Luna Solutions
    (Salt Lake City and Tel Aviv). COMPANY, Fittingbox's acquisition page.
  - 18 October 2023: bought by Fittingbox; Luna's parent CNT Holdings took a Fittingbox
    board seat. COMPANY, same page.
- Funding: "$10.5M over 8 rounds". Aggregator,
  [CB Insights](https://www.cbinsights.com/company/ditto/financials), read 2026-12-10.
- What it did: "recorded" try-on. The shopper records a short webcam video of the head
  turning, a 3D "virtual self" is made, then frames are shown on it from many angles (not
  live). PRESS, Vision Monday article as quoted in a search result; Fittingbox calls it
  "recorded Virtual Try-On". Also frame recommendations. Wikipedia refused my reader
  (HTTP 429), so its page was not read.
- Clients: Zenni used Ditto (Zenni's own blog, listed in `docs/03`); today Fittingbox names
  Zenni as its own client (Fittingbox 20-year page).
- Demo: none found; the product has no page of its own.
- JUDGEMENT, to learn: Ditto was a pioneer and still ended up sold three times (1-800
  Contacts, Luna, Fittingbox). A try-on that is not live, and is sold alone, did not stand
  on its own. Recorded try-on lost to live try-on.

### Auglio (Slovakia)

- Country, founded, owner, funding: Slovakia (Shopify lists its address as Bratislava;
  CB Insights as Komárno), founded 2014, formerly named Virtooal; investors "Innovate
  Slovakia, Zero One Hundred, Zero Gravity Capital, CS Development and Vit Endler".
  Aggregator, [CB Insights](https://www.cbinsights.com/company/virtooalcom), read 2026-12-10.
  Amount: $1.69M per Caplight (search result only, NOT VERIFIED). Its own "About" page
  answered HTTP 404 when I read it.
- Kind: eyewear first, but also sells try-on for cosmetics, jewellery and wigs (the other
  categories link to a sister site, twiwt.com). COMPANY, menu of auglio.com.
- What it does (COMPANY, [eyewear page](https://auglio.com/en/products/eyewear-virtual-try-on)
  and Shopify listing, read 2026-12-10):
  - Live camera try-on in the web browser. A client testimonial on its page says it gives
    "both static and real-time 3D pictures"; a separate photo mode is not described on the
    pages I read. Plugins for Shopify, WooCommerce and others; no phone app of its own
    found by me.
  - Frames to 3D: from product photos. "Semi 3D and AI 3D" need 2 photos (front, and side
    at 30°); "Full 3D" needs more angles. Minimum width 1000 pixels.
    ([photo spec](https://auglio.com/en/knowledge-base/article/17-product-photos-specification-and-samples))
    A shop owner: "just need 2 images for the basic 3D" (POST, Shopify review).
  - Cost of 3D: "Basic product digitization is included. Full 3D models start at $35/SKU"
    (COMPANY, Shopify plan text).
  - Free trial demo with the shop's own frames: "a DEMO with your own 3 products for free.
    The demo will be ready just in 2 working days." (COMPANY, eyewear page).
  - Frames ready: "500.000+ products in our database" on the eyewear page; "100,000+"
    frames in 3D on its 2026 comparison page (`docs/03`). The two numbers differ.
  - Extras: automatic pupil distance without a card ("Auto PD"), "Invisible Glasses"
    (remove the shopper's own glasses), photochromic lens preview, face-shape detection,
    360° view, head measurement.
- Demo URL: `https://auglio.com/en/demo-store/eyewear` (link found in the site menu; not
  opened by me; camera test left to the lead).
- Price (COMPANY, [Shopify listing](https://apps.shopify.com/magic-mirror-fashion-optics-jewelry),
  read 2026-12-10, shown in INR at "1 INR = 0.0108 USD"; dollar figures are my arithmetic):
  Starter ₹4,531.54 (about $49) a month, "200 unique users per month, Up to 15 active
  products"; Basic ₹11,005.17 (about $119), 1,500 users, 100 products, Auto-PD;
  Professional ₹34,125.27 (about $369), 5,000 users, 400 products. "14-day free trial".
  Its own site's pricing page is now a quote form only.
- Named clients: Victoria Beckham, Bupa Optical, Garrett Leight, Zoff Japan (from `docs/03`);
  testimonials on its page from Good Citizens, ThinOptics, LAVUI, SEE, Mosevic, Fan Frames.
  The clients page shows logos only (text not readable by my reader).
- Its own claims: "true-to-life accuracy", "each frame in its actual size". Pupil
  distance: "Our PD measurement achieves an accuracy of ±1.5 mm in 91% of cases"; its FAQ
  on the same page says "within ±1-2 mm of the actual value". COMPANY,
  [Auto PD page](https://auglio.com/en/products/auto-pd-measurement), read 2026-12-10. So,
  by its own figure, about 1 measurement in 11 is off by more than 1.5 mm. No number for
  speed or delay found on its pages.
- Documented limits (COMPANY, knowledge base, read 2026-12-10):
  - "The Live mode doesn't work": the two "most common" reasons are no SSL certificate on
    the shop's site, and frames not "3D-ready" ("must have both front and side photos").
    ([article](https://auglio.com/en/knowledge-base/article/8-the-live-mode-doesnt-work))
  - Browsers: "it is impossible to create applications that perform identically ... across
    all browsers"; minimum Chrome 71, Firefox 64, Edge 42, Safari 12.
    ([article](https://auglio.com/en/knowledge-base/article/21-system-requirements))
  - Troubleshooting has whole articles for "Missing Virtual Try-On" and "Missing Virtual
    Try-On using Shopify App": the button vanishing is common enough to need them.
- What shops say: Shopify 3.8 from 20 reviews: 16 five-star, 4 one-star, nothing between.
  POST, [1-star reviews](https://apps.shopify.com/magic-mirror-fashion-optics-jewelry/reviews?ratings%5B%5D=1), read 2026-12-10:
  - Ottika Canada (almost 4 years): "Products published will have Try-On disappeared, they
    will ask you do whole process again & again, we have done it 2 times"; "they stop
    providing asset files" (the 3D files the shop paid for); "Their staff keep changing
    every 6 month"; claims losses "more than $10,000".
  - LL Eyewear, Switzerland, November 2026: "Doesnt work!"
  - 4 Olhos Ótica, Brazil, June 2026: paid but got no access; Auglio replied the plan was
    cancelled after the trial.
  - Colossein Sunglasses, 2018: "sometimes work, sometimes can not work".
  - Five-star: "Auglio is probably the best VTO in the market"; the auto pupil distance
    "although is an approximate, is good enough and can be manually adjusted"; the 2026
    feature that removes real glasses "is absolutely impressive" (Sun of Japan, Denmark).
  - Trustpilot: its robots.txt disallows my reader; not read.
- Advantages (with evidence): very cheap entry ($49 a month); 3D from only 2 photos, so a
  frame is ready fast and cheap; auto pupil distance; glasses removal; many shop
  platforms.
- Disadvantages (with evidence): try-on silently disappearing from products (Ottika
  Canada, two support articles about it); shop does not own its 3D files (Ottika Canada);
  live mode fails without SSL or without both photos (its own article); support churn.
- JUDGEMENT, to learn: the cheapest way to make 3D (2 photos) is what small shops buy.
  Their pain is not the tracking but reliability of the plugin (try-on vanishing) and
  being locked out of their own 3D files. A better product should give the shop its 3D
  files and should alarm when a product's try-on breaks.

### GlassOn (Vietnam)

- Owner: Spring Knowledge Global Joint Stock Company (SK-Global), Phu Nhuan Ward, Ho Chi
  Minh City. COMPANY, [glasson.sk-global.biz](https://glasson.sk-global.biz/) (rendered in
  Chrome; the plain read gave no text), read 2026-12-10. The page's own canonical address
  is glasson.io. Footer says "© 2023". Founded: not found by me. Funding: not found by me
  (no press or aggregator entry seen).
- Kind: eyewear specialist. It calls itself "the independent platform for eyewear
  e-commerce" and says it is "not visual effects or entertainment filters".
- What it does (COMPANY, home page and Shopify listing):
  - Live try-on in the web browser, "mobile-friendly". Plugins for Shopify, PrestaShop,
    WordPress, Magento, and "Web Components" for any site.
  - Frames to 3D: "Accurate 3D creation from 1–2 product photos"; Shopify text: "Transform
    2 photos into stunning 3D glasses – ready in under 24 hours". A shop can also upload
    its own GLB 3D file, but "GLB models require a manual review by our human designers"
    (its reply to a review).
  - Scale: "Fit-accurate virtual try-on (calibrated using physical glasses)"; "frames are
    shown at true scale relative to your face".
  - Glasses removal ("Try on without taking yours off"); 360° view; lens tint shown on the
    shopper's own physical glasses; face measurement (pupil distance, face width, nose
    bridge).
  - New: "Rimless Try-On": a shop sends lens shapes "as OMA, SVG or a silhouette – no CAD
    needed" and the shopper tries every shape on one mount, "including shapes that have
    never been manufactured". JUDGEMENT: the only product I have seen so far that does
    this.
  - Its FAQ: "Does GlassOn Try-On provide prescription accuracy? No."
- Also an old consumer iPhone app, "GlassOn - Virtual Glasses TryOn": 3.0 from 8 ratings;
  last version 3.3.2 on 22 November 2023 ("Rendering fixes"), before that 2018. Reviews:
  "It crashes about every other time you try to take a picture" (2018); "your head is
  always in a sideways direction" on iPad (2017); "how do I get other vendors' glasses
  into it?" (2021). POST, [App Store](https://apps.apple.com/us/app/id1258515177), read 2026-12-10.
- Demo: the Shopify listing has a "View demo store" button; a 360° configurator at
  `https://helloo-glasson.sk-global.biz/v2-glasson-configurator-360.html` and a live
  client page `https://yorueyewear.com/crea-ora/` are linked from its home page. Not
  opened by me; the camera test is left to the lead.
- Price (COMPANY, [Shopify listing](https://apps.shopify.com/glasson), read 2026-12-10, INR
  at "1 INR = 0.0108 USD", dollars my arithmetic): Starter free, "Up to 10 Glasses Models,
  Usage limited to 2 months"; Growth ₹4,531.54 (about $49) a month, up to 50 models, face
  measurement; Enterprise ₹18,403.60 (about $199), up to 300 models. All plans: "+1$ for
  each request for a 3D model adjustment made by a human designer". Its own site: "Please
  fill out the contact form" (no price).
- Named clients: Shopify reviewers Klaroptix (USA), LIFEART (USA), Paris Lunetier
  (France); Yoru Eyewear linked as an implementation. The "Trusted by" logos are images.
- Reviews: Shopify 5.0 from 3. Klaroptix, February 2026: "After waiting for 3 days after
  the GLB model was uploaded, I finally received a response"; GlassOn replied that the
  weekend caused the delay. POST, Shopify listing.
- Advantages (with evidence): free start; 3D from 1 to 2 photos within 24 hours; rimless
  shapes from OMA files; lens tint on the shopper's own glasses; low price.
- Disadvantages (with evidence): a human checks every 3D model, so a weekend adds days
  (Klaroptix); tiny company with almost no public reviews; its old consumer app was buggy.
- JUDGEMENT, to learn: GlassOn shows where specialists are going: lenses (tint, rimless
  shapes from the lab's OMA file) not only frames. A 3D pipeline that needs a human in the
  loop is slow; making it fully automatic and checkable is a real edge.

### Glazfit (said to be France): own site not readable

- `glazfit.com` answered HTTP 403 to my reader, even for robots.txt (read 2026-12-10).
  SourceForge's page about it showed a bot check ("Just a moment...", HTTP 403). Not read.
- What search-result summaries say (NOT VERIFIED, summaries only): a French company;
  "3D face tracking technology that can detect and track facial points ... and estimate 6
  Degrees-of-Freedom", for web, "optimized for virtual glasses try-on".
- The link to 3DLOOK in the brief: not found by me (one search, "Glazfit 3DLOOK").
- Demo, price, clients, funding: not found by me.
- JUDGEMENT: from what is visible it is a face-tracking engine (a kit), not a full product.

### TryItOn Eyewear (USA): a shop, not a try-on maker

- Aggregator, [CB Insights](https://www.cbinsights.com/company/tryiton-eyewear), read
  2026-12-10: "specializes in designer eyeglass frames and prescription lenses"; Redding,
  Connecticut; "Total Raised $400K", "Last Raised ... 14 yrs ago"; profile "Unclaimed".
- A search result (NOT VERIFIED) shows the same address and phone listed under
  Eyeglasses.com, an online glasses shop. No website of its own found by me.
- JUDGEMENT: an online glasses shop that once had try-on, not a try-on supplier. Nothing to
  learn for the product beyond that.

### Lookable (USA): a shop, not a try-on maker

- Aggregator, [CB Insights](https://www.cbinsights.com/company/lookable), read 2026-12-10:
  "specializes in eyewear retail through its 3D virtual-try-on technology"; offers "eye
  examinations, with products delivered to customers' homes"; Babylon, New York; website
  `mylookable.com`; profile "Unclaimed". Own site not opened by me (time; it is a shop).
- JUDGEMENT: an optician shop using try-on, not a supplier.

### Ditar (Belgium)

- Country, founded, funding: Brussels; founded 2021; "Total Raised $1.73M", "Last Raised
  $1.62M | 7 mos ago" (so about May 2026). Aggregator,
  [CB Insights](https://www.cbinsights.com/company/ditar), read 2026-12-10. Its own site
  says it "is supported by the business acceleration program imec.istart" (COMPANY).
- Kind: part agency, part in-store tools for opticians. Its services page: "Custom made
  solutions for your unique business model"; about page: "app development, virtual try-on
  experiences, or our 3D studio". COMPANY, [ditar.io](https://ditar.io/) and
  [services](https://ditar.io/services/), read 2026-12-10. Its about page links to an
  article about STS, "providers of the apps, EyeDistance" (a pupil-distance app); the
  tie between Ditar and STS is not stated.
- What it does (COMPANY): "Magic Mirror" (face scan in the shop to pick frames),
  "Lens Configurator", "EyeDistance Pro" (optical measurements "without additional
  accessories"), "Optisuite" (digital assistant for opticians), 360° configurator,
  virtual try-on "in real-time, using augmented reality", "3D Studio" (makes the 3D
  frames). Platforms, demo and price: not stated; "Book a demo" only.
- Named clients (COMPANY, testimonials): nexeye, Tokai, Sixty Sixty, MARKUS T, Optiswiss.
- Reviews: none found by me.
- JUDGEMENT, to learn: in Europe the in-store optician (measuring, lens choice) is a
  market of its own, sold by small firms as custom projects. Try-on alone is one tool
  among several in that sale.

### BluePrintLAB (South Korea): own site gone

- Aggregator, [CB Insights](https://www.cbinsights.com/company/blueprintlab), read
  2026-12-10: Seoul; founded 2014; "Seed - IV | Alive"; "Total Raised $1.8M"; works with
  "3D facial scanning, augmented reality, and artificial intelligence to create virtual
  try-ons ... as well as facilitate custom 3D printing"; website `blueprint-lab.com`;
  profile "Unclaimed".
- `blueprint-lab.com` now shows a Cloudflare block page that names a different site
  ("You are unable to access idxstarakses.com"), read 2026-12-10. JUDGEMENT: the domain no
  longer belongs to the company. Status of the company: not known.
- Not the same as Breezm (Korean 3D-printed custom glasses, run by Coptiq): no tie found
  by me (one search). Breezm is noted under Topology below.

### Rendered Fits: clothing, not glasses

- COMPANY, [renderedfits.com](https://renderedfits.com/), read 2026-12-10: "Virtual try-on
  and size recommendations for fashion brands on Shopify"; "optional AI virtual try-on
  from one selfie"; plans "Starter $39 / Growth $99 / Complete $349 per month ...
  Enterprise $999". Reviews quoted on its page are clothing shops.
- JUDGEMENT: not a glasses try-on company. It was on a list of Fittingbox "alternatives"
  only because list sites group all try-on tools together.

### Ecom Design Lab: AI fashion photos; own site did not answer

- `ecomdesignlab.ai` did not answer (connection timed out, 2026-12-10). Not read.
- Search-result summaries (NOT VERIFIED): founded 2025, Germany; "AI-powered application
  designed to create model shots from products instantly, primarily for fashion brands";
  try-on is from an uploaded selfie, not live.
- JUDGEMENT: not a live glasses try-on company.

### Acep TryLive (France)

- Owner: the Acep group, Paris (88 rue Jouffroy d'Abbans). "Acep Trylive belongs to the
  Acep group, n° 1 in augmented reality simulation and measurement of lenses" (its claim).
  COMPANY, [about](https://www.aceptrylive.com/about-us/), read 2026-12-10. Founded 1994
  per directory listings (search results only, NOT VERIFIED). Funding: not found by me.
- Kind: eyewear specialist, sold to opticians.
- What it does (COMPANY, [home](https://www.aceptrylive.com/) and
  [TryLive Web](https://www.aceptrylive.com/trylive-web/)): "TryLive Web", live try-on on
  the shop's website, works on phones "without downloading any application", "HTML5 web
  technology"; "TryLive POP" for try-on at home; "Smart Media" (digital signage in the
  shop); "TRYLooK": a try-on sent "by SMS or newsletters" so the customer takes a selfie
  with new frames. Japanese version of the site exists.
- Face tracking: a case study on Visage Technologies' site says Acep used Visage's face
  tracking (search-result summary; Visage's page failed to load for me, SSL error, so
  NOT VERIFIED).
- Demo URL: `https://www.aceptrylive.com/online-demo/` (link in its menu; not opened).
- Price, clients, reviews: none public; not found by me.
- Site age: footer "Copyright 2023"; favicon files dated 2019. JUDGEMENT: a site not
  updated for some years.
- JUDGEMENT, to learn: an old French player that sells try-on as a side tool to its lens
  measurement business for opticians. Like Ditar, it shows try-on is often bundled into
  the optician's lens sale, not sold alone.

### Smart Mirror by ABS: an Acep product, not a separate company

- Search-result summaries of trade press (NOT VERIFIED; pages not opened): the "Smart
  Mirror" is made by ACEP and sold in the USA and Canada through "a wholly-owned
  subsidiary, ABS, Inc., in Miami"; started as a desktop camera-and-screen in shops (2004),
  later an iPad version that measures pupil distance, fitting height, frame tilt, wrap and
  vertex distance, and simulates multifocal lenses. A Vision Monday "EyeVote" title names
  "Smart Mirror by Acep" for contactless dispensing.
- JUDGEMENT: an in-store measuring and frame-photo tool of the Acep group (above), not a
  live online try-on.

### Luna: its try-on is now Fittingbox's

- COMPANY, Fittingbox, [Luna page](https://fittingbox.com/en/glasses-virtual-try-on/luna-virtual-try-on),
  read 2026-12-10: "Luna Virtual Try-On Solution is now part of Fittingbox product offer".
  Luna's try-on was Ditto's (see Ditto above). Luna Solutions itself (Salt Lake City, Tel
  Aviv; prescription, fulfilment) still exists; its own site not read.
- The page is Fittingbox's offer to Luna's old clients and shows how Fittingbox sells
  (business side; its technology is for the lead):
  - Four bundles: "Starter (Core Features)", "Basic (+1 module)", "Essential (+3
    modules)", "All Stars (+5 modules)". No prices shown.
  - Paid modules include: frame database ("140k+ digital frames representing 1.200+
    brands"), Frame Removal, Lens Simulator, PD Measurement, Face Shape, "Recorded Mode
    (coming soon)", "Premium Positioning: A more accurate positioning of the temples of
    the frame when the face moves", "Premium Hosting: A faster connection thanks to
    hosting in Europe / Asia Pacific / North America".
  - Size: "Size Guarantee" based on one of three: "General Pupillary Distance average
    statistics (default option)", "Gender based Pupillary Distance average statistics",
    or "Pupillary Distance to enter".
  - Speed claim: "see glasses on the user's face under 400 milliseconds".
  - Results claimed: "x3 eCommerce conversion rate *based on Fielmann's A/B testing";
    "x5 More likely to visit a store ... *based on Transitions"; "40% ... usage rate
    *based on Le Petit Lunetier's case study".
- JUDGEMENT, to learn: at Fittingbox, better temple placement when the head moves and a
  faster server near the user are sold as extras, and by default the frame size on the
  face comes from an average pupil distance, not from the shopper's own face. A product
  that gives correct size, good temple placement and a near server to everyone, by
  default, beats Fittingbox's base offer on the owner's own five points.

### TRYME: not found as a company

- Searched: "TRYME virtual try-on glasses company", "TRYME eyewear try-on optician
  software pupillary distance". Found only: a Perfect Corp blog (a rival vendor, BLOG)
  that lists "TRYME" among 11 try-on services; it says TRYME detects the face after
  camera permission and lets the shopper enter pupil distance or skip it (search-result
  summary; the blog not opened). Similar names that are different products: "TryOnMe
  Glasses" (Shopify app), "TryMe – Virtual Try-On" (Shopify, photo-based), "TRYO" (iPhone).
- Own site, owner, price: not found by me.

### Fitting Monster: not found

- Searched: "Fitting Monster glasses virtual try-on", and together with Lurma and Ideofit.
  No page about it found. Its only source is the market report named in `docs/03`.
  JUDGEMENT: the name may be wrong in that report, or the company very small.

### VirTry (DMR Co., Ltd)

- COMPANY, [App Store](https://apps.apple.com/us/app/id1225120657), read 2026-12-10:
  "VirTry - 3D Fitting of Glasses" by DMR Co., Ltd; "Only for iPhone"; free; glasses,
  sunglasses (and, per Visage's case study title, headphones); 3.2 from 42 ratings; still
  updated (3.2 in August 2025, 3.3 "Sep 17"). August 2019 added a PD feature "which lets 3D
  item to show at more accurate scale to your face size". A Korean App Store page exists;
  country of DMR not confirmed by me.
- Face tracking: Visage Technologies' FaceTrack, per Visage's case study title "VirTry: A
  virtual fitting room for glasses and headphones" (search result; Visage's site failed
  for me with an SSL error).
- Reviews (POST, same page): "When I tried the glasses they were too small and smaller
  then if they were in real life"; "some of the glasses are just way too small" (2021);
  "could be sooo much better if there were more choices" (2019); positive: "you can see
  the glasses from all sides and angles, it isn't just sticking a picture of glasses over
  a picture of your face" (2018).
- JUDGEMENT, to learn: the commonest user complaint in consumer apps is wrong size
  (glasses too small). Scale from the shopper's real face, without a card, is a core
  need, not an extra.

### Lurma Optic, Araya, Ideofit: not found

- Searched each name with "virtual try-on", "glasses", "eyewear", and together, and
  Visage Technologies' case-study list (the source of several names on the list). No page
  about any of them found by me. They came from list articles only (`docs/03`).

### Topology (USA): custom-fit glasses from a phone face scan, now also sold to shops

- Country, founded, funding: San Francisco; founded 2013; "Total Raised $18M", "Last
  Raised $450K | 4 yrs ago". Aggregator, [CB Insights](https://www.cbinsights.com/company/topology-eyewear),
  read 2026-12-10. Seed: "about $4 million in initial seed capital from the founder of OPI
  nail polish, George Schaeffer"; founder Eric Varady. PRESS,
  [TechCrunch, 2 October 2017](https://techcrunch.com/2017/10/02/topology-lets-you-try-before-you-buy-glasses-using-ar-in-an-app/), read 2026-12-10.
- Own site `topologyeyewear.com`: failed with an SSL error both for my script and for
  WebFetch (2026-12-10). Not read.
- Kind: started as a seller of its own custom-made glasses; now also a platform for
  shops. Its app text: "Topology, the leading provider of augmented reality and optical
  measurements technology in the eyewear market ... This is Topology's Touchless Optical
  Platform"; results "viewable on the retailer's e-commerce website or on our retail iPad
  app". COMPANY, [App Store, "3-D Face Scan" by Bespoke, Inc.](https://apps.apple.com/app/id1110119242),
  read 2026-12-10.
- What it does (COMPANY, same page): "Device with FaceID required"; a 3D scan with the
  iPhone's FaceID depth sensor; algorithms "extract all your facial measurements, compare
  them against a growing database of branded eyewear products, and return the subset that
  are perfectly-tailored to you"; also measures "all necessary 3D optical measurements"
  for strong prescriptions and progressive lenses. 2017: frames were made to fit each face,
  "start at $495 and go upward to $800" (PRESS, TechCrunch 2017).
- App rating: 4.4 from 712 ratings; last listed version 7.20.0, 14 October 2025, "Adds
  support for iPhone 17 and iPhone Air". Reviews: "the opticians were never able to fit
  the glasses to my face correctly" (praise for Topology); "The app appeared to freeze up
  and displayed the message 'Uploading Face Scan'" (a failure). POST, same page.
- JUDGEMENT, to learn: the only player here that measures the face in true 3D (depth
  sensor), so size and fit are real, not guessed. But it needs an iPhone with FaceID, which
  most shoppers in many markets do not have. It moved from selling glasses to selling its
  measuring to shops.
- Related, not checked in depth: Breezm (South Korea, run by Coptiq; 3D-printed custom
  glasses from a 3D face scan in its own shops; a New York store), per search-result
  summaries of 3DPrint.com and ZDNet Korea (NOT VERIFIED). Materialise "Eyewear Fitting
  Suite" (Belgium) and HEADRIX (an iPhone app, "Eyewear made for you") appeared in searches;
  not read.

### Rounz (South Korea): an eyewear shop app built around live try-on

- Owner and funding: subsidiary of ESTsoft (a listed Korean software firm). "Series A
  bridge" of ₩5 billion in November 2022, three years after its 2019 Series A; total raised
  "100억원" (₩10 billion, about $7 to 8 million); investors ESTsoft, an IGIS KOSDAQ venture
  fund, Samsung Securities. PRESS, [MTN, 7 November 2022](https://news.mtn.co.kr/news-detail/2022110709322675930), read 2026-12-10.
  The 2019 Series A (₩5 billion; Smilegate Investment, KDB Capital) is from search-result
  summaries only (NOT VERIFIED).
- Kind: a retailer, not a supplier: "실시간 가상피팅 아이웨어 커머스 기업" (a real-time virtual
  fitting eyewear commerce company). It sells frames through its app; and since 2022 a B2B
  service to optical shops: "8개월 만에 전국 430곳 이상의 안경원과 계약" (contracts with more
  than 430 optical shops in 8 months). Cumulative sales "누적 매출 250억원" (over ₩25
  billion) through the app. Apple Korea's site featured it as an AR example in 2021.
  PRESS, same article.
- Later (search-result summaries, NOT VERIFIED): 700 partner optical shops by 2024 and a
  franchise business; "AI 안경사" (AI optician) recommendation in 2023; in Korea,
  prescription lenses must be fitted in an offline optical shop, so the app sells frames
  and sends the shopper to a partner shop for lenses.
- App: "라운즈 - 실시간 가상피팅 안경/선글라스 쇼핑앱" (iOS). The App Store refused my
  reader at this point (HTTP 429, rate limit); not read.
- JUDGEMENT, to learn: the clearest case found of live try-on used as the core of a shop,
  not as a plugin, and it grew by linking online try-on to offline optical shops. Rules
  on who may fit lenses shape the business more than the try-on quality.

### Smart Engineer (Japan): makes glasses 3D for Amazon's own try-on

- PRESS, [Netshop Impress, 20 June 2025](https://netshop.impress.co.jp/node/14281), read
  2026-12-10: Zoff (Intermestic) added virtual try-on to some products in its Amazon
  store; it shows glasses on the face "リアルタイムで" (in real time) on Amazon's product
  page; "スマートフォン・タブレット端末からのみ利用可能" (only from smartphones and tablets); it
  uses "スマートエンジニアが提供するAmazonサイトでのバーチャル試着ソリューション".
- A press-release headline (search result, NOT VERIFIED) calls it Smart Group's "Amazon
  認定ソリューション" and says it is one of three Amazon-certified providers in the world that
  do everything from 3D model making to AR.
- JUDGEMENT: Smart Engineer is a 3D content maker for Amazon's own eyewear try-on, not an
  engine of its own. The point that matters: Amazon itself runs live glasses try-on on
  product pages, fed by certified 3D makers (Fittingbox's footwear arm also says it is
  "certified by Amazon"). Amazon is a try-on platform rival to check (outside my list).

### Small glasses try-on apps on the Shopify App Store

Found by one search on 2026-12-10; each listing read with `scripts/r1-shopify-eyewear-apps.py`
(copies in `work/pages/apps.shopify.com/r1-shopify-<slug>.txt`). All COMPANY (their own
listing) except reviews (POST). Prices are shown by Shopify in INR at "1 INR = 0.0108
USD"; the dollar figures are that rate applied by my script line, rounded.

| App (maker) | Launched on Shopify | Rating | What it says it does | Price a month |
|---|---|---|---|---|
| Jeeliz Live Virtual Try-On (Jeeliz, France) | 11 Aug 2025 | 5.0 (2) | live; "automatically digitalize your glasses ... from your product pictures"; "matching the lighting on the glasses with the lighting on the user's face"; "Fully on-device" | free (3 frames), ~$39 (40), ~$99 (200), ~$199 (500) |
| Virtual Try Glasses (NerdWare Tech) | 28 Aug 2024 | 4.0 (1) | live; shopper can "adjust fitting and positioning" by hand; 2D pictures on cheaper plans, 3D only from ~$80 | free (5 products, 2D only), ~$40, ~$80, ~$120 |
| Stillsweb Eyewear VirtualTryOn (Stillsweb Technologies Private Limited, India) | 26 Oct 2026 | none yet | live; "AI-powered face detection and landmark tracking" | ~$39 (30 frames, 1,000 sessions), ~$89, ~$199 (unlimited) |
| GlassFace Try-On (Lingquay) | 2 Dec 2026 | none yet | live, phone camera; "each frame appears on their face at its real width"; slide glasses down the nose or up onto the head; "no face images are uploaded" | free (5 frames), ~$29 (50), ~$69 (300), ~$149 (unlimited) |
| LessLens: Glasses Try-On (LessLens Inc.) | 7 Dec 2026 | none yet | live or photo, browser; "We make 3D models of your frames; you approve each one before you pay for it" | ~$99 (50 frames, 10 models), ~$199, ~$399; "More new frames: $39 each", "Each additional color: $9" |
| TryOnMe Glasses by AI (Akeans LLC) | 29 Jul 2025 | none yet | live, "real-time face tracking and photo capture"; "2 glasses per product" on the cheapest plan | ~$30 (100 products), ~$50, ~$70 (unlimited) |
| Eye Fit (Touchtry) | 21 Nov 2025 | none yet | live AR; merchant uploads eyewear 3D models | ~$199 (300 SKUs, 20,000 AR views), ~$349, ~$648 |
| AI Frame (AI Frame) | 22 Aug 2025 | 5.0 (44) | sizing + try-on for all categories (clothes, shoes, eyewear, jewellery...); "AI-labeled renders": generated images, not live | free (10 try-ons), ~$20 (80 try-ons), ~$60, ~$200; extra try-ons $0.12 to $0.16 each |
| TryOnMe Glasses Eyewear Try On (NexusMedia) | n/a | n/a | "This app is not currently available on the Shopify App Store" | n/a |
| Geenee Glasses Virtual Try-On (Geenee Inc.) | n/a | n/a | "This app is not currently available on the Shopify App Store" | n/a |

JUDGEMENT on this group:

- The bottom of the market is crowded and new: four of these apps launched in the last
  three months of 2026, at $29 to $99 a month, all "live". Price alone is not a gap.
- Almost none has reviews. Fittingbox (13 reviews) and Auglio (20) are the most-reviewed
  glasses-only apps I found (AI Frame has 44, but sells all categories). JUDGEMENT: few
  glasses shops on Shopify pay for try-on; the money is in large retailers.
- Two apps have already left the App Store (NexusMedia, Geenee): small try-on apps die.
- What the newest ones copy: 3D from product photos, true width on the face, no upload
  of the face (privacy), and charging per 3D frame ($39 at LessLens, $35 at Auglio).

### Jeeliz (France): the company behind the "free" widget

- Owner: "Jeeliz is a registered trademark of WebAR.rocks (SPACEGOO SARL)", Palaiseau,
  France. COMPANY, [jeeliz.com](https://jeeliz.com/), read 2026-12-10. Funding: not found
  by me (not searched far; small firm).
- Kind: eyewear specialist; the same people make the WebAR.rocks face library (see free
  code below).
- What it does (COMPANY): live web try-on; "We rely on generative artificial intelligence
  to automatically create a detailed 3D model of glasses from your product page
  pictures"; needs "A picture of the glasses taken from the front ... A picture of the
  glasses taken from the side", "Or: Only one picture ... in 3/4 profile view"; "We apply
  the same lighting to the glasses as to the face"; "Integrate Jeeliz with a single code
  snippet in under an hour"; "No credit or powered by mention is imposed".
- Speed claim (its claim): "Our solution is 3 times lighter, so faster to load than
  competitors". Its old widget's README: "lightweight (2.1MB transferred for the demo
  including 3D models)".
- Price (COMPANY): Starter "$299 / month, 150 active products, 10000 monthly Virtual
  Try-On sessions"; Advanced "$499 / month, 500 active products, 100000 monthly"
  sessions; Business by quote; "no installation or setup fee", "no commitment period",
  "1 month free trial". On Shopify it is cheaper (free to about $199, see the Shopify
  table).
- Clients: Oliver Goldsmith (its home page); the old widget lists Lensway, Jean Paul
  Gaultier, Pardon!, Zeelool.
- Demo: "Try Our Live Demo Now" on jeeliz.com (link not followed).
- JUDGEMENT, to learn: Jeeliz has the same idea as Auglio and GlassOn (3D from 1 or 2
  product photos, no manual work) and adds "scrape the photos from the shop's own product
  page", so a whole catalogue goes live with one code snippet. That is the bar for
  onboarding speed.

## Free and open-source code

Read 2026-12-10. Dates of last change come from GitHub's commit feed (`commits.atom`),
read by the script. "Licence" is what the project's own page says.

### Jeeliz glasses try-on widget (jeeliz/jeelizGlassesVTOWidget)

- Licence: "Jeeliz VTO commercial software license". It is NOT open source, though the
  code is public. A search-result summary called it "Apache 2.0"; the project's own page
  says otherwise. COMPANY, [GitHub](https://github.com/jeeliz/jeelizGlassesVTOWidget).
- Status: the page says "WARNING: This repository (Jeeliz VTO widget) is for our legacy
  solution". Still touched: last commits 9 December 2026 ("auto commit") and 8 July 2026
  ("[FIX] DevicepixelRatio issue"). 330 stars, 56 commits.
- What it does (its README): live web try-on; "light reconstruction (ambient +
  directionnal)"; "very robust to: lighting conditions (back light, side light), facial
  variations (bearded people, hair partially covering the face, ...)"; iOS, Android,
  desktop; "physically based rendering (PBR), raytraced shadows"; frames come from Jeeliz's
  own server ("GlassesDB"), so the widget depends on Jeeliz's service.
- Needs: WebGL2, or WebGL1 with float textures; HTTPS ("It won't work at all with
  unsecure HTTP").
- Its own admissions (README): "it is normal that the GPU is running at 100%"; "The closer
  we are to this maximum value [7 detection loops per frame], the less latency we will
  observe"; on the Zeelool shop "They are still using a deprecated version of the viewer
  so the tracking jitters a bit"; on Lensway "the rendering is very simplified (no
  lenses, no shadows, no too shiny reflections)".
- Its commit messages show where the hard work is (COMPANY, commit feed): "[QUAL]
  Rollback neural net (less responsive but more stable)"; "[QUAL] Upgrade neural network.
  Less lag for head translation movements"; "[QUAL] Improve pose computation when looking
  down + rotate head right"; "[FIX] Resize brings jittering bug"; "[FIX] Z-fighting
  artifact because of Depth Buffer precision issue"; "Improve pose computation for large
  head rotation angles".
- Demo: the README links live shop pages (Lensway, Jean Paul Gaultier, Pardon!, Zeelool).
- JUDGEMENT: the core trade-off of every live try-on is written in these commits: steady
  frames (smoothing) against lag (responsiveness), and pose when the head looks down or
  turns far. Our product must measure both, not pick one by feel.

### WebAR.rocks.face (WebAR-rocks/WebAR.rocks.face)

- Licence: "This code is released under MIT Software license" (a commit "[DOC]
  Relicense" on 13 November 2025). COMPANY, [GitHub](https://github.com/WebAR-rocks/WebAR.rocks.face).
- Status: last commit 15 November 2025; 130 stars, 117 commits; same author as Jeeliz.
  JUDGEMENT: maintained, but slowly.
- What it does: face detection, tracking and landmarks in the browser with WebGL; "All is
  done on the client-side"; demos for glasses, earrings, hats, necklaces, makeup; React
  Three Fiber demos; up to 8 faces. No 3D engine inside.
- Its own words on limits: "The output of the neural network is always noisy, so we need
  to stabilize it using a floating average to avoid shaking artifacts"; when "the user is
  moving quickly, rotating the head or when the detection is bad ... we favor responsivity
  against stabilization"; "There is still a balance between the number of detected
  keypoints and the accuracy"; "The accuracy is adaptative: the best is the hardware, the
  more detections are processed per second"; the network file "is quite heavy".
- Not in it: lenses, shadows, frame scale from the real face, 3D frames.
- Used by (its README): Jam.gg, Kinder's Applaydu app, Franky's hat.

### glassarview (lastcode802/glassarview)

- What it is: a React wrapper of the Jeeliz widget; same feature text; frames "stored on
  the Jeeliz GlassesDB"; own models must be converted "to a proprietary JSON file" with
  Jeeliz Glasses Studio. COMPANY, [GitHub](https://github.com/lastcode802/glassarview).
- Licence: none shown on the GitHub page; npm package said to be ISC (search-result
  summary, NOT VERIFIED). It wraps Jeeliz's commercial widget, so the ISC label would not
  free the core.
- Status: last commit 7 November 2022 (version 0.1.6); 23 stars. Abandoned.

### Virtual-Glasses-Try-on (bensonruan)

- Three.js + TensorFlow.js Facemesh; places a 3D glasses model on a few face points
  ("Middle between Eyes : 168" etc.); live demo on the author's blog. 63 stars, 9 commits.
  No licence shown on the page (so, by default, no right to reuse). Its commit feed failed
  with a DNS error; last date not read. COMPANY, [GitHub](https://github.com/bensonruan/Virtual-Glasses-Try-on).
- JUDGEMENT: a weekend demo, not a base for a product.

### Google MediaPipe Face Landmarker

- Licence: the MediaPipe code is "Apache-2.0 license"; 38.1k stars. COMPANY,
  [GitHub](https://github.com/google-ai-edge/mediapipe). Guide page "Last updated
  2026-12-03 UTC". COMPANY, [guide](https://ai.google.dev/edge/mediapipe/solutions/vision/face_landmarker).
- What it gives: "478 3D facial landmarks per face normalized by image width and height,
  with z depth scaled like x relative to the center of the head"; "52 facial expression
  coefficients"; an optional "4×4" "face pose transformation matrix"; Web, Android, iOS,
  Python, Flutter; GPU option; a live-stream mode that "drops incoming frames when busy so
  results stay current with low latency". Model inputs: face detector 128 x 128, landmarker
  256 x 256, float 16.
- What it does not give: frames, rendering, lenses, shadows, occlusion of the temple behind
  the ear, or real size in millimetres (landmarks are normalized to the image).
- JUDGEMENT: maintained by Google, free, runs on the device: the obvious tracking base.
  Everything that makes a try-on good (3D frames, scale, rendering, occlusion) must be
  built on top.

### TensorFlow.js face-landmarks-detection

- It now offers one model, MediaPipe FaceMesh: "each face contains 478 keypoints", with a
  `runtime: 'mediapipe'` or `'tfjs'` choice. COMPANY,
  [GitHub tfjs-models](https://github.com/tensorflow/tfjs-models/tree/master/face-landmarks-detection).
- JUDGEMENT: the same Google model as above in a TensorFlow.js package; nothing extra for
  glasses.

### Research code

- GlassesGB (arXiv 2601.17088, 23 January 2026): "Controllable 2D GAN-Based Eyewear
  Personalization for 3D Gaussian Blendshapes Head Avatars". It designs eyewear on 3D head
  avatars; not live camera try-on. COMPANY (arXiv),
  [abstract](https://arxiv.org/abs/2601.17088). Code: a search summary says it is on the
  project page (NOT VERIFIED).
- Eurographics CGVC 2024 paper on glasses try-on mixing NeRFs and surfaces, "real-time
  performance on consumer-grade hardware" (search-result summary); the PDF failed for me
  with an SSL error. NOT VERIFIED.
- No open-source project found by me that has a whole live glasses try-on with
  real scale, lenses, shadows and the temple hidden behind the ear.

## What a retailer using this kind of try-on admits: Zenni

Zenni's try-on was built with Ditto (Zenni's own blog, in `docs/03`); Fittingbox now owns
Ditto and names Zenni as a client. Zenni's help page is the clearest list of limits I
found. COMPANY (the retailer), [Zenni help, Virtual Try-On](https://www.zennioptical.com/help/frames-fitting/virtual-try-on),
read 2026-12-10:

- Scale needs the shopper's own number: "To guarantee that your glasses are accurately
  scaled to your face, please enter your Pupillary Distance (PD)".
- Measuring it needs a card: "hold a credit card-sized card against your forehead for
  reference".
- Fit is not promised: "Does Virtual Try-On guarantee the glasses will fit? While our 3D
  Virtual Try-On is excellent for finding your perfect style, we recommend checking the
  frame measurements"; "the Virtual Try-On representation may vary".
- Conditions it needs: "a well-lit area with a simple background"; "tuck your hair behind
  your ears"; "making sure your entire face fits within the frame"; "We recommend using
  Mozilla Firefox or Google Chrome".
- Privacy: "Your Try-On photos and videos are stored locally in your browser's cache".

JUDGEMENT: each of these is a place where today's best-known engine fails: scale without
a card, light, busy background, hair over the ears, some browsers.

## What shoppers and shops say, across products

- Wrong size is the commonest shopper complaint I found: VirTry "too small and smaller
  then if they were in real life"; Zenni's own help page tells shoppers scale is only
  right after entering pupil distance; Fittingbox's default scale is an average pupil
  distance (its Luna page).
- Shops' complaints are about the service, not the picture: try-on vanishing from
  products and 3D files withheld (Auglio, Ottika Canada); days of waiting for a human to
  check a 3D model (GlassOn, Klaroptix); "sometimes work, sometimes can not work" (Auglio,
  2018).
- Consumer apps crash or stall: GlassOn's old app "crashes about every other time";
  Topology's app "appeared to freeze up ... 'Uploading Face Scan'".
- Reddit: my search tool is not allowed to search reddit.com (it returned an error), and
  general searches found no r/glasses thread. Quora: no thread found. LinkedIn and X: not
  searched; they need a login.

## Other names found, not checked in depth

- Cosium (France, optician software): a Visage Technologies case study is titled
  "Cosium: Virtual eyewear try-on for an omnichannel shopping experience" (search result).
- Webkul (India, e-commerce extensions): "AI Glasses Try-On with Real-Time PD
  Measurement" (its blog) and a Magento "glass sunglass virtual try on" module (search
  results).
- Glassic (Bangalore): an eyewear brand with webcam 3D try-on (search result).
- Yoface (Brazil): 3D-printed glasses with an AI virtual try-on (search result, December
  2024 article).
- Breezm (South Korea), Materialise Eyewear Fitting Suite (Belgium), HEADRIX: custom-fit
  frames from a face scan (search results).
- Eyekandy (UK): AR shopping platform; in 2018 added face tracking for sunglasses (search
  result; a PR Newswire release). Not an eyewear specialist.
- Standard Measure Technologies: no eyewear link found.

## What I could not check, and why

- Demos: none tested by me with a camera (by the brief; the lead tests them).
- Sites that refused or failed (each recorded in `logs/fetch-log.csv`; no other route
  tried, except WebFetch once for Topology):
  - G2 (Fittingbox reviews): HTTP 403, "Please enable JS".
  - Trustpilot (Auglio): its robots.txt disallows my reader.
  - Wikipedia (Ditto): HTTP 429, "We suspect this request is automated".
  - SourceForge (Glazfit): HTTP 403, bot check.
  - glazfit.com: HTTP 403.
  - blueprint-lab.com: Cloudflare block page naming another site.
  - ecomdesignlab.ai: connection timed out.
  - visagetechnologies.com, topologyeyewear.com, diglib.eg.org: SSL error
    ("WRONG_VERSION_NUMBER"); Topology also failed through WebFetch.
  - trylive.com: connection reset (the company's other site, aceptrylive.com, worked).
  - Apple App Store: HTTP 429 at my 4th request (Rounz app); not tried again.
  - GitHub commit feed of bensonruan's repo: DNS error.
  - Reddit: my search tool may not search reddit.com. LinkedIn and X: not read (login).
    Quora: no thread found.
- Not found by me at all: TRYME, Fitting Monster, Lurma Optic, Araya, Ideofit (searched
  each name with try-on words, and together).
- Funding: Fittingbox's total differs by aggregator ($2.9M, $3.6M, $7.2M); French
  registry filings (Pappers, Infogreffe) not read. Revenue €9.7M (2022) not verified.
- Prices for big retailers: Fittingbox, GlassOn, Ditar, Acep give quotes only.
- China: three searches in Chinese returned only Perfect Corp pages; no Chinese glasses
  try-on specialist found by me. Chinese company databases (Tianyancha, 36Kr) not
  searched. Japan: only Smart Engineer found. Latin America: only Yoface found.
- Not opened: Lookable's and TryItOn's own sites (both are shops), Luna Solutions' site,
  the Perfect Corp blog that names TRYME, Amazon's own glasses try-on (outside my list).
- Glazfit's link to 3DLOOK: not found.

## Five findings that matter most for building a better product

JUDGEMENT, each built on the evidence above.

1. Real size on the face is the weak point everywhere. Fittingbox's default scale is "General
   Pupillary Distance average statistics"; Zenni says scale is only right after the
   shopper enters pupil distance, measured with "a credit card-sized card against your
   forehead"; VirTry users say glasses look "too small"; Auglio's own figure is "±1.5 mm
   in 91% of cases". Only Topology measures true 3D, and it needs an iPhone with FaceID.
2. The fight is over 3D frames, not only tracking. Fittingbox has the biggest library
   (140k+ to 155k+ frames, 88,000 new a year) and is owned partly by its biggest
   customers (Fielmann, JINS). Every challenger answers with 3D from 1 or 2 product photos
   (Auglio, GlassOn, Jeeliz, LessLens), charged $35 to $39 a frame or bundled; GlassOn
   still has a human check each model (days of delay).
3. Fittingbox sells as paid extras the things the owner's five words are about: better
   temple placement when the head moves ("Premium Positioning"), a nearer server
   ("Premium Hosting"), frame removal, lens simulation, pupil distance. Giving these to
   every shop by default is a clear way to beat its base offer.
4. What shops complain about is reliability of the service, not the picture: try-on
   silently disappearing from products, live mode failing without SSL or a side photo,
   3D files withheld, support staff changing; two of the ten Shopify glasses try-on listings I
   read say the app "is not currently available on the Shopify App Store".
5. No complete free glasses try-on exists. The Jeeliz widget is a commercial licence and
   "legacy"; glassarview was abandoned in 2022; WebAR.rocks.face (MIT) and Google
   MediaPipe Face Landmarker (Apache-2.0, 478 landmarks, pose matrix, updated 3 December
   2026) give tracking only: no millimetre scale, no frame rendering, no lenses, no
   temple hidden behind the ear. Jeeliz's own commits show the core trade-off to measure:
   steady frames against lag, and pose when looking down or turning far.

Also seen: try-on is often sold inside the optician's lens and measuring tools (Acep,
Ditar, Topology), and the one shop built on live try-on (Rounz) grew by linking it to
430 to 700 offline optical shops. Amazon runs its own live glasses try-on on product
pages, fed by certified 3D makers.
