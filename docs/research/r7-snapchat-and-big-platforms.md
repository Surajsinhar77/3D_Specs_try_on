# Research part 7: Snapchat (Snap) hands-on, then the other big platforms

Agent r7. Started 2026-12-11, 02:28 (clock).

Why: the owner said "you forget to check and test snapchat". He wants every existing
try-on tested hands-on. This file first covers Snap (hands-on where any route works
without a login), then Instagram / Meta, TikTok, Pinterest, Google, Apple, Amazon and
Perfect Corp (YouCam).

Labels used on every claim:

- COMPANY: the company's own page or document, opened by me (file path given).
- PRESS: a news or third-party page, opened by me.
- TESTED: I ran it myself with the rendered head (`results/rig/videos/`) as the camera;
  the screenshot paths are given and were opened by me.
- JUDGEMENT: my own reading.
- "Not found by me": a search found nothing; that is not proof it does not exist.

Rules followed: no login, no account, no email, no payment, no use of the owner's face.
"I agree" / "Accept" on try-on privacy notices clicked without asking (owner's word,
2026-12-11).

Parts are added below as each is finished.

## Part 1. Snap (Snapchat, Lens Studio, Camera Kit). Written 02:40

> 03:37: Windows asked to allow Lens Studio's uninstaller; the owner allowed it, and the
> uninstall finished at 03:39 (Part 3).

### 1.1 Answer first (updated 03:36): Snap's eyewear template NOT TESTED (network block); Snap's face tracking TESTED with a stand-in frame (1.1b)

Lens Studio is now installed and opens without any sign-in, but **its Eyewear Try-On sample
cannot be downloaded on this PC's network**: Lens Studio fetches samples from Snap's
"asset library" server, and the secure connection to it fails ("Tls handshake failed"),
the same block as `snapchat.com` (1.2). Details in 1.1a.

| Route | What happened | Status |
|---|---|---|
| 1. A public web page or Snap-hosted WebAR link running Snap's glasses try-on | **Not found by me** (8 searches, Snap's own guides, docs and blogs read). Snap says hosted links exist, but it publishes no example link, and its 2026 blog's eyewear example names no brand. Also: **every `*.snapchat.com` address is blocked on this PC's network** (see 1.2), and Snap's lens links live on `lens.snapchat.com` | NOT TESTED |
| 2. Lens Studio (free desktop app) with its Eyewear Try-On sample, fed the rendered head video | Licence agreed on the owner's word (02:50); downloaded and installed on E: (1.1a). Opens with no sign-in. Sample list: "Couldn't load sample projects. Check your internet connection and try again." Retry gave the same | Eyewear sample NOT TESTED (network block). Snap's face tracking TESTED with a stand-in frame (1.1b) |
| 3. Snap's own published demo videos and pictures of the template | Done: 5 short videos and 8 pictures from Snap's developer page, looked at (1.5) | COMPANY material, not a test |

### 1.1a Lens Studio: licence, download, install, first run (02:50 to 03:12)

- Owner, 02:50 (via the lead), verbatim: "yes agree man all typ of licnes i already told
  you why you are asking". At 02:36 the tool had refused my tick on the licence box; at
  02:51:35 it allowed it (`results/rig/snap/02_lensstudio_agree_ticked.png`).
- **Downloaded** 02:53:10 to 02:54:28 (78 s): `work/downloads/lensstudio/Lens_Studio_5.25.2_win_setup.exe`,
  788,856,176 bytes, from Snap's download store on `storage.googleapis.com` (a signed
  10-minute link given by `lensstudio.com/_api/ls-download`; the signed part is not kept).
  Signed by Snap Inc. (valid). A direct request from PowerShell for the link got HTTP 503,
  so the link was taken from inside the Chrome page. Log: `logs/r7-lensstudio-download.log`;
  record in `work/downloads/RECORD.md`.
