# What "4D" means, where it really matters, and what it could mean for glasses try-on

Written 2026-12-11, 10:27 (clock), by the lead, after the owner asked: "what is 4d ... is this
possible to turn from 3d to 4d ... where is the actual use case that is very important, what
problem it is solving". Searched first; the two pages most relevant to glasses were opened and
saved (`work/pages/3dmd.com/4d-3dmd-device-fit.txt`,
`work/pages/www.warbyparker.com/4d-warby-low-bridge.txt`). Everything else rests on search
results and is marked so. Nothing here was tested by us.

## 1. What 4D is

**4D = 3D + time.** A 3D shape that moves or changes, captured or shown as a sequence. Not a
fourth direction in space.
- Evidence: "adds the concept of time to a 3D representation to show how a scene changes over
  time"; a survey: "3D geometry evolving over time while exhibiting motion and interaction".
- Source: https://en.wikipedia.org/wiki/4D_reconstruction ; https://arxiv.org/pdf/2507.21045
  (search results, 2026-12-11 10:20).

## 2. Where 4D is used, and the problem it solves in each field

**Medicine, 4D CT for radiotherapy.** Problem: a normal 3D scan blurs a tumour that moves with
breathing, so the radiation plan is wrong. 4D CT scans the whole breathing cycle.
- Evidence: motion "causes artifacts that lead to erroneous anatomical information that
  propagates as a systematic error during planning and delivery"; 4D CT sorts images by
  breathing phase. Limit: irregular breathing still causes artifacts.
- Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC4153750 ; Siemens Healthineers page (search
  results, 10:20).

**Faces, 4D face and head capture (3dMD, a camera-rig company).** Problem: one 3D photo catches
one moment; doctors and designers need the face while it talks, smiles and chews.
- Evidence (COMPANY, read 10:26): "Wearable design traditionally relies on static 3D scans ...
  But people move. They talk, chew, turn, look down, and express. A device that fits perfectly
  on a static 3D scan can shift, pinch, or lose optical alignment during natural daily use."
  Used for facial palsy, cleft and orthodontic work (search results). It is a multi-camera
  hardware rig ("5 MCUs" to "12 MCUs").
- Source: https://3dmd.com/?p=6904 (saved copy above).

**Film, VR, sports replays: 4D Gaussian splatting (moving 3D scenes you can view from any
angle).**
- Evidence (PAPER): "30 FPS at a resolution of 1352×1014 in real datasets", "up to 82 FPS at
  800×800" on synthetic data, on an RTX 3090 graphics card (a large desktop GPU).
- Source: https://arxiv.org/abs/2310.08528 (search result, 10:21).

**Cars, 4D radar.** Here the fourth value is speed, not time: range, azimuth, elevation and
velocity.
- Source: https://arxiv.org/pdf/2306.04242 (search result, 10:22).

**Manufacturing, 4D printing.** Printed objects that change shape over time when heat, light or
water acts on them.
- Source: https://builtin.com/3d-printing/4d-printing ; https://arxiv.org/pdf/1810.10376 (search
  results, 10:22).

**Construction, 4D BIM.** A 3D building model linked to the work schedule ("an animated
construction schedule").
- Source: https://www.procore.com/library/4d-bim (search result, 10:22).

**The pattern (JUDGEMENT, from the items above):** 4D pays only where something moves or changes
and a single 3D snapshot gives a wrong answer because of that movement: the tumour moves with
breathing, the face moves when talking, the scene moves in a video.

## 3. What 4D could mean for glasses try-on

**A live try-on is already "3D over time" in the plain sense:** it finds the head's 3D position
in every camera picture and draws the 3D frame (our measurements: 15 to 30 pictures a second,
`docs/07-LIVE-3D-GLASSES-TRY-ON-RESEARCH-REPORT.md` section 8). So "turning 3D into 4D" is not one switch. Three different
things could be meant:

**3a. Fit while the face moves (the frame slides, rests on the cheeks, lifts when smiling).**
- Evidence the problem is real (COMPANY, read 10:26): Warby Parker: on lower or flatter nose
  bridges "standard frames may slide, rest on the cheeks, or sit too low on the face"; "Your
  frames slide down within minutes, no matter how often you push them up." 3dMD (quoted in
  section 2) says a device fitting a static scan "can shift, pinch, or lose optical alignment".
- Not found by us: any glasses try-on that shows the frame moving on the face, or warns that it
  will slide or touch the cheeks. A search found only retailer advice and patents on predicting
  where glasses touch a 3D head (US patents 11600051, 12718493: titles only, not read).
- Against: needs the shopper's real nose and cheek shape while moving, and each frame's weight,
  nose-pad shape and grip; no such data source was found. Our test head cannot smile or talk
  (it is a rigid scan with closed eyes), so we cannot test this yet.

**3b. A recorded moving 3D copy of the shopper's head (a "4D avatar"), built once from a short
phone video, then viewed with any frame, from any angle, later or by someone else.**
- Evidence it is becoming possible (PAPERS, search results 10:23, not read in full): GAF builds
  animatable 3D head avatars from smartphone videos (Dec 2024); UIKA renders at about 220 FPS
  on the authors' hardware; AGORA reports 60 FPS on phones but makes generic avatars, not a
  given person.
- Pains it could answer: trying for someone else (`docs/07` row 2.8), glasses wearers who
  cannot see without their glasses (row 2.5: record once without glasses, view later with them),
  the side view a shopper cannot see in a mirror.
- Against: Ditto's recorded try-on lost to live try-on, and a client moved "from our legacy
  recorded Virtual Try-On technology to Fittingbox's live Virtual Try-On" (`docs/07` row 4.5).
  So recorded alone repeats that failure; it could only be an addition to live. Licences of
  the research code and the time to build the avatar on a cheap phone: not checked.

**3c. Using time inside the tracker (predicting the head's next position, keeping the frame
steady, finding the face again quickly).**
- Evidence it matters: Fittingbox lost the glasses for about 3 s on every fast head shake in our
  tests (`docs/07` row 4.15).
- Honest note (JUDGEMENT): this is better tracking, not a new "4D product"; calling it 4D would
  be marketing.

## 4. Traps (JUDGEMENT, from the evidence above)

- "4D" as a selling word: shoppers and sellers buy fit, look and speed, not a dimension count.
- 4D capture rigs (3dMD) are hardware; the owner does not want hardware products.
- Real-time 4D scene rendering is reported on large desktop graphics cards (RTX 3090), not on
  "any user PC".

## 5. Not checked

- 4D ultrasound: one search found nothing usable.
- No paper on simulating glasses sliding on a moving face was found by one search; more
  searching is needed before saying it does not exist.
- None of the avatar papers' code, licences or phone speeds were checked.
