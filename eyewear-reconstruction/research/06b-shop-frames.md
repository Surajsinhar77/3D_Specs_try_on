Status: FINISHED 22:37:46

# 06b. Shop frames: product photos + listed sizes (internal R&D test data)

Item 6b of the eyewear-reconstruction research. Started 2026-12-13 at 22:01:58 (clock read).
E: free at the start: 9,493,987,328 bytes (read 22:02:13).

## S. Summary

- **19 frames collected** (rule: at least 16, at most 24): **EyeBuyDirect 11, Zenni Optical 8**. All are
  first-scope by the rule in R2, checked by LOOKING at every photo: eyeglasses, full-rim, opaque solid
  front (17 black, 1 dark charcoal listed "Black", 1 burgundy), plastic or acetate. 108 photos and
  19 `sizes.json` files, 10,222,096 bytes, in `data/shop-frames/<shop>/<frame-id>/`. No photo shows a
  person (the shops' model photos were never downloaded).
- **Use: internal R&D testing only** (owner's decision 2026-12-13, 22:01). The shops' terms forbid
  copying and commercial use (item 6, N16); never ship, share or show these photos in a report.
- **Views (SEEN):** all 19 have front, side and three-quarter (19 of 19 have front + side +
  three-quarter). EyeBuyDirect's 11 also have an inside view (from behind, a little above). **No frame
  has a top view: 0 of 19 have front + side + three-quarter + top.** Zenni's 8 also have a tinted-lens
  front and try-on cut-outs (front and three-quarter with transparent background: ready-made masks,
  retouched by the shop, not truth); one Zenni frame has an extra close-up from behind.
- **Shapes:** rectangle 6, square 5, round 4, cat-eye 2 (quota about 3: one Zenni cat-eye could not be
  downloaded, K10), other 2 (an aviator-shaped plastic and an oval). Lens width 47 to 58 mm: 8 frames at
  50 or less, 9 at 53 or more.
- **Sizes listed (SOURCE, whole mm):** for all 19: lens width, bridge, temple length, lens height,
  total front width, weight (g), material, shape, rim type. EyeBuyDirect calls the temple "Arm Width"
  and the front width "Total Width"; Zenni calls it "Frame Width" and also gives inches. The temple
  print in EyeBuyDirect's side photos repeats the size (e.g. "BRISTOL 54□19 140").
- **What the sizes can judge:** errors down to about 1 mm, not ±0.5 mm (whole mm; ISO 12870 allows
  ±0.5 mm per frame; JUDGEMENT, one-fifth rule). The ±0.5 mm proof still needs a caliper.
- **Pixels:** EyeBuyDirect 2400x1200 JPEG (60 to 170 KB each). Zenni 1200 px wide JPEGs, only
  about 310 to 520 px high and 11 to 23 KB (heavily compressed; in the front view about 0.11 mm per
  pixel, JUDGEMENT from the frame filling about 1100 of 1200 px for about 125 mm); the try-on layers
  are 1600 px wide.
- **Problems:** no top views anywhere; studio cameras are unknown (no calibration, no scale object; the
  photos are retouched, with soft shadows, and Zenni's are small); the same shop draws all its frames
  the same way, so a method could fit the studio style. Plain requests to EyeBuyDirect are refused
  (HTTP 403), so pages were read in headless Chrome. Zenni's image host failed name lookups on and off
  (K10, K11). 7 picked frames failed the rule on looking and were dropped (K3, K4, K7, K8).
- **Downloaded:** 151 photo files, 14,567,779 bytes (the fetch log's 153 lines, 14,692,171 bytes,
  include 2 scratch test copies of one Ember photo, 30,374 + 94,018 bytes); page copies 78,835,541 bytes, of which 62,568,525
  are kept as evidence. In all about 93.5 MB of the 400 MB cap.

## R. The owner's decision and the choice rule (written BEFORE collecting, 22:02)

### R1. The owner's decision and its limits

- The owner decided at 22:01:11 (`docs/03-DECISIONS.md`, "Item 6, amended"): shop product pages
  (several real studio photos of one frame + its listed sizes) may be used FOR INTERNAL TESTING ONLY.
- Limits: the photos are never shipped, never shared, and never put into any report as pictures. They
  are used only inside this R&D to measure our own error. Each site's robots.txt is obeyed; no login,
  no cart, no personal details.
- This replaces, for internal R&D use only, item 6's verdict (`research/06-inventory.md` block N16):
  "NOT USABLE", because EyeBuyDirect's terms say "this license does not include any use of data mining,
  robots, or similar data gathering and extraction tools" and Zenni's terms say the Materials "are for
  your information and personal use only and not for commercial exploitation". Those terms still stand;
  the owner chose to use the pages internally anyway. Every file's line in `data/SOURCES.md` says so.
- What the listed sizes can judge: sizes are whole millimetres, and ISO 12870 allows ±0.5 mm per frame.
  So this data judges our errors down to about 1 mm, NOT ±0.5 mm (JUDGEMENT, one-fifth rule). The
  ±0.5 mm proof still needs a caliper later (item 7, tier 2).

### R2. The choice rule (fixed before the first product page was opened)

A frame is taken only if ALL of these hold, judged from the product page text AND from looking at the
saved photos:

1. Eyeglasses (clear demo lenses), not sunglasses, not sports, not kids' novelty.
2. Full-rim (the rim goes all the way round both lenses). Not semi-rimless, not browline, not rimless.
3. Opaque front: solid black or one solid colour. Not "clear", "crystal", "translucent", not
   tortoise or patterned, not two-tone with a clear part.
4. Rim at least about 2 mm wide: acetate or plastic (TR90 and similar), or thick metal. Thin wire
   metal is out.
5. Little wrap (normal flat-ish front).
6. The page lists at least lens width, bridge and temple length.
7. The page has at least 2 product photos of the frame alone (no person).

How frames are picked among those that pass (to avoid picking by eye for "easy" frames):
- Go through each shop's eyeglasses listing (filtered to full-rim / plastic / black or solid where the
  site offers filters) in the order the site shows them, and take the first frame of each shape still
  needed, until the quota is met.
- Shape quota over all shops (about 20 frames, at least 16, at most 24): rectangle about 6, square
  about 5, round about 4, cat-eye about 3, other (oval, geometric, aviator-shaped plastic) about 2.
  Mix of sizes: at least 4 frames with lens width 50 or less and at least 4 with 53 or more.
- One colour per model (the first opaque solid colour listed, black preferred).
- Shops: EyeBuyDirect and Zenni first, about half each; others (Firmoo, Vint & York, Lensabl) only if
  those two cannot give enough. At least 2 shops.
- At most about 25 product pages per shop.
- A frame is dropped after collection only if its photos, when looked at, break rules 2, 3 or 7; the
  reason is written in K.

### R3. How the rule was applied (written after collecting, 22:37)

- EyeBuyDirect: product records were read from the rendered listings `/eyeglasses`,
  `/eyeglasses/acetate`, `/eyeglasses/round` (and `/eyeglasses/cat-eye`, empty), filtered by the
  page's own attributes (full-rim; plastic/acetate) and colour name (solid; not clear, tortoise,
  floral, striped, gold, silver), then taken per shape in listing order. Not fully mechanical: where
  several passed, I preferred black and skipped brand frames (Ray-Ban, Oakley) and duplicate sizes of
  one model (JUDGEMENT).
- Zenni: product links were read from `/b/rectangle-glasses`, `/b/square-glasses`, `/b/round-glasses`,
  `/b/cat-eye-glasses` in page order. I kept only SKUs ending in "21" (Zenni's colour code that turned
  out to be black on every page read) and slugs without half-rim, rimless, sport, sunglass, then took
  them per shape in page order. The page's colour name and the photos then decided (K8, K9).
- 7 frames picked this way failed on looking and were replaced by the next in order (K3, K4, K7, K8).

## F. Frames

Each folder holds the photos and `sizes.json` (listed sizes exactly as the page gives them, page
copy path, clock time, and per photo: view label as SEEN, pixel size, bytes, SHA-256). Every photo
below was opened and looked at; none shows a person. Sizes: lens width, bridge, temple, lens height
B, total front width, all whole mm, as listed by the shop (SOURCE). EyeBuyDirect labels the temple
"Arm Width"; its "Total Width" is the front width.

### F1. EyeBuyDirect (11 frames, 44 photos, each 2400x1200 JPEG)

Views in every EyeBuyDirect frame (SEEN, same order in all 11): `_0` front, `_1` three-quarter
(front-left, temples open), `_2` side (left, near edge-on), `_3` inside (from behind and a little
above, temples open toward the camera). No top view is offered.

**F1.1 Aura, Jet Black.** 50□19-140; lens height 41; total width 128; acetate, 17 g; round; full-rim.
Folder `data/shop-frames/eyebuydirect/ebd-aura-jet-black-18089/`.

**F1.2 Bristol, Matte Black.** 54□19-140; lens height 39; total width 134; acetate, 20 g; rectangle;
full-rim. Folder `.../ebd-bristol-matte-black-13603/`.

**F1.3 Effect, Black.** 54□17-145; lens height 44; total width 132; acetate, 18 g; listed "Aviator"
(plastic double-bridge, square-ish lenses); full-rim. Folder `.../ebd-effect-black-22005/`.

**F1.4 Hubris, Matte Black.** 48□21-137; lens height 39; total width 124; plastic, 10 g; round;
full-rim. Front solid black; temples wood-pattern brown (SEEN). Folder `.../ebd-hubris-matte-black-19037/`.

**F1.5 Jasmine, Black.** 47□15-135; lens height 37; total width 123; "Acetate, Metal" (black acetate
front, gold metal temple cores, SEEN), 16 g; cat-eye; full-rim. Folder `.../ebd-jasmine-black-22401/`.

**F1.6 November, Matte Black.** 50□17-140; lens height 38; total width 130; plastic, 11 g; rectangle;
full-rim. Folder `.../ebd-november-matte-black-19161/`.

**F1.7 Romy, Black.** 49□22-150; lens height 41; total width 133; acetate, 29 g; square; full-rim,
thick rim. Folder `.../ebd-romy-black-21070/`.

**F1.8 Spencer, Black.** 58□17-148; lens height 44; total width 137; plastic, 12 g; rectangle;
full-rim. Looks matte charcoal / dark gray in the photos (SEEN), listed "Black". Folder
`.../ebd-spencer-black-21053/`.

**F1.9 Surrey, Burgundy.** 54□17-140; lens height 40; total width 126; acetate, 18 g; oval; full-rim
with thick flared end-pieces. Looks opaque (JUDGEMENT from the photos; the hinge pin shows faintly
near the hinge in `_3`). Folder `.../ebd-surrey-burgundy-23893/`.

**F1.10 Tower, Black.** 53□20-148; lens height 44; total width 131; acetate, 20 g; square; full-rim.
Folder `.../ebd-tower-black-20717/`.

**F1.11 Morla, Black.** 48□23-145; lens height 41; total width 128; acetate, 33 g; round; thick
full-rim, keyhole-like bridge. Added at 22:22 as the 4th round frame after Zenni's first round pick
(#1125221) failed the rule. Folder `.../ebd-morla-black-21868/`.

### F2. Zenni Optical (8 frames, 64 files)

Files in every Zenni frame (SEEN): `-eyeglasses-front-view.jpg` front, `-eyeglasses-side-view.jpg`
side (right side), `-eyeglasses-angle-view.jpg` three-quarter (front-left), each 1200 px wide (about
310 to 520 px high, 11 to 23 KB: small, heavily compressed); `-eyeglasses-tinted-view.jpg` the front
again with tinted demo lenses (other); and four try-on layers, 1600 px wide (other): `_frame.png`
(front cut-out, transparent background and lens openings, RGBA), `_angle_frame.png` (three-quarter
cut-out, RGBA), `_lens_arm.png` (lens outlines and far temples) and `_angle_lens.png` (lens outlines;
served as .png but the bytes are JPEG). No top view and no inside view are offered. The cut-outs are
ready-made frame masks for two views (JUDGEMENT: useful for the silhouette checks, but they are the
shop's own retouched masks, not ground truth).

Zenni lists, per frame: Size (S/M/L), Frame Width, Bridge width, Lens Width, Lens Height, Temple
Length (each "NN mm / N.N in"), Shape, Rim, Material, Weight. Zenni's "Frame Width" is the total
front width.

**F2.1 #2018921, Black (rectangle).** 54□17-146; lens height 38; frame width 124; plastic, 11 g;
full-rim. Folder `data/shop-frames/zenni/zenni-2018921/`.

**F2.2 #220421, Black (rectangle).** 52□17-146; lens height 37; frame width 125; plastic, 18 g;
full-rim, wayfarer-like. Folder `.../zenni-220421/`.

**F2.3 #2010621, Black (rectangle).** 56□16-140; lens height 37; frame width 133; plastic, 12 g;
full-rim, matte. Folder `.../zenni-2010621/`.

**F2.4 #125221, Black (square).** 50□20-147; lens height 40; frame width 126; plastic, 23 g; thick
full-rim, matte. Folder `.../zenni-125221/`.

**F2.5 #2030321, Black (square).** 57□16-147; lens height 49; frame width 130; plastic, 14 g;
full-rim; rim thinner than most here (about 2 mm, JUDGEMENT). `_angle_lens.png` missing (3 failed
tries, K11). Folder `.../zenni-2030321/`.

**F2.6 #4417721, Black (square).** 54□15-145; lens height 42; frame width 127; acetate, 22 g;
full-rim, glossy. Folder `.../zenni-4417721/`.

**F2.7 #4444921, Black (round).** 49□21-145; lens height 45; frame width 132; acetate, 18 g;
full-rim panto-round, gold metal hinges and pad arms (front acetate opaque). Has one more photo,
`4444921d.jpg` (close-up from behind on grey, 1200x772; nose pads and hinge). Folder
`.../zenni-4444921/`.

**F2.8 #2025621, Black (cat-eye).** 52□19-143; lens height 33; frame width 124; plastic, 13 g;
full-rim, narrow lenses. Folder `.../zenni-2025621/`.

## K. Skipped and why

(exact refusals; the lead copies these to `try-ON/docs/research/skipped-and-why.md`)

- **K1. EyeBuyDirect pages to a plain (non-browser) request: refused.** `https://www.eyebuydirect.com/eyeglasses`
  answered HTTP 403 "Access Denied ... You don't have permission to access" (22:03:08, project
  fetcher, plain mode). The same page loaded in headless Chrome (`--render`, 22:03:16, HTTP 200), so
  all EyeBuyDirect pages were read rendered. Its robots.txt (read 22:02:35 as a page) does not
  disallow `/eyeglasses/` or `/eyeglasses/frames/` for `*`; it disallows `/glasses/*`, `/api/*`,
  `/search?*` and others, none of which were fetched.
- **K2. robots.txt of www.eyebuydirect.com and www.zennioptical.com could not be read by the
  fetcher's robots reader** (HTTP 403, TimeoutError, URLError, ConnectionResetError on different
  tries); the fetcher then treats pages as allowed. I read both robots.txt files myself as pages
  (22:02:35 and 22:02:56) and kept to them by hand: no fetched path is disallowed for `*`. Zenni's
  disallows include `/glasses/Full*`, `/glasses/all/*`, `/productdetail/`, `/api/`, `/json/`; I used
  only `/`, `/b/...` listings and `/p/...` product pages. The image hosts `img.ebdcdn.com` and
  `static.zennioptical.com` answered robots.txt HTTP 404 (no rules), read by `dl_images.py`.
- **K3. EyeBuyDirect "The Beat", Burgundy (19459, 52□17-141): dropped after looking.** The photos show
  a see-through (translucent) burgundy plastic, which breaks rule R2.3 (opaque front). Its 4 photos
  were deleted at 22:20 and never entered SOURCES.md.
- **K4. Zenni #129521, "Black and Blue" (53□17-148): dropped after looking.** Black outside with a
  translucent blue inner layer (SEEN), which breaks R2.3. It was the first Zenni product page read
  (to learn the page layout), not one picked by the rule. Its 8 files (870,551 bytes) were deleted
  at 22:20 and never entered SOURCES.md.
- **K5. EyeBuyDirect `/eyeglasses/cat-eye`: no products found** in the rendered page (0 product
  records, 22:07:58). Cat-eye frames were found instead in the acetate listing (EyeBuyDirect's own
  attribute for them is "horn"; the product page says "Shape: Cat Eye").
- **K6. One EyeBuyDirect photo download failed once** (`pl8463_3.jpg`, URLError, about 22:16); the
  second try at 22:18 worked.
- **K7. EyeBuyDirect "Ember", Matte Black (18789): not taken.** First product page read, to learn the
  page layout. Its front photo (downloaded to scratch only, 22:04, deleted with `work/06b-tmp`) shows
  thin wire metal, which breaks R2.4.
- **K8. Zenni frames dropped after looking (rule R2.3 or R2.4), files deleted, never in SOURCES.md:**
  - #1125221 "Black" round (Sepulveda): thin stainless-steel wire, black and gold (R2.4, R2.3);
    8 files, 694,407 bytes, deleted 22:30.
  - #283621 "Black" cat-eye: black front over a clear (crystal) back layer, clear plastic seen in the
    side and angle views (R2.3); 8 files, 764,502 bytes, deleted 22:30.
  - #4412121 "Black" square: black front over an opaque red back layer, two-tone (R2.3 asks for one
    solid colour); 8 files, 988,743 bytes, deleted 22:30.
  - #4446221 "Jet Black" cat-eye: rhinestone clusters on the top corners (decorated, R2.3); 7 files,
    730,516 bytes, deleted 22:33.
- **K9. Zenni #126221 not downloaded:** its page names the colour "Black/White/Clear" (R2.3); page
  read 22:23, no photos fetched.
- **K10. Zenni #2044921 "Black" cat-eye (54□14-145, lens height 45): page read (22:33:11), photos
  NOT downloaded.** Three tries all failed at the image host's robots.txt (fetch log 22:33:39,
  22:33:56, 22:34:38): "URLError: <urlopen error [Errno 11001] getaddrinfo failed>" (this PC's name
  lookup failing for that host; the same host had worked at 22:31:32). Skipped by rule 25 after 3
  tries. So Zenni has 1 cat-eye and the whole set 2 cat-eyes (the rule's quota was about 3).
- **K11. Zenni `2030321_angle_lens.png` not downloaded:** try 1 URLError (22:24:50), try 2 stopped
  because the host's robots.txt failed with URLError (22:26:30), try 3 URLError (22:28:57). The frame
  keeps its 7 other files.
  Other single failures (283621_frame.png, 2025621_angle_lens.png, 4412121_frame.png,
  1125221_lens_arm.png, 4444921d.jpg) worked on the second or third try.
- **K12. No third shop was needed** (EyeBuyDirect and Zenni gave 19 frames); Firmoo, Vint & York and
  Lensabl were not visited.

## C. Clean-up

- E: free at the start: 9,493,987,328 bytes (22:02:13). At the end: 9,421,094,912 bytes (22:37:21).
  The difference (about 73 MB) is mostly the kept photos (10.2 MB) and kept page copies (62.6 MB).
- Deleted, all my own files:
  - `eyewear-reconstruction/work/06b-tmp/` (130 files, 1,914,533 bytes: job lists, draft records,
    view lists, contact sheets, logs, 2 test downloads) at about 22:36; the then-empty `work/` folder
    too.
  - Photos of the 6 frames dropped after looking (The Beat; Zenni #129521, #1125221, #283621, #4412121,
    #4446221): 4,423,758 bytes, 22:20 to 22:33.
  - 8 page copies (.html) of dropped or unused pages (Zenni #129521, #1125221, #283621, #4412121,
    #4446221, #126221, the Zenni "not found" listing, EyeBuyDirect Ember): 16,267,016 bytes, at about
    22:36. Their .txt copies are kept (small) with their lines in `try-ON/logs/fetch-log.csv`.
  - Freed in all: 22,605,307 bytes (about 22.6 MB).
- Kept: `data/shop-frames/` (127 files, 10,222,096 bytes), 108 lines in `data/SOURCES.md`, the scripts
  in `scripts/06b-shop/` (with README), and 62,568,525 bytes of `i6b-*` page copies in
  `try-ON/work/pages/` (the evidence for every listed size and for the listing order).
- Programs: none of mine running (process list read at 22:37:21: no headless Chrome; the only process
  with the project path is the lead's progress window `scripts/watch-progress.ps1`, started 22:01:21,
  not mine, left alone). No install, nothing written to C: or D: (TEMP and TMP pointed to
  `work/06b-tmp` for every program; the fetcher's Chrome profiles live in `try-ON/work/chrome-runs/`
  and are removed by the fetcher after each run).