- **Installed** 02:56:05 to 02:59:23 into `work/tools/LensStudio/` on E: (1,825,199,808
  bytes; `Lens Studio.exe` there), in a visible window (`scripts/rig/snap/install-lensstudio.ps1`,
  logs `logs/r7-lensstudio-install.log`, `logs/r7-lensstudio-setup-detail.log`). I asked for
  a current-user install without icons, but the installer asked Windows for administrator
  rights (a User Account Control prompt at about 02:56:20, which I did not click); the
  owner allowed it, and it installed in administrator mode. **Left on C: by the install**
  (do not delete by hand; the uninstaller removes them): the Start-menu folder
  `C:\ProgramData\Microsoft\Windows\Start Menu\Programs\Snap Inc\` (two shortcuts, 2,311
  bytes), the registry keys `HKLM\Software\Microsoft\Windows\CurrentVersion\Uninstall\{B954B84D-3FAE-41AD-820F-4BDAC71A17FB}_is1`
  and `HKCR\LensStudio` (a link handler). Its temporary folder
  `C:\Users\Lenovo\AppData\Local\Temp\is-I8V7SDWV2Y.tmp` (and the lead's
  `is-PLYSERP76Z.tmp`) were already gone at 03:00.
- **First run** 03:01:00, with TEMP and TMP in `work/tmp/lensstudio`
  (`scripts/rig/snap/start-lensstudio.ps1`). Main window at 03:01:26; **no sign-in asked**
  (`results/rig/snap/ls/01_after_start.png`); memory used about 1.2 GB. It still wrote to
  C: (its own choice of folder, not TEMP): `C:\Users\Lenovo\AppData\Local\Snap\` (17 files,
  2,512,031 bytes: logs, cache, settings, crash reports) and
  `C:\Users\Lenovo\AppData\Roaming\Snap\` (28 files, 1,377,180 bytes: its built-in web
  view's storage). Measured 03:04.
- **Home screen** (`02_home.png`, `04_home_scrolled.png`): "Build With Starter Templates"
  shows only "Default". "Learn With Sample Projects": "Couldn't load sample projects. Check
  your internet connection and try again." Pressed Retry (03:03:00): same. Lens Studio's
  own log says why: "Error when fetching from asset library: Grpc request failed ... Tls
  handshake failed"; its update check and its analytics fail the same way.
- **Lens Studio's built-in control server** (for AI tools, `localhost:50040`) runs and
  accepted my connection (token taken in memory from its "Copy MCP Config" button, never
  saved), but it offers **0 tools** in this state (03:08). So it cannot be used to build a
  lens here.
- How I worked Lens Studio without taking over the owner's mouse or screen: Windows UI
  Automation and window messages (`scripts/rig/snap/uia.ps1`, `post-input.ps1`,
  `capture-window.ps1`, log `logs/r7-uia.log`). The window was not brought to the front.

### 1.1b TESTED 03:23 to 03:35: Snap's face tracking on the rendered head (a stand-in frame, not Snap's eyewear template)

Since the Eyewear sample could not be downloaded, I built the smallest lens that shows what
Snap's face tracking does with our test head, from Lens Studio's built-in parts only:

- Scene: "Head Binding" (Snap's head tracker; Lens Studio adds its own head-shaped
  occluder under it), and a grey box as a stand-in for a frame front: position (0, 9, 9),
  scale (14, 4, 0.5) in Lens Studio units (centimetres, per Snap's docs). It shows where Snap
  places a glasses front; **it is not a glasses model, has no arms, no lenses, and none of
  the Eyewear template's parts** (no room-light estimation, no glasses removal, no hair mask).
- Camera: Lens Studio's Preview, "Import From Files" with our rendered head videos
  `results/rig/videos/head-v1-*/head-v1-*.mp4` (the same motion in four lights).
- Pictures: 24 captures 1.5 s apart (34.6 s, one full loop) of the Preview, for each light:
  `results/rig/snap/ls/front/sheet-front.png`, `ls/sheet-3lights.png` (back, side, dim;
  single pictures `ls/<light>/cNN.png`, times in `captures.txt`). Looked at: all four sheets.
  First check on Snap's own built-in sample person: `ls/13_crop.png`.
- Pass limit set before looking: the stand-in must sit across both eyes in every capture.

| Light | Captures with the stand-in across the eyes | Seen |
|---|---|---|
| front | 24 of 24 | follows turn, nod, tilt, near/far and shake; at the largest turns the far end is hidden by Snap's head occluder, as it should be |
| back (bright window behind) | 24 of 24 | same; no loss of tracking against the bright window |
| side (half the face in deep shadow) | 24 of 24 | same, at sheet size; a few captures at large turns look a little off-centre, not measured |
| dim | 24 of 24 | same |

What this shows (TESTED, with its limits):
- Snap's face tracker accepts the rendered bust (closed eyes, no hair) in all four lights and
  never lost it in 96 captures. This was Snap's native tracker inside Lens Studio (its best
  case), not a web try-on. (Corrected by the lead, 03:58, after checker v2: the words "the
  back and dim light that are hard for many web try-ons (compare r5)" were removed; r5 had no
  dim, side or back results yet to compare with.)
- **Not measured**: lag, placement error in pixels, frame rate. The captures are window
  pictures 1.5 s apart, not frame-accurate. Lens Studio runs Snap's tracker natively on the
  PC; **Snap itself warns that its web version is slower** ("lower framerates, especially on
  Windows devices", 1.4), so this is Snap's best case, not its website case.
- **Not tested**: Snap's Eyewear template itself (arms, lens look, light estimation, glasses
  removal, true size), because Snap's servers are blocked here.

### 1.2 The network block on `*.snapchat.com` (TESTED, 02:30 to 02:34)

- `curl` to `www.snapchat.com`, `snapchat.com`, `web.snapchat.com`, `lens.snapchat.com`,
  `lensstudio.snapchat.com`, `accounts.snapchat.com`, `camera-kit.snapchat.com`: all fail
  the secure connection ("SSL: WRONG_VERSION_NUMBER", curl exit 35). The same error came
  from the web reader for `www.snapchat.com/add/sunglasshut`.
- Snap's other names open normally: `ar.snap.com`, `developers.snap.com`, `www.snap.com`,
  `lensstudio.com`, `docs.lensstudio.com`, `camera-kit-api.snapar.com` (404 at its root,
  which is normal for an API).
- In Chrome, opening `https://www.snapchat.com/` and `https://www.snapchat.com/lens` made
  the tab disappear twice (02:31 and 02:33; the browser stayed open, only the tab was gone).
  `watchdog-agent.exe` runs on this PC as a service; whether it or the network does the
  blocking was not looked into. I did not try to get round the block.
