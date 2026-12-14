# Existing live try-on products for spectacles: who they are, what they do, where they fail

Started 2026-12-10, 23:35. Desk research done on 2026-12-10/11 (r1 to r4, checked in
`docs/05`); hands-on tests done on 2026-12-11 (r5 to r7, checked in `docs/06`); the measured
numbers wait for r6's final re-analysis. What is still open is in "Not answered yet".

## Why this file exists

The owner, 2026-12-10:

> don't go for only fittingbox you need to do whole existing all compamny product like
> fittingbox because we are going to learn from there mistakes. check all website test by
> yourself try by yourself , everyhign is free availble to test. check advatnage and
> distanage , check why they are getting fund , read twitter, linkding , qura everyt where
> post understand the bussiness pain everything realted to that .

The goal it serves (`CLAUDE.md`): a live 3D spectacles try-on better than Fittingbox in
reliability, scale, robustness, speed and low latency.

## Labels

Same as `docs/02`: SEEN (seen by the owner or by Claude in a test), COMPANY (the company's
own page), PRESS, BLOG (weak: vendor comparisons and list articles), POST (a post on X,
LinkedIn, Quora, Reddit or a review site), JUDGEMENT (Claude's reading), NOT VERIFIED.

A vendor's page about a competitor is BLOG, not COMPANY: every list below was written by a
vendor that ranks itself first.

## How each company is checked

For every company, in this order:

1. Its own product page is opened and read. Kept as a copy in `work/pages/<site>/`; each
   request is logged in `logs/fetch-log.csv`. Tool: `scripts/fetch_page.py`.
2. What kind it is: eyewear specialist, cross-category platform, developer kit, agency,
   open source, or a retailer's own.
3. Live video or photo; web, iOS, Android; how frames become 3D; price if public.
4. Its free demo is tested hands-on by Claude (method in the section "Hands-on tests").
5. Funding and owner, from press releases or filings.
6. What shoppers and shop owners say about it (posts, reviews).
7. Advantages and disadvantages, each with its evidence.

## Hands-on tests (done 2026-12-11, 01:51 to 06:02)

**How.** Every product saw the same rendered 3D head as Chrome's camera: the Lee Perry-Smith
scan (bald, eyes closed, no hair), in four lights (front, dim, side, back), with the same 35 s
of movement (still, 45° turn, nod, tilt, near and far, fast shake at two shakes a second). The
exact eye, bridge and ear positions are known in every frame. The owner's face was never used.
Rig: `scripts/rig/README.md`. Three agents did the work, and a fourth checked it:

| Who | What | File |
|---|---|---|
| r5 | Every reachable product, hands-on, with screenshots | `docs/research/r5-hands-on-every-product.md` |
| r6 | Measured start-up, frame rate, delay, placement, weak CPU, slow network; first proved on control pages with known answers (17 of 18 checks passed) | `docs/research/r6-measurements.md` |
| r7 | Snapchat (Lens Studio) and the big platforms | `docs/research/r7-snapchat-and-big-platforms.md` |
| v2 | Checked every claim against the pictures and recomputed every number: 124 confirmed, 17 partly right, 10 overstated, 2 wrong. All corrected in the files (marked), except the one listed below | `docs/06-HANDS-ON-CHECK.md` |

**Limits of these tests.** One laptop (i7-1355U, Intel graphics, Chrome 159). Most products
had one run. The test head has closed eyes and no hair, so measuring size from the iris and
hiding the arm under hair were not fairly tested. No phones; no real low-end devices
(Chrome's CPU slowdown does not reach the page's background workers). About 10 sites are
blocked by this PC's network (Ray-Ban, Sunglass Hut, snapchat.com, Instagram, TikTok and
others).

### What each product did (SEEN, r5 and r7; front light; seconds to glasses are ROUGH, from screenshots)