- What it means: anything of Snap's that lives on `snapchat.com` (Snapchat for Web, lens
  links, Snapchat's business case studies, possibly Lens Studio's sample downloads and
  sign-in) cannot be reached from this PC as it is set up today. Whether Lens Studio could
  fetch its Eyewear sample through this block is **not known**.
- The same SSL error was seen earlier from this PC for Coverr, Bunny CDN and
  perfectcorp.com (`docs/research/skipped-and-why.md`), so the filter is wider than Snap.

### 1.3 The licence (decided: the owner said yes at 02:50)

Lens Studio's download needs agreement to the **Lens Studio License Agreement** (COMPANY,
read 02:35, `work/pages/snap.com/r7-lensstudio-license.txt`). Points in it that matter here,
in its own words:

- It is "a binding legal agreement", with an arbitration clause and a class-action waiver.
- The licence is "for the sole purpose of: (i) developing a Lens or Lenses ... NO OTHER USE
  OR REDISTRIBUTION OF LENS STUDIO IS ALLOWED", and it is granted for use "in the United
  States and such other territories as authorized by Snap".
- You may not "derive the source code or the underlying ideas, algorithms, structure, or
  organization from Lens Studio".

At 02:36 the tool refused my tick because this is more than a try-on privacy notice. The
owner then said yes (02:50, 1.1a), and the blocker predicted here came true: the sample
download is stopped by the network block (1.1a).

### 1.4 What Snap offers for eyewear today (desk, COMPANY unless marked)

- **Eyewear Try-On sample project in Lens Studio** (developer page, read 02:30,
  `work/pages/developers.snap.com/r7-snap-eyewear-tryon-5x.txt`): "Snapchat: fully
  supported ... Camera Kit Web: fully supported ... Camera Kit Mobile: fully supported".
  Built in: room-light estimation ("generates an environment map in real time from ... the
  Device Camera Input"), "Mask head sides" (a 3D head shape that hides the glasses arm behind
  "hair and ears"), "Hand Occluder", glasses removal that "currently will target regular
  glasses (not shaded)", beautify and skin smoothing, a 3D "visualization" mode when no face
  is found. Glasses "automatically resize to match the user's face"; "True Size" (1 unit =
  1 cm) "is only supported on iPhones with Face ID ... not available on iPads ... or on
  Android devices." Each new frame's 3D model is placed by hand: "Adjust your new model
  transform so it is positioned and scaled correctly on the face occluder."
- **Camera Kit on the web cannot do true depth** (compatibility page, read 02:40,
  `r7-snap-camerakit-compat.txt`): "Face True Depth: Camera Kit Mobile Supported, Camera Kit
  Web Unsupported"; "Ray Tracing: iOS only / Unsupported". So on a website the frame is
  always stretched to the face; true size is impossible there.
- **Snap's own warning about web speed** (web considerations page, read 02:40,
  `r7-snap-camerakit-web-considerations.txt`): "SnapML-powered Lenses, may cause lower
  framerates, especially on Windows devices and mobile platforms"; "The preview window in
  Lens Studio does not accurately reflect how a Lens will perform in a Web browser";
  "Lenses that perform well on mobile apps may struggle in a Web environment". (Glasses
  removal is a machine-learning part, so this warning applies to it: JUDGEMENT.)
- **Price: free.** Snap's guide (26 February 2026, `work/pages/ar.snap.com/r7-snap-guide-web-ar.txt`):
  Lens Studio and Camera Kit let brands "deploy them seamlessly to websites and mobile
  applications — completely free of charge", and "Camera Kit can now be fully monetized".
  Hosted WebAR Lenses: "accessible via link or QR code, with no Snapchat account
  required". But access is gated: "Camera Kit is available through an application and
  approval process ... Snap reviews applications and provides SDK credentials to approved
  developers" (blog of 5 May 2026, `r7-snap-camera-kit-blog-2026.txt`), and a hosted lens
  "must be Approved by Snapchat" (`work/pages/developers.snap.com/r7-snap-hosted-webar-doc.txt`).
- **No try-on business for retailers since 2023**: Snap wound down its AR Enterprise unit
  in September 2023 (r2 section 1.5 has the CEO's words). Camera Kit stayed. What Snap sells
  to eyewear brands today is advertising inside Snapchat (sponsored lenses) plus the free
  kit; nobody at Snap builds a retailer's try-on for it (JUDGEMENT from the pages above).
- **Eyewear brands on Snapchat:**
  - Zenni: COMPANY (Snap newsroom, 28 April 2022, read 02:29,
    `work/pages/newsroom.snap.com/r7-snap-sps2022-arshopping.txt`): "Zenni Optical's AR
    lenses, which used our true-to-size eyewear Lens technology, have been tried on over 60
    million times by Snapchatters and drove a 42% higher return on ad spend compared to
    Lenses without." Snap's figure, 2022; how a "try-on" is counted is not said.
  - Amazon Fashion eyewear (Maui Jim, Persol, Oakley, Ray-Ban, Costa Del Mar) as Snapchat
    Shopping Lenses, November 2022 (PRESS, TechCrunch, in r2 3.17).
  - Clearly (Canada) and Polaroid Eyewear: Snapchat case studies seen as search results
    only (casestudies.com refused with HTTP 429; Snap's own case-study site is on
    `snapchat.com`, blocked here). Not opened: not confirmed by me.
  - Which eyewear brand runs Snap's try-on **on its own website** today: **not found by me**.

### 1.5 Snap's own demo videos of the template (COMPANY material, looked at by me; not a test)

Files from Snap's developer page, saved in `results/rig/snap/company-material/`; sheets
made by me with ffmpeg. Snap chose these clips, so they show it at its best.

- `zoom-eyewear-try-on03.png` (6 frames of `eyewear-try-on03.webm`, 8 s, 199x375 px,
  20 frames a second): a person outdoors wearing her own clear glasses; from the third frame
  her own glasses are gone and the virtual frames sit on the eyes; the frames change by a
  carousel (clear wire, red round, dark sports). Seen: glasses removal works in this clip;
  the frames follow the head when it tilts. Not judgeable at this size: lens reflections,
  shadow, size.
- `zoom-eyewear-try-on11.png` (4 frames of `eyewear-try-on11.webm`, a woman with long hair,
  studio light): round sunglasses; when the head turns, the far arm is hidden by the head and
  the near arm runs back into the hair. Both lenses show the **same bright window
  reflection** in every frame, whatever the room: a stored picture used as reflection,
  not the room's light (JUDGEMENT from the frames). **No shadow of the frame on the face**
  in any of the frames.
- `eyewear-try-on06-...png`: the glasses on Snap's "face occluder", a generic wire-frame
  head with ears; the far arm passes behind it. So the arm-behind-the-ear effect comes from a
  standard head shape, not from the user's own head (JUDGEMENT; matches "Mask head sides").
- `Eyewear_TryOn_4-...png`: the template's switches: "Show Visualization", "Show Try On",
  "Enable True Size", "Mask Head Sides In", "Hand Occluder".
- `sheet-Eyewear_TryOn_8.png`, `sheet-Eyewear_TryOn_9.png`: the editor while adding a frame
  and its carousel icon by hand (Scene Hierarchy, "Try-On Items", "Icon 3").

### 1.6 What the rig test would have recorded, and what is known instead

| Point asked | Known? | From |
|---|---|---|
| Tracks the rendered head | Yes: 96 of 96 captures, four lights (Snap's tracker in Lens Studio, stand-in frame) | TESTED, 1.1b |
| Turn / nod / tilt / near-far / shake behaviour, lag | Follows all five movements; lag NOT MEASURED | TESTED (behaviour only), 1.1b |
| Arm behind the ear | Yes, by a generic head shape ("Mask head sides") | COMPANY docs and picture |
| Lenses, reflections | Lens tint and a reflection; the reflection in Snap's clip looks like a fixed picture | COMPANY clip, JUDGEMENT |
| Light estimation | Claimed: environment map from the camera | COMPANY docs |
| Shadow of the frame on the face | None seen in Snap's clips; not mentioned in the docs | COMPANY clip, JUDGEMENT |
| True size | Only iPhones with Face ID; not Android, not iPad, not web | COMPANY docs (two pages) |
| Glasses removal | Yes, clear glasses only ("not shaded"); worked in Snap's own clip | COMPANY docs and clip |
| Four lights (front, dim, side, back) | Tracking held in all four; looks of the template in these lights NOT TESTED | TESTED (tracking only), 1.1b |
| Speed | NOT MEASURED. Snap itself warns of lower frame rates on the web, "especially on Windows devices" | COMPANY docs |

### 1.7 Advantages, disadvantages, what to learn

Advantages (COMPANY unless marked):
- Free, with a large ready audience inside Snapchat; Zenni's 60 million try-ons (2022).
- One lens runs in Snapchat, in a brand's app and on its website.
- Many realism parts built in: room light, head-side and hand occlusion, glasses removal.

Disadvantages:
- No true size except on iPhones with Face ID; never on the web (COMPANY).
- Every frame's 3D model is placed and scaled by hand, frame by frame (COMPANY). For a shop
  with thousands of frames this is a big job (JUDGEMENT).
- The web version is gated by Snap's approval and is slower than the app (COMPANY).
- Snap stopped serving retailers in 2023 and found web AR "technically complex and
  less-engaging" (COMPANY, r2). A brand on Snap gets a kit, not a service (JUDGEMENT).
- `snapchat.com` is blocked on some networks, like this PC's (TESTED here). A brand
  whose try-on depends on Snap's servers inherits every block on Snap (JUDGEMENT; whether
  Camera Kit on a brand's site needs `snapchat.com` was not checked).

What to learn (JUDGEMENT):
1. Even a company with Snapchat's tracking gives true size only where the phone has a depth
   camera. True size on ordinary phones and laptops is still open, and it is what a glasses
   buyer needs.
2. Hand placement of every 3D frame is the hidden cost of all kit-based try-on. Automatic
   fitting of a new frame's model to the face is worth building.
3. A try-on that runs from the brand's own address (or the product's own) is safer than
   one that runs from a social network's servers, which some networks and offices block.
4. (Added 03:36, from 1.1b; corrected by the lead 03:58 after checker v2) Snap's native
   tracker held our test head in all four lights. That is one tracker in its best case; it
   does not show how web try-ons do in poor light (r5's light runs were not done yet).

## Part 2. The other big platforms. Written 03:40

Network note first (TESTED, 02:43): from this PC the secure connection fails ("curl exit
35", the same block as Snap) for `instagram.com`, `business.instagram.com`, `facebook.com`,
`tiktok.com`, `effecthouse.tiktok.com`, `perfectcorp.com` (and its `yce.`, `demo2.`
names), `youcamapps.com`. These open normally: `meta.com`, `spark.meta.com`,
`pinterest.com`, `google.com`, `developer.apple.com`, `amazon.in`, `amazon.co.uk`,
`makeupar.com` (Perfect Corp's second domain). `amazon.com` answered 503 to a plain
request. So on networks like this one (an office or a filtered connection), social-network
and some vendor try-ons simply do not load.

### 2.1 Summary table

| Platform | Glasses try-on today? | Where it runs | Live or photo | Shopper / brand use | True size | Tested by me |
|---|---|---|---|---|---|---|
| Snap | Yes: Eyewear template, in Snapchat and via Camera Kit on brand apps/sites (COMPANY) | Snapchat app; brand app; web (Camera Kit Web, approval needed) | Live | Brand builds it (free kit); shopper uses Snapchat or the brand's page | Only iPhones with Face ID; never on web (COMPANY) | Tracking TESTED in Lens Studio with a stand-in frame (1.1b); template NOT TESTED (network block) |
| Perfect Corp (YouCam) | Yes (COMPANY; r2 1.1) | Web demo, brand sites, apps | Live (also photo, per r2) | Brand pays (r2) | Claims PD measurement ("AR PD measurement", demo page) | **TESTED, works** with the rendered head, front and back light (2.2) |
| Amazon | Yes, for sunglasses and shoes (COMPANY) | Amazon shopping app only; the UK page says iOS only | Live | Free to sellers with a 3D model (r2 3.17) | Not stated | Desktop pages TESTED: no try-on on the website, only a QR code to the app (2.3) |
| Instagram / Meta | **Not found by me today.** Had a "Try it on" pilot with Ray-Ban and Warby Parker in 2019 (PRESS); third-party AR effects shut down 14 January 2025 (COMPANY) | Instagram / Facebook apps | Was live | Was brand-built effects | Not known | NOT TESTED: sites blocked here, app needs login |
| TikTok | **Not found by me as a TikTok feature.** Brands can publish face effects; Fittingbox made eyewear try-on effects on TikTok in 2022 (COMPANY of Fittingbox) | TikTok app | Live | Brand or agency builds an effect | Not known | NOT TESTED: sites blocked here, app needs login |
| Pinterest | **No glasses found.** Try On covers lipstick, eyeshadow, home decor (COMPANY) | Pinterest phone/tablet app only | Live (camera) | Brand catalogue | n/a | NOT TESTED: app only |
| Google | **No.** Try-On covers "any top, bottom, or dress"; "Lingerie, bathing suits, and accessories aren't supported" (COMPANY) | Search / Shopping / Chrome, signed in | **Photo** (your uploaded picture, made by generative AI) | Automatic for merchants with a feed | n/a | NOT TESTED: needs a Google sign-in |
| Apple | No try-on of its own (not found by me); it is the platform: ARKit face tracking | iPhone / iPad | Live | Developers build on it | Depth only with the TrueDepth (Face ID) camera | Desk only |

### 2.2 Perfect Corp (YouCam), TESTED with the rendered head (02:44 to 02:50)

r5 found Perfect Corp's try-on blocked from this PC (its servers on `perfectcorp.com`).
Perfect Corp also runs `makeupar.com`, which opens here. Its glasses demo
`https://www.makeupar.com/business/showcase/online-service/eye-wear` ("Virtual Try On
Glasses Online. Realistic AI try-on and AR PD measurement") worked:

- Steps: open (load event 786 ms), "Accept All Cookies", the round "TRY-ON" button: a camera
  panel opens with the rendered head, a "PD 65" readout on the left, a frame row (Adrian,
  Howell, Leslie, Frances ...), S / M / L size buttons and a "Lens Tint" switch. No consent
  screen was shown. Picked "Howell".
- Front light (`results/rig/platforms/perfectcorp/front/sheet-front.png`, 24 screenshots
  1.5 s apart; close-ups `front/zoom-6.png`): a loading circle for the first 2 shots, then
  glasses on the eyes in **22 of 22** shots: turn (the near arm runs back to the ear, the far
  arm hidden), nod, tilt, near. Glasses appeared 2 to 4 s after the frame was picked.
- Back light (`back/sheet-back.png`): glasses on in **23 of 23** shots after the loading circle.
- Looked at by me: both sheets and the six close-ups. Dim and side light: **not run** (time).
- Seen (JUDGEMENT from the pictures): the lenses carry a strong whitish-pink glare that
  hides the eyes in most shots, which no real clear lens does indoors; no shadow of the
  frame on the face; the frame is a proper 3D model with arms. "PD 65" was on screen before
  any frame was chosen; whether it is measured or a default was not checked (the rig head's
  real size is not known, rig README).
- Not measured: lag, placement error, speed (r6's method could be applied to this address).

### 2.3 Amazon, desktop website TESTED (02:53 to 02:59)

- `amazon.co.uk/virtualtryon` in Chrome (`results/rig/platforms/amazon/01_uk_virtualtryon.png`,
  `02_uk_virtualtryon_faq.png`): a QR code and "To view virtual Try-On shoes, open your camera
  and scan the QR code. Currently only available on our IOS shopping app. Android coming
  soon." FAQ: "visualize how fashion products (such as shoes and sunglasses) will look on
  you"; "open the Amazon shopping app on iOS (models 7 and newer)"; "Your photos are stored
  only on your device and are not uploaded to or stored by Amazon." Listing: "1-12 of 284
  results for Virtual Try On", all shoe brands in the filter. So **no try-on on Amazon's
  website**; the app only. Amazon's seller page (r2 3.17) says "iOS and Android": Amazon's own
  pages disagree.
- `amazon.in/virtualtryon`: "Page Not Found" (`03_in_virtualtryon.png`). A search on amazon.in
  for "virtual try on sunglasses" gives 295 results, but that is a text match, not proof
  of a try-on in India. Try-on in Amazon India's app: not checked (needs a phone).

### 2.4 Instagram / Meta (desk)

- COMPANY (Meta's own Spark page, read through the web reader, 02:42): announced 27 August
  2024; "effective Tuesday, January 14, 2025" Meta shut "Meta Spark's platform of third
  party tools and content"; "AR Effects owned by Meta will continue to be available".
  Shopping or try-on: not mentioned on that page.
- PRESS (search results, 2019): Instagram's "Try it on" pilot with MAC, NARS, **Ray-Ban and
  Warby Parker**, built on Spark AR; Bollé and Coach ran sunglasses AR effects or ads. Since
  third-party effects ended in 2025, brand-made glasses try-on on Instagram/Facebook is gone
  unless Meta kept a first-party version: **not found by me**.
- Not tested: `instagram.com` and `facebook.com` are blocked on this network; the apps need
  a login.

### 2.5 TikTok (desk)

- COMPANY of Fittingbox (3 June 2022, `work/pages/www.fittingbox.com/r7-fittingbox-tiktok-effect.txt`):
  "has recently launched its first virtual try-on effect on ... TikTok"; "the tech company
  has created several effects for major eyewear brands" on social media.
- A TikTok feature for glasses try-on in TikTok Shop: **not found by me** (2 searches;
  only vendor pages claiming "TikTok Shop" integration). Effect House (TikTok's free AR
  tool) left beta in 2023 (PRESS); no closure found by me.
- Not tested: every TikTok address is blocked on this network.

### 2.6 Pinterest (desk)

- COMPANY (Pinterest help page "Try On", Thai copy read through the web reader, 02:42): Try
  On is for lipstick, eyeshadow and home decor; "Only some pins can use Try On"; it needs a
  phone or tablet (and Google Play Services for AR on Android). The English address of the
  same help page now opens Pinterest's general help (`work/pages/help.pinterest.com/r7-pinterest-try-on.txt`);
  the Thai page's address ends in "try-on-archived". Glasses: **not found by me**.

### 2.7 Google (desk)

- COMPANY ("How the Google Try-On tool works", `work/pages/support.google.com/r7-google-tryon-tool.txt`):
  "Search for any top, bottom, or dress on Google. Lingerie, bathing suits, and accessories
  aren't supported." It works on "a single image of themselves" (generative, photo, not
  live), needs a signed-in account, age 18+, and a list of countries that includes India.
  The same in Chrome ("Try on clothes virtually in Chrome", `r7-google-chrome-tryon.txt`):
  "replace the image of the model from the website with your uploaded picture".
- Merchant side (`r7-google-merchant-apparel-vto.txt`): apparel try-on is automatic for
  brands with a shopping feed. **Glasses are not covered**.

### 2.8 Apple (desk; platform only)

- COMPANY (Apple developer documentation for ARKit face tracking,
  `work/pages/developer.apple.com/r7-apple-arfacetracking.txt`): "Face tracking supports
  devices with Apple Neural Engine in iOS 14 and iPadOS 14 and requires a device with a
  TrueDepth camera on iOS 13". Real depth of the face comes only from the TrueDepth (Face
  ID) camera; this is why Snap's true size works only on Face ID iPhones (1.4). A glasses
  try-on of Apple's own: not found by me.

### 2.9 What to learn from the big platforms (JUDGEMENT)

1. **The big platforms have stepped back from glasses try-on for shops**: Snap closed its
   retail unit (2023), Meta closed third-party effects (2025), Pinterest's Try On has no
   glasses, Google leaves out accessories, Amazon keeps it inside its iOS app. A brand's own
   website is left to specialists: that is the space for our product. The same facts warn
   that the platforms did not find it worth the cost, so the business case must be proven
   (r3's pains), not assumed.
2. **Tracking still matters; realism and size matter too.** (Corrected by the lead 03:58
   after checker v2. It said "Tracking is no longer the hard part ... both trackers held our
   test head through back and dim light"; Perfect Corp was never run in dim light, and
   Snap's run was native, not web.) Snap's and Perfect Corp's trackers held the head in the
   lights tried; several live web products still lose the face on fast moves (r5:
   Fittingbox, Zenni and Mister Spex on the fast shake; KiXR at normal distance and on
   turns; GlassOn never drew a frame). Beyond tracking, what separated products in the
   pictures was the lens look (Perfect Corp's lens glare hides
   the eyes), no shadow anywhere, and true size, which only depth cameras give today.
3. **Deliver from the brand's own address and keep the face on the device.** Social and
   vendor domains are blocked on filtered networks like this PC's (Snap, Instagram,
   TikTok, Perfect Corp); and Amazon now tells shoppers "Your photos are stored only on your
   device", the answer to the privacy class action in r2 3.17.

## Part 3. Clean-up, and what this work did not answer. Written 03:41

Removed (03:36 to 03:41):
- Lens Studio closed (test project discarded, 03:36:26) and uninstalled with its own
  uninstaller (`scripts/rig/snap/uninstall-lensstudio.ps1`, log
  `logs/r7-lensstudio-uninstall.log`). Checked 03:39: `work/tools/LensStudio` gone (with the
  copied `vc_redist.x64.exe`; setup had only copied it, never run it), the Start-menu folder
  `C:\ProgramData\...\Snap Inc` gone, `HKLM\...\Uninstall\{B954B84D-...}_is1` gone,
  `HKCR\LensStudio` gone.
- Deleted by me: the installer `work/downloads/lensstudio/` (788,856,176 bytes), my temp
  folders `work/tmp/lensstudio`, `work/tmp/r7-setup`, `work/check/r7`, my Chrome profile
  `work/chrome-rig/snap`, and the two folders Lens Studio's run made on C:
  (`C:\Users\Lenovo\AppData\Local\Snap`, 167 files, 3,357,362 bytes; `...\Roaming\Snap`, 34
  files, 1,509,027 bytes; both created 03:01 by my run). `work/busy/r7-heavy.txt` removed.
- **Left on C:**: `C:\Users\Lenovo\AppData\Local\Temp\is-T8XE98PASE-uninstall.tmp` (the
  uninstaller's own copy, 5,016,656 bytes). It belongs to the administrator process, so my
  delete was refused ("Access to the path is denied"); Inno Setup normally removes it itself
  or at the next restart.
- Kept (cited above): screenshots in `results/rig/snap/` and `results/rig/platforms/`, the
  saved pages in `work/pages/`, the scripts in `scripts/rig/snap/`, the logs `logs/r7-*`.

What this work did **not** answer:
- Snap's Eyewear Try-On template itself (arms, lenses, light estimation, glasses removal,
  true size, its speed): blocked by the network, not by Snap. It could be tested from a
  network that reaches `*.snapchat.com`, or with Snap's sample project copied in by hand.
- Snap's speed or lag: not measured (no frame-accurate method inside Lens Studio was set up).
- Perfect Corp in dim and side light, and its lag and placement: not run.
- Instagram, TikTok, Pinterest, Google try-ons by hand: blocked here, app-only, or need a
  login; none offers glasses except through brand-made effects (Instagram until 2025, TikTok).
- Amazon's app try-on for glasses: not tested (needs a phone and the iOS app).
- Whether `watchdog-agent.exe` or the network causes the blocks: not looked into.

Note on my own mistakes in this run: I appended rows to `skipped-and-why.md` once with a
shell here-document (02:40), which the NEXA-4 rules forbid for code; later rows used the
editor. In `capture-series.ps1` a height variable `$H` was overwritten by the window handle
`$h` (PowerShell ignores case), the NEXA-4 rule 7 mistake; found by its error and renamed
before any result was taken. A read-back call set Lens Studio's position X to 7 by mistake
(an empty argument was dropped); it was set back to 0 before any capture.

FINISHED 03:41