| Product | Live? | Took the rendered head | Seconds to glasses | Main problems seen |
|---|---|---|---|---|
| Fittingbox (own demo) | yes | yes | 7.5-8.3 after "I agree" | loses the face on the fast shake in every light; in back light not back after 6 s; no shadow |
| Zenni, Mister Spex (Fittingbox inside) | yes | yes | 6.7-7.4 / 11.4-12.4 | same shake drop-out |
| Specsavers (Fittingbox inside; back light only) | yes | yes | about 27 after "Let's go!" | after its face scan, a broken double face with glasses on the nose and mouth for several seconds |
| Auglio; Zoff (Auglio inside) | yes | yes | 7.5-8.3 / 39.1-39.4 (Zoff: one run on a busy laptop) | slow to open; stock lens reflection |
| Camweara | yes | yes | 10.0-11.1 | page stalls while loading; no consent notice |
| GlamAR; Vision Express India (GlamAR inside) | yes | yes | 9.7 to about 18 / 13.4-14.0 | default 60 mm pupil distance; low-light warning |
| KiXR | yes | only after "Scan your Face" with the face close | 3.3-4.3 after the scan (about 25 s of waiting before) | nothing at normal distance; screen blacks out on turns |
| DeepAR ShopAR | yes | yes | 4.2-4.4 from opening the page | stock lens reflection; glasses stay level when the head nods (r6); no consent notice |
| Jeeliz; WebAR.rocks (free code) | yes | yes | 4.5-5.2 / 9.0-9.8 | double image in fast moves / demo only |
| Acep TryLive | yes | yes | 1.1-2.0 (r6's run: a loading circle for 34.6 s) | its own tips say "don't turn your head" |
| VirtualTry, GlassFace, LessLens, Eye Fit (Shopify apps) | yes | yes | 5.8-7.6 / 4.2-8.0 / 4.5-7.2 / 3.3-8.2 | GlassFace's size estimate drifted from 81.6 to 70.1 mm |
| TryOnMe (Shopify app) | yes | only after its camera limit was lowered inside the page | 2.3-2.7 | refuses cameras under 1280x720 and wrongly says "allow permissions"; flat 2D frame, no arms |
| GlassOn | own demo store: no frame ever drawn | yes, on Owndays | 24.9-25.9 on Owndays | its demo store fails here with no error shown |
| Warby Parker | yes | yes | 4.5-5.4 after "I'm ready" (r6: 4.79 s in its check run; one other run 11.15 s, not explained) | tracks and draws glasses behind its consent box before the box is ticked; arm stops short of the ear |
| Clearly (Luxottica) | yes | yes | 5.1-11.4 after its notice (about 20-27 s from the click) | long legal notice; keeps photos and videos up to a week |
| GlassesUSA (Perfect Corp inside, per its own consent text) | yes | yes | 5.1-6.0 | arbitration and class-action waiver in its consent |
| Perfect Corp (makeupar.com demo, r7) | yes | yes | 2-4 of loading | strong whitish glare hides the eyes; "PD 65" shown before anything is measured |
| EyeBuyDirect | yes | yes | 10.7-11.7 | asks if you live in Illinois or Washington (biometric laws) |
| Lenskart website | **no, one photo** | yes, on the photo | whole list dressed in about 1.7 s | not live; asks you to take your glasses off |
| Snap (Lens Studio, native, r7) | yes | yes | not measured | Snap's eyewear template not reachable (network block); a stand-in frame held the eyes in 96 of 96 captures in all four lights |
| Banuba | glasses demo not reachable | - | - | its glasses link opens a lipstick demo (photo upload) |

Other light (dim, side, back) was run for ten products: Fittingbox, Auglio, Camweara,
GlamAR, ShopAR, Jeeliz, TryLive, VirtualTry, WebAR.rocks and Perfect Corp. All ten held the
head once started; light mostly changed the start time. Fittingbox was the only one that
kept dropping the face, on the fast shake (SEEN, r5; checked by v2).

### The big platforms (r7)

| Platform | Glasses try-on today? | Where | Tested? |
|---|---|---|---|
| Snap | yes: Lens Studio template, Camera Kit (needs Snap's approval) | Snapchat app; a brand's app or site | tracking only, with a stand-in frame |
| Amazon | yes (sunglasses) | phone app only; amazon.in/virtualtryon is "Page Not Found" | desktop site checked: QR code to the app only |
| Instagram / Meta | not found today; third-party effects shut 14 Jan 2025 (COMPANY) | app | no: blocked here, login needed |
| TikTok | not a TikTok feature; brand-made effects only | app | no: blocked here |
| Pinterest | no: lipstick, eyeshadow, home decor | app | no |
| Google | no: "accessories aren't supported" (COMPANY) | web, sign-in | no |
| Apple | platform only: true face depth needs a Face ID camera | iPhone, iPad | desk only |

### Measured numbers (r6)

MEASURED by r6 on this laptop, with no other test running; every number recomputed by checker
v2. The method first passed 17 of 18 control checks with known answers, re-judged at 06:11
after the final scripts (`results/rig/measure/control/check_controls-0611.txt`); the one
failure is Chrome's own "4x" CPU setting, which slowed the page 5.3x. "Picture delay" is how
far the try-on's camera picture is behind a plain video of the same camera (Chrome's own
estimate for that plain video is about 30 ms more). "Lag" is how far the glasses trail the
face shown, on the smooth motions only (the fast shake is counted separately).

**Fittingbox (three runs each for start-up and for front light):**

| What | Result |
|---|---|
| Start-up, head still, from "I agree" | 3.4 to 4.9 s; 14.9 MB downloaded by the first glasses, 12.5 to 14.2 MB of it before "I agree" is clicked |
| Pictures shown a second | **15** (every second camera frame) |
| Picture delay / glasses lag | 2.2 to 2.4 frames (72 to 81 ms) / 0 frames: it holds the picture back so the glasses always match it. Camera to glasses on screen: about 0.10 to 0.11 s |
| Tracking error (RMS, camera pixels, face 70 px between the eyes) | still 0.3; nod 0.8 to 1.4; turn 1.3 to 2.2 (2 to 3.5% of the face size). The method's own floor: 0.05 to 0.21 |
| Where the lenses sit | 9 to 13 px from the eye centres, mostly below and outside; the frame's size differs by about 10% from one session to the next (lens spacing 92.8, 88.1, 83.6 px, checker v2) |
| Fast shake | glasses missing in 67 to 83% of the shake pictures; gone for 2.9 to 3.4 s each time; back only when the head is still. In every light |
| Side light | glasses lost for 2.9 s when the head turns toward the dark side |
| Dim and back light | no worse than front |
| Chrome CPU 4x / 6x | start-up 7.9 / 10.8 s; 10 / 7.5 pictures a second; picture delay 197 / 292 ms; turn error 2.8 / 12.6 px |
| Slow 4G | about 95 s from opening the page to glasses (includes about 4 MB of the demo page's own pictures) |
| "Under 400 milliseconds" (its claim) | holds if it means camera-to-glasses delay (about 0.1 s here); does not hold if it means time to first glasses (3.4 to 4.9 s); other meanings not measured |

**Other products (one run each, front light, head moving):**

| Product | Pictures a second | Picture delay, frames (ms) | Glasses lag, frames | Tracking error turn / nod, px | Fast shake: glasses missing | Start-up to glasses, s | MB by first glasses |
|---|---|---|---|---|---|---|---|
| Auglio | 30 | 1.73 (58) | 0.25 | 3.0 / 6.2 | 0% | 7.9 | 20.2 |
| DeepAR ShopAR | 30 | 1.22 (41) | 0.12 | 2.8 / **17.3** (glasses stay level on a nod) | 0% | 6.1 (from opening the page) | 6.6 |
| Jeeliz | 30 | 2.19 (73) | 1.38 | 5.5 / 7.1 | 0% | 2.9 | 7.2 |
| Warby Parker | 30 | 1.01 (34) | 0.25 | 2.0 / 1.4 | 0% | 4.8 or 11.2 (two runs, not settled) | 20.7 |
| Acep TryLive | 30 | 0.73 (24) | 0.12 | 1.6 / 1.3 (only about 10 s of tracking) | not recorded | 36.0 (one run; r5 saw 1.6) | 12.9 |
| WebAR.rocks | 30 | 0.32 (11) | not valid (tinted lenses not seen by the finder) | - | - | - | - |
| VirtualTry | 30 | 1.44 (48) | not valid (clear lower rim not seen by the finder) | - | - | camera at 8.1 | - |

Not measured, with reasons in `docs/research/skipped-and-why.md`: Camweara, GlamAR, Perfect
Corp, KiXR, the other Shopify apps, Clearly, EyeBuyDirect, retailers reusing a measured
engine; other products in other lights, on a weak CPU or slow network; the delay of a real
webcam and of the display; how real the glasses look; phones. Only Fittingbox was repeated;
every other product is one run. The screen pictures were deleted after analysis (6.4 GB), so
the picture-reading step cannot be run again on them; the steps after it were re-run with
the final scripts at 06:08 to 06:13 (r6 section 11).

### What the hands-on tests and measurements say (JUDGEMENT, from the evidence above)

1. **Start-up is the weakest point everywhere.** Glasses took from about 1 to 2 s (TryLive,
   r5's run; in r6's run the same product showed a loading circle for 34.6 s) to 39 s (Zoff,
   one run on a busy laptop); these are rough, single runs; Fittingbox 3.4 to 4.9 s with a still
   head and 14.9 MB, about 95 s on Slow 4G. Jeeliz and ShopAR started with 6.6 to 7.2 MB.
2. **Fittingbox's clearest failure is the fast head move.** It loses the glasses for about
   3 s each time, in every light and on every site that uses it (its demo, Zenni, Mister Spex,
   Specsavers). Auglio, ShopAR, Jeeliz and Warby Parker kept them. Target for us: 0% missing
   and under 5 px error in the shake.
3. **Fittingbox buys steadiness by showing every second frame** and holding the picture back
   about 2 frames. Auglio, ShopAR, Warby Parker and TryLive show 30 pictures a second with 0.7
   to 1.7 frames of delay on this laptop. Tracking every frame with Fittingbox's accuracy would
   beat it on smoothness and delay at once.
4. **Turns and nods are where every product slips** (1 to 17 px); still, tilt and near-far
   are nearly perfect for the good ones. Training effort belongs there, and on the dark side
   of side light.
5. **Nothing looks like a photo.** No product drew a shadow of the frame on the face; lens
   reflections are a stock picture or a whitish glare; arms stop short of the ear.
6. **Size is mostly a default, not measured.** GlamAR shows "Default PD: 60mm (Medium).
   Measure yours for a precise fit." (it uses 60 mm unless the shopper measures); Perfect Corp
   shows "PD 65" before anything is measured (whether it is measured later was not checked);
   GlassFace's estimate drifted 11.5 mm; Fittingbox's frame size changed about 10% between
   sessions on the same head.
7. **Many failures are silent or misleading**, and consent is chaotic: TryOnMe's wrong
   "allow permissions" message, GlassOn's demo that never draws, no consent at Camweara, ShopAR
   and Jeeliz, arbitration at GlassesUSA, Warby Parker tracking before its box is ticked.
8. **The big platforms stepped back** from glasses try-on for shops (Snap closed its retail
   unit in 2023, Meta closed third-party effects in 2025, Pinterest and Google leave glasses
   out); a brand's own website is the open space. It is also a warning that they did not find
   it worth the cost.
9. **A weak CPU hurts a lot** (Fittingbox: 7.5 pictures a second, 0.3 s delay at Chrome 6x),
   and Chrome's slowdown does not reach background workers, so "runs on any PC" must be proved
   on real low-end devices.
10. **The rig can now judge our own product** the same way, frame by frame, against the truth.

## The list of names found so far

Status "named only" means a search result or another vendor's page named it; its own page
has not been opened yet. Names are not facts about the company.

### Eyewear specialists

| Company | Named by | Status |
|---|---|---|
| Fittingbox (France); owns Ditto (USA) since October 2023 | many | own technology page read 2026-12-10 (below) |
| Auglio | its own page | own page read (a vendor comparison, below) |
| GlassOn (Spring Knowledge Global, Vietnam, per Auglio) | Auglio, Banuba | named only |
| Ditto (USA) | press, Zenni's blog | named only |
| Glazfit (3DLOOK) | SourceForge | named only |
| TryItOn Eyewear | CB Insights | named only |
| Lookable, Ditar, BluePrintLAB, Rendered Fits, Ecom Design Lab | CB Insights, SourceForge, Slashdot | named only |
| Acep TryLive, TRYME, Fitting Monster, Luna | a market report | named only |
| VirTry, Lurma Optic, Araya, Smart Mirror by ABS, Ideofit | list articles | named only |
| Topology Eyewear (USA): makes custom-fit frames from an iPhone face scan | TechCrunch 2017, CB Insights | named only |

### Cross-category platforms (eyewear is one category of several)

| Company | Named by | Status |
|---|---|---|
| Perfect Corp / YouCam (Taiwan) | many | named only |
| Banuba | many | named only |
| DeepAR | search results | named only |
| Visage Technologies | search results | named only |
| Snap (Camera Kit, Eyewear Try-On template) | `docs/02` | named only |
| Kivisense | search results | named only |
| Camweara | a market report | named only |
| GlamAR (Fynd, India) | `docs/02` | named only |
| mirrAR (India) | `docs/02` | named only |
| KiXR (India) | `docs/02` | named only |
| Zakeke, Threekit, Vertebrae, metadome.ai, ModiFace | list articles | named only |

### Free and open-source code

| Project | Named by | Status |
|---|---|---|
| Jeeliz glasses try-on widget (marked "legacy" on GitHub) | search results | named only |
| WebAR.rocks.face | search results | named only |
| glassarview | search results | named only |
| Google MediaPipe face landmarks; TensorFlow.js face mesh | search results | named only |

### Retailers' own try-on, and who powers it

| Retailer | Powered by | Status |
|---|---|---|
| Warby Parker | not known | tested by the owner, `docs/02` section 4.1 |
| Lenskart | Ditto from 2016 (press); today's not known | tested by the owner, `docs/02` section 3.1 |
| Zenni Optical | Ditto (Zenni's own blog) | named only |
| Vision Express India | GlamAR (press) | named only |
| Ray-Ban / EssilorLuxottica, Specsavers, GlassesUSA, Clearly, SmartBuyGlasses, Titan Eye+ | not known | named only |

## The research files (read these for each company)

The tables above are the first list of names; their "Status" column is out of date. Each
company is now checked in one of these files, with its own sources:

- `docs/research/r1-eyewear-specialists-and-open-source.md`: eyewear specialists and free
  code. Finished 2026-12-11, about 00:03.
- `docs/research/r2-platforms-india-retailers.md`: cross-category platforms, India and
  retailers' own try-on. Finished 2026-12-11, about 00:10.

### What r2 found (summary; the evidence is in the r2 file)

33 names: 11 platforms and developer kits, 6 Indian companies, 16 retailers (Amazon
included). Six could not be read and are NOT VERIFIED: Visage, metadome.ai, ModiFace, JINS,
Ace & Tate, Titan Eye+. "CODE" below means the vendor's name was found in the retailer's own
page code.

- Removing the shopper's own glasses wins big buyers. Specsavers' director says they chose
  Fittingbox for its removal tool after testing "the performance side by side" in the Dutch
  business (Fittingbox's case study, his words). His "only provider of this removal tool"
  is his claim: Perfect Corp and Snap also remove glasses. Perfect Corp rebuilt its removal with generative AI in October 2026; its release
  lists the old method's faults (a faint outline of the old frame, smudged skin, thick
  frames, tinted lenses, glare). Snap's removal skips tinted glasses. Lenskart, Owndays and
  EyeBuyDirect still tell shoppers to take their glasses off.
- True size is not solved on ordinary phones and browsers. Snap's true size works only on
  iPhones with Face ID; on Android and the web the frame is stretched to fit the face.
  Warby Parker's 2019 launch was iPhone X and later only. Zenni runs on Fittingbox (CODE)
  and still asks for a card held to the forehead.
- The 3D catalogue is the slow, costly step. Fynd took about a quarter to turn 1,000 Vision
  Express frames into 3D ("the real work", its own officer). SmartBuyGlasses rebuilt its
  photo studio for Fittingbox's capture boxes. Zakeke makes each shop hand-tune every frame.
- Published limits: head turn to the side 60 degrees (Perfect Corp; DeepAR for its glasses
  try-on), 80 (Banuba, for its general face tracking, not glasses specifically); 25 to 60
  frames a second (Banuba by device tier, not named phones; DeepAR on mid-range and
  high-end phones only). No one publishes delay.
- Who uses what:
  - Big sellers built their own: EssilorLuxottica runs one "Virtual Mirror" script on Clearly
    and Glasses.com; Warby Parker; Amazon (free to its sellers, phone app only); Lenskart.
  - Lenskart's website try-on is its own script on Google's free MediaPipe face mesh (CODE:
    `@mediapipe/face_mesh@0.4` and `@mediapipe/selfie_segmentation@0.1`; it still says
    "Create New Ditto" and "My Dittos"; checked by Claude in the saved copy,
    `work/pages/www.lenskart.com/r2-lenskart-ourtech.html`). Owndays, majority owned by
    Lenskart since 2022, loads the same script.
  - Mid-size sellers use Fittingbox (CODE): Zenni, Mister Spex (earlier Ditto); and, per
    Fittingbox's case studies, Specsavers and SmartBuyGlasses. Zoff loads Auglio's script.
  - The cheap end is cheap: Camweara 990 dollars a year.
- Firms leaving or shrinking: Snap closed its retail try-on unit in 2023; Threekit no longer
  sells try-on; Perfect Corp's large business customers fell from 139 to 113, and it is being
  taken private.
- India: live glasses try-on is already sold or run by Indian firms. Camweara (Bengaluru)
  sells it with pupil distance (66 Shopify reviews, average 5.0). KiXR (Bengaluru) claims
  50 million+ eyewear sessions and names no clients. GlamAR (Fynd, majority owned by
  Reliance) runs Vision Express India's try-on (CODE). mirrAR is jewellery first. None has
  been shown to equal Fittingbox.
- Blocked from this PC: perfectcorp.com, visagetechnologies.com, metadome.ai, modiface.com,
  loreal.com, ray-ban.com, sunglasshut.com, aceandtate.com, jins.com and titaneyeplus.com
  fail at the start of the secure connection while other sites work: it looks like a filter
  on this PC's network. Refused (bot check or 403): warbyparker.com, specsavers.co.uk,
  smartbuyglasses.com, businesswire.com, G2, Product Hunt, Retail Dive.

## Demos to test hands-on (from r1 and r2)

Fittingbox (fittingbox.com, "Try On"); Auglio (auglio.com/en/demo-store/eyewear); Banuba
(demo.tintvto.com); Camweara (camweara.com/camweara-demos/); GlamAR
(glamar.io/demo-store/eyewear); KiXR (kiksarvr.com/eyewearVTO/index.html); DeepAR's ShopAR
glasses link (r2, section 1.3); and retailers' own pages: Warby Parker, Zenni, Clearly, Mister
Spex, Zoff, Owndays, Lenskart, Vision Express, GlassesUSA, EyeBuyDirect. The other demo
addresses are in the r1 and r2 tables.

### What r1 found (summary; the evidence is in the r1 file)

- 24 names checked. Not found at all: TRYME, Fitting Monster, Lurma Optic, Araya, Ideofit.
  Not glasses try-on: TryItOn Eyewear and Lookable (shops), Rendered Fits and Ecom Design
  Lab (clothes). Ditto and Luna are now Fittingbox's; ditto.com belongs to an unrelated
  company. Found new: Rounz (Korea), Smart Engineer (Japan; makes the 3D glasses for
  Amazon's own try-on), Jeeliz (France). Nine small glasses try-on apps on the Shopify App
  Store; two already removed.
- Fittingbox's own page for Luna's former clients (its Luna try-on page; COMPANY, in r1):
  - "Size Guarantee" works from "General Pupillary Distance average statistics (default
    option)", a gender-based average, or a pupil distance the shopper types in. So by
    default the frame's size on the face is not measured from the shopper's face.
  - Paid modules include "Premium Positioning: A more accurate positioning of the temples
    of the frame when the face moves" and "Premium Hosting: A faster connection thanks to
    hosting in Europe / Asia Pacific / North America", besides frame removal, lens
    simulation and pupil-distance measurement. A "Recorded Mode" is "coming soon".
  - Speed claim: "see glasses on the user's face under 400 milliseconds".
  - It makes 88,000 new 3D frames a year (its own figure).
- Size elsewhere: Zenni's size is right only after the shopper enters a pupil distance
  measured with a card on the forehead (its help page also says the try-on can be used
  "while wearing your current glasses"); Auglio claims "±1.5 mm in 91% of cases" for its
  automatic pupil distance, and its own FAQ also says "±1-2 mm"; VirTry users say the glasses look "too small"; only Topology
  measures the face in true 3D, and it needs an iPhone with Face ID.
- 3D frames: every rival makes them from one or two product photos, at about $35 to $39 a
  frame (Auglio's $35 is on its Shopify listing; LessLens $39) or in a bundle. GlassOn's
  listing says "+1$ for each request for a 3D model adjustment made by a human designer";
  one shop's review (in r1's saved copy) says it waited 3 days. (Corrected after the
  checker: this said a person checks each GlassOn model.)
- Shops' complaints (Shopify reviews of Auglio): the try-on silently disappears from
  products; a shop could not get the 3D files it paid for. Auglio's help page: live mode
  fails without a secure (https) site or without a side photo of the frame.
- Free code: no complete free glasses try-on exists. The Jeeliz widget's licence is
  commercial, and Jeeliz calls it an old version; glassarview was abandoned in 2022.
  WebAR.rocks.face (MIT) and Google's MediaPipe face tracker (Apache 2.0, 478 face points)
  only find and follow the face: no true size, no frame drawing, no lenses, nothing hides
  the arm behind the ear.
- Not checked by r1: G2, Trustpilot, Wikipedia, SourceForge, glazfit.com and
  topologyeyewear.com refused or failed; Reddit not allowed; LinkedIn and X need a login;
  no Chinese company database searched; Amazon's own try-on passed to r2.

## Findings, company by company

### Fittingbox

COMPANY, its technology page, read 2026-12-10 23:29
(`work/pages/fittingbox.com/fittingbox-our-technology.txt`):

- Names its technology "FBX CoreAI", in three parts: an AI engine ("AI built specifically
  for eyewear"), a vision engine (3D face analysis, pupil distance and fitting height,
  real-time tracking) and a 3D engine ("sub-millimeter modeling", "reproduces light,
  materials, lenses and finishes", "automated digitization" of large catalogues).
- Claims "real-time tracking as the user moves, while guaranteeing their anonymity".
- Gives no number for speed, delay or accuracy on that page.

COMPANY, its product page (`fittingbox-glasses-virtual-try-on.txt`, read 2026-12-10 23:31):

- Web first, "developed in HMTL 5", for "any device" with a front camera; its help centre
  also has an iOS developer kit (corrected 2026-12-11 after the checker: this line used to
  say "web only"). Live video, and a photo mode for shoppers who will not give camera
  access.
- Products: "Standard" (ready to plug in), "Advanced" (built into the shop's own site with
  their documentation), and a Shopify app.
- 195,000+ frames of 1,200+ brands already in 3D. Frames not in that list are made in its
  "patented 3D studio".

#### Where Fittingbox itself says it fails

COMPANY, its help centre for the Advanced product, read 2026-12-10 23:32 to 23:41. Each
page is kept in `work/pages/fittingbox.com/fittingbox-help-*.txt`.

| What | Its own words | Page |
|---|---|---|
| Live mode is a paid option | "You must have a license with Live Mode enabled to access Live Experience" | faq-why-is-live-experience-not-available |
| Phones: iPhone with Chrome or Firefox | live mode "Compatibility not guaranteed" | compatibility |
| Phones: old iPhones | iOS 16.6 and older: all browsers, live and photo, not supported | compatibility |
| Links opened inside Instagram, Facebook, X or Snapchat | the camera cannot be used ("Android and iOS limitations"); on iPhone, "Local photo only" | vto-requirements, compatibility |
| Phone apps | "We do not offer personalized support for VTO integration on mobile apps (iOS or Android)"; the advice is to wrap the web version in a WebView | do-you-offer-support-for-native-integration-mobile |
| Network | "recommended to have a minimum bandwidth of 4 Mbps"; a slow connection gives "longer loading times" | vto-requirements |
| Slow loading | a whole FAQ page, "Why is VTO loading time too long?", a checklist that ends with contacting support | faq-load-time-too-long |
| Removing the shopper's own glasses from the picture | fails "due to your frames not being properly detected (especially rimless frames) or because you are not facing the camera directly"; also check light, "low battery", "power-saving mode" and "the device's age". Removal is an option on the licence | faq-why-isnt-frame-removal-applied |
| Shadows of the frame on the face | only in the "Premium Experience" option; they look different between the front and the arms of the frame | faq-how-do-shadows-work, release-notes |
| Real size of the frame on the face | in July 2025: "Temporarly rolled back Automatic size guarantee feature due to performance issues on user detection" (version 10.10.4); until December 2026 the size feature used the shopper's selected gender (version 11.5 removed that step) | changelogs, release-notes |
| Waiting at the start | December 2026, version 11.5: "Improved detection processing helps reduce waiting before shoppers can start"; "Improved initial frame positioning" | release-notes |
| Losing the face | Version 10.1.0, 7 December 2023 (corrected after the checker; this line said November 2023): "adjusted the time frame during which we try to recover the face tracking when it is temporarily lost" | release-notes |
| Old iPhones, again | March 2024: all iOS 14 versions moved to the not-supported list, as "they consistently run into issues in a middleware layer (WebAssembly)" | release-notes |
| Weak devices | January 2024: a callback added for problems from "low performances from the device" to "the user detection protocole failing" | release-notes |
| Known issues | "We currently have no known issue" | known-issues |

Other things the changelog shows (COMPANY; it mostly writes dates as year-day-month, so
"2026-12-11" is 12 November 2026; one entry, version 11.0.4, has a date that fits neither
order):

- A fix for "a black screen issue on IOS devices using chrome" (December 2024), a crash when
  the try-on was started before it had loaded (March 2025), and a black canvas when its box
  on the page changed size (May 2026).
- In 2026 a version came every one to five weeks. Almost every change named is about the
  shop screen: a frame carousel, an "Add to cart" button, scroll bars, translations (Hindi was
  added in November 2026).
- June 2026: an option "to display lower quality frames in 3D Viewer for the targeted
  clients".

JUDGEMENT, from Fittingbox's own pages only:

1. Fittingbox is a web product. Phone apps get it through an embedded browser window, with
   no personal support from Fittingbox. Its help centre does list an iOS developer kit; for
   Android I found no native kit.
2. Its weak points are the ones a web camera try-on has everywhere: old or weak phones,
   embedded browsers that block the camera, slow networks, and the start-up wait.
3. Real size is not solved by tracking alone. They pulled their automatic size feature in
   2025 for performance problems, and used a gender choice as an input until December 2026.
4. The best features (live mode, removing the shopper's own glasses, shadows) are paid
   options. What a shopper sees depends on which licence the shop bought.
5. Its help centre gives no number for delay, frame rate or size accuracy. Not found by me
   so far: any published measurement of Fittingbox's speed or accuracy.

### Auglio

COMPANY for its own claims, BLOG for what it says of others. Its page "Best Virtual Try-On
for Eyewear (2026)", last updated May 2026, read 2026-12-10 23:29
(`work/pages/auglio.com/auglio-best-eyewear-vto-2026.txt`):

- Splits the market in three: eyewear specialists (Auglio, Fittingbox, GlassOn),
  cross-category platforms (Perfect Corp) and developer kits (Banuba).
- About itself: 100,000+ frames already in 3D; three kinds of 3D model ("SEMI-3D"
  ultra-light, AI-made from product photos, photorealistic); pupil distance without a card
  from the $119 a month plan; a Shopify plan from $49 a month; clients named: Victoria
  Beckham, Bupa Optical, Garrett Leight, Zoff Japan ("4x increase in conversions" after
  lens simulation, Zoff's figure as Auglio reports it).
- About Fittingbox: founded 2006; 195,000+ frames of 1,200+ brands; 4,000+ clients; pupil
  distance sold as a separate product line.
- About GlassOn: Vietnamese early-stage startup; 3D model from two product photos; pupil
  distance needs a credit card held to the camera; "price not public". WRONG (checker,
  2026-12-11): GlassOn's own Shopify listing (apps.shopify.com/glasson) shows a free
  Starter plan (10 models, 2 months), Growth at about $49 a month and a higher plan at about
  $199 a month. Auglio's claim about a rival was not true.
- About Perfect Corp: one engine shared with beauty, so less depth for eyewear.
- About Banuba: a developer kit; the eyewear product must be built by the buyer.

JUDGEMENT: the split into three groups is useful. Each claim about a competitor comes from
that competitor's rival and must be checked on the competitor's own page.

## Not answered yet

- Snap's real eyewear template on the rendered head (this PC's network blocks snapchat.com).
- Measured numbers for Camweara, GlamAR, Perfect Corp, KiXR, the Shopify apps, Clearly,
  EyeBuyDirect (r6: why, per product, in `docs/research/skipped-and-why.md`).
- Phones (Android, iPhone) and real low-end PCs; phone apps (Amazon and others).
- Open eyes (size from the iris) and hair (arm under the hair): the test head has neither.
- How real each try-on looks, measured rather than judged by eye.
- Sites blocked by this PC's network: Ray-Ban, Sunglass Hut, Ace & Tate, JINS, Titan
  EyePlus, ModiFace, Visage, metadome.ai.
- For the desk research: funding and shop-owner reviews were covered for the main names
  only (r1 to r3); not every small company.

## Sources

- [Fittingbox, our technology](https://fittingbox.com/en/about-us/our-technology)
- [Auglio, best virtual try-on for eyewear 2026](https://auglio.com/en/best-virtual-try-on-eyewear-2026)
- [CB Insights, Fittingbox alternatives](https://www.cbinsights.com/company/fittingbox/alternatives-competitors)
- [SourceForge, alternatives to FittingBox](https://www.sourceforge.net/software/product/FittingBox/alternatives)
- [Banuba, glasses try-on vs Fittingbox](https://www.banuba.com/blog/banuba-glasses-virtual-try-on-vs-fittingbox)
- [Verified Market Reports, virtual glasses try-on market](https://www.verifiedmarketreports.com/product/virtual-glasses-try-on-market/): used only for company names. Its market size ("$21.8 Billion in 2026") is not believable (checker); do not use its numbers.
- [Zenni, virtual try-on release](https://ca.zennioptical.com/blog/zenni-optical-releases-virtual-try-on-tool-to-enhance-shopping-experience-for-online-eyewear/)
- [TechCrunch, Topology 2017](https://techcrunch.com/2017/10/02/topology-lets-you-try-before-you-buy-glasses-using-ar-in-an-app)
- [Jeeliz glasses try-on widget, GitHub](https://github.com/jeeliz/jeelizGlassesVTOWidget)
- [WebAR.rocks.face, GitHub](https://github.com/WebAR-rocks/WebAR.rocks.face/blob/master/README.md)
