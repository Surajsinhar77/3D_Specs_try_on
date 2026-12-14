# 4D: the open questions left by r11, closed as far as the evidence allows

Researcher r16. Started 2026-12-11, 11:56 (clock). Deadline 13:00.

Why this file: r11 (`docs/research/r11-4d-fit-while-moving.md`) ended with a list "Not found /
not checked". The owner asked: "for 4d all research completed? if not then why ... have said
completed?". It was not completed. This file takes those open questions one by one.

How to read this file: each statement is a block with the evidence (a quote or a number), the
source (link, time read, saved copy), and a label: PAPER, COMPANY (a company or an author about
its own work, including licence files), POST (a forum or shopper post), JUDGEMENT (my own
reasoning; it names the statements it rests on). "Not found by me" means my searches did not find
it, not that it does not exist. Nothing here was tested hands-on; no model or dataset was
downloaded.

## Question 3. RealDenseFace: licence of code and model, speed on a laptop or phone, is the code public?

Short answer: the code and the trained model files are public and both are labelled MIT (a licence
that allows company use). But the code needs the older FLAME 2023 file, which forbids company use,
the model was trained on datasets that forbid company use, and it runs only on an NVIDIA graphics
card. No speed on a laptop or a phone is given anywhere I read.

**3.1** The code is public, under the MIT licence, from Zhejiang University
- **Evidence:** GitHub repository LinzhouLi/RealDenseFace, "Official implementation of
  \"RealDenseFace: Real-time Monocular 3D Face Reconstruction from Dense UV-space Priors\"";
  licence "MIT License", file text "MIT License Copyright (c) 2026 Li Linzhou". Authors "Linzhou
  Li, Tianjia Shao, Kun Zhou, State Key Lab of CAD&CG, Zhejiang University". News: "2026-08-12:
  Inference and fitting code with pretrained models released"; "2026-10-27: Model weights and
  training data (Ava256) released on Hugging Face"; "2026-11-03: Hugging Face Demo released".
  72 stars, last push 2026-11-03.
- **Source:** the link was found in the project page's script
  (https://gapszju.github.io/RealDenseFace/, read 11:58; saved
  `work/pages/gapszju.github.io/realdenseface-project-main.js`, the line `code:"https://github.com/LinzhouLi/RealDenseFace"`).
  github.com itself did not resolve on this PC at 11:58 (name lookup failed), so the repository
  was read through GitHub's public API at 12:00: saved
  `work/pages/api.github.com/realdenseface-repo.json`, `realdenseface-readme.md`,
  `realdenseface-LICENSE.txt`
- **Label:** COMPANY (the authors about their own work)

**3.2** The trained model files on Hugging Face are also labelled MIT, but the code tells the user
to fetch the older FLAME 2023 file, which forbids company use
- **Evidence:** model card: "license: mit"; "The FLAME model `flame2023.pkl` must be obtained
  separately from the official website under its license. Third-party resources retain their
  respective licenses." The README's file layout needs `weights/flame/flame2023.pkl`. r11 statement
  3.1 records that FLAME versions other than "FLAME 2023 Open" say "Any other use, in particular
  any use for commercial ... purposes is prohibited". The image encoder is "DINOv3" (Meta's); its
  licence was not checked by me.
- **Source:** https://huggingface.co/LinzhouLi/RealDenseFace (read 11:59 to 12:00 through
  https://huggingface.co/LinzhouLi/RealDenseFace/raw/main/README.md and the model API; saved
  `work/pages/huggingface.co/realdenseface-model-README.md`, `realdenseface-model-api.json`);
  README in 3.1; r11 3.1
- **Label:** COMPANY (licence labels and README)

**3.3** The model was trained on three studio datasets; at least two forbid company use
- **Evidence:** paper: "we use three studio-captured datasets for prior network training: AVA-256
  [26], NPHM [14], and FaceScape [46]"; "approximately 349K, 384K, and 244K training images from
  AVA-256, NPHM, and FaceScape, respectively". The authors' own copy of the AVA-256 part: "license:
  cc-by-nc-4.0" (NC = non-commercial). FaceScape: "only released for non-commercial research use"
  (r11 3.3). NPHM's licence: not checked by me.
- **Source:** paper HTML, saved `work/pages/arxiv.org/realdenseface-arxiv-html.txt` line 154 (read
  by me 12:00); https://huggingface.co/datasets/LinzhouLi/RealDenseFace-Ava256 (read 11:59 to 12:00 through
  its raw README; saved `work/pages/huggingface.co/realdenseface-ava256-dataset-README.md`)
- **Label:** PAPER and COMPANY

**3.4** Speed: only on an RTX 4090; the code needs an NVIDIA card with CUDA
- **Evidence:** paper: "real-time online tracking at 84 FPS on an RTX 4090 GPU"; "the full
  single-image pipeline takes 0.18 s when camera intrinsics are unknown"; offline sequence "0.045s
  versus 1.105s per frame" for VHAP; "We implement the Gauss-Newton solver as a set of fused CUDA
  kernels that run entirely on the GPU". README requirements: "PyTorch with CUDA support"; "An
  NVIDIA GPU and a CUDA toolkit". No laptop, CPU, browser or phone number is in the paper text I
  searched (words searched: cpu, iphone, mobile, laptop, fps).
- **Source:** saved paper text lines 58, 65, 292, 1009; README (3.1)
- **Label:** PAPER and COMPANY. **JUDGEMENT:** as published it cannot run on our laptop (Intel
  graphics, no NVIDIA card) or in a browser; the idea (a small Gauss-Newton fit with an identity
  shared across keyframes) could be rewritten, but that is our work, not theirs.

**3.5** What this means for us
- **Label:** JUDGEMENT, resting on 3.1 to 3.4. The MIT label on the code and the weights is not
  enough for a product: the code depends on the non-commercial FLAME 2023 file, and the weights were
  learned from non-commercial data. The safe route is to read the method, then re-train on our own
  or licensed data with FLAME 2023 Open (whose expression conversion code exists, r11 3.1). Whether
  a model trained on non-commercial data may be sold is a legal question I did not answer.

Status: ANSWERED (code public, MIT; weights MIT but tied to non-commercial FLAME and data; speed
only on an RTX 4090; no laptop or phone number exists in the paper or README)

## Question 1. How far do glasses slip on the face, in millimetres, while talking, smiling, walking?

Short answer: a 2026 study measured it with motion capture on 35 people doing ten everyday tasks:
the average slip was between 0.26 mm and 4.05 mm depending on the task. It used eye-tracking
glasses and smart glasses, not ordinary spectacles. Which task gave which number is in the full
paper, which did not open for me. For ordinary spectacles, and for nose-pad pressure, no measured
study was found by me.

**1.1** Glasses-shaped devices slip 0.26 to 4.05 mm on average, depending on what the wearer does
- **Evidence:** Niehorster, Pettenella, Marano, Carminati, Merigo and Nyström, "Slippage of
  head-worn glasses during real-world behavior: an examination, dataset and testing protocol",
  Proceedings of the ACM on Computer Graphics and Interactive Techniques 9(2), article 20, 19 pages,
  published 2026-06-01. Abstract: "Wearable eye trackers and other glasses move on the wearer's
  face."; "we report on the movement of two eye trackers and two smart glasses on the wearer's
  head, recorded using a motion capture setup while thirty-five participants performed ten tasks.
  Across tasks, average slippage ranged between 0.26–4.05 mm and 0.10–1.81 deg. Slippage differed
  between tasks, but not headsets. We make the slippage data openly available to inform wearable
  designers". It also evaluates "a proposed three-task testing battery designed to approximate
  real-world slippage".
- **Source:** https://lup.lub.lu.se/record/3804e2e1-17fd-4986-a54b-c2e0b3640bf4 (Lund University's
  record; read 12:01, after one name-lookup failure at 11:57; saved
  `work/pages/lup.lub.lu.se/lund-slippage-head-worn-glasses-2026.txt`). DOI 10.1145/3803534.
- **Label:** PAPER (abstract only). Which ten tasks, which task gave 4.05 mm, and whether smiling
  was one of them: NOT read. The full text at dl.acm.org failed on this PC (name lookup failed in
  the web reader at 11:58; "SSL: WRONG_VERSION_NUMBER" in our page script at 12:01).

**1.2** The earlier study by the same group: talking and raising the eyebrows already move such
glasses enough to add 0.8 to 3.1 degrees of gaze error (already in r11 1.14)
- **Evidence:** "the other systems exhibited significant errors (0.8–3.1° increase in gaze
  deviation over baseline) even for the small amounts of glasses movement that occurred during the
  speech and facial expressions tasks"
- **Source:** r11 statement 1.14 (saved `work/pages/pmc.ncbi.nlm.nih.gov/pmc7280360-eyetracker-slippage.txt`)
- **Label:** PAPER

**1.3** For ordinary spectacles, a measured slip in millimetres, a measured change of the distance
between lens and eye during wear, and a nose-pad pressure number: not found by me
- **Evidence:** three searches (11:56 to 12:02) on spectacle frame slippage and vertex distance,
  on eye-tracker slippage, and on nose-pad contact pressure. They found optician teaching notes
  (a rule of thumb for the power change when the lens moves away from the eye, not opened), patents
  on measuring pad forces (US 4873994: sensors for "about 1 to 100 mN", seen in a search summary
  only, not opened), and studies of the temple clamping force (Zhang et al., not opened).
- **Label:** JUDGEMENT (a record of what was not found)

**1.4** What this means for us
- **Label:** JUDGEMENT, resting on 1.1 to 1.3. Glasses do move on a moving face by up to about
  4 mm on average in some everyday task; a frame that slides 4 mm down the nose is visible in a
  mirror. So a try-on that draws the frame glued to one spot is wrong by up to that much while the
  shopper talks or moves. This study used heavier, electronic glasses; ordinary spectacles may slip
  more or less (not measured). Its open dataset is the one piece of real slip data found; its
  licence and download place were not read (the full paper did not open).

Status: PARTLY ANSWERED (a measured range of 0.26 to 4.05 mm exists for glasses-shaped devices; the
per-task numbers, smiling, ordinary spectacles and nose-pad pressure: not found by me)

## Question 2. How many people have a low or flat nose bridge?

Short answer: no study found by me gives a share of people with a "low bridge" in any population.
What exists: measurements showing that the nose is shaped differently by group (wider in Asian and
African groups than in North American white people; flatter in Hong Kong Chinese than in
Caucasians), an Indian study made for spectacle frame design that says Indian frames should sit
"low and inclined", and sellers saying low bridges occur in every group.

**2.1** The largest international comparison found: the nose was "very or extremely significantly"
wider in Asian and Black groups than in North American white people
- **Evidence:** Farkas et al., Journal of Craniofacial Surgery 16(4), 615-646, 2005: "The study
  group consisted of 1470 healthy subjects (18 to 30 years), 750 males and 720 females"; "Nose
  heights and widths contrasted sharply: in relation to NAW the nose was very or extremely
  significantly wide in both sexes of Asian and Black ethnic groups. Among Caucasians, nose height
  significantly differed from NAW in three ethnic groups, with one shorter and two greater. In the
  Middle Eastern groups nose width was identical to those of NAW but the height was significantly
  greater." (NAW = North America whites.) The study measured nose length and width, not how high
  the bridge stands out from the face.
- **Source:** https://avesis.omu.edu.tr/yayin/8ae669cb-3f4f-4b93-bcf5-b3193aeefce1/international-anthropometric-study-of-facial-morphology-in-various-ethnic-groups-races
  (abstract on a university record page; read 12:02; saved
  `work/pages/avesis.omu.edu.tr/farkas-2005-international-facial-anthropometry.txt`)
- **Label:** PAPER (abstract only; tables not read)

**2.2** An Indian study made for spectacle design (455 adults) gives the nose width and the angle of
the nose sides, and says Indian frames should sit "low and inclined"; it gives no bridge height
- **Evidence:** Maseedupalli et al., Indian Journal of Ophthalmology 2023: "To establish the
  normative data of the head and face measurements needed to design an appropriate spectacle frame
  for the Indian population"; "455 normal Indian adults, 252 males, and 203 females aged 20 to 40";
  "Seventy-two percent of the subjects were from South India". Measured on photographs with ImageJ:
  nose width "15.6±2.2" mm, frontal angle of the nose "29.4±2.7" degrees, inner distance between
  the eye corners "31.9±3.31" mm. "Indian females showed smaller frontal angles when compared to
  Chinese. These data suggest that the frame front should set low and inclined to the face when
  designing a spectacle frame." "Indians have a smaller inter-canthi distance, face width, outer
  inter-canthi distance, and frontal angle of the nose." Reasons for stopping spectacles, from its
  references: "inappropriate fit of spectacles on the face", "marks on the nose", "heavy weight".
- **Source:** https://pmc.ncbi.nlm.nih.gov/articles/PMC10230005/ (read 12:01; saved
  `work/pages/pmc.ncbi.nlm.nih.gov/pmc10230005-indian-head-face-anthropometry-spectacle.txt`)
- **Label:** PAPER. A share of Indians with a low bridge: not given.

**2.3** Hong Kong Chinese noses were measured as "broader and flatter" than North American
Caucasian noses
- **Evidence:** a search summary of Jayaratne, Deutsch and Zwahlen (3D photogrammetry): "Chinese
  nasal measurements are broader and flatter than those reported for North American Caucasians";
  "nasal tip protrusion (sn-prn) and nasal bridge length (n-prn) for both genders was statistically
  smaller in Chinese than Caucasians".
- **Source:** https://repository.hku.hk/bitstream/10722/196268/1/Content.pdf (search result
  12:02; the PDF did not open: name lookup failed at 12:02)
- **Label:** PAPER, NOT confirmed (search summary only, no saved copy)

**2.4** Sellers say low bridges occur in every group; a seller's working test is "level with or
below your pupils"
- **Evidence:** search summaries of GlassesUSA: low-bridge frames are also called "Asian fit
  glasses, universal fit glasses, low bridge glasses or low nose bridge glasses", and "low nose
  bridges cross all ethnicities"; a retailer's test: "the bridge of your nose is situated level
  with or below your pupils". All About Vision (r11 4.3): "there are many non-AAPI people who could
  benefit from Asian fit frames". The 2025 review (r11 4.4): "Over 80% of eyewear designs are based
  on European and North American facial measurements".
- **Source:** https://glassesusa.com/low-bridge-blog (our page script got "HTTP 247" and an empty
  page at 12:02, a bot check; saved `work/pages/glassesusa.com/glassesusa-low-bridge-blog.html`);
  r11 4.3, 4.4
- **Label:** COMPANY (GlassesUSA NOT confirmed: search summary only) and PAPER (r11 4.4)

**2.5** A count or share of people with a low or flat nose bridge, in India or anywhere: not found
by me
- **Evidence:** five searches (12:00 to 12:03) on nasal bridge height by population, East Asian
  against Caucasian nose depth, the share of low-bridge customers, SizeChina (a 3D survey of 2000
  Chinese heads, which reports rounder heads and flatter foreheads, not a nose-bridge share), and
  Farkas.
- **Label:** JUDGEMENT. A "low bridge" is not a yes-or-no trait but one end of a continuous
  measurement, so studies give averages by group, not a share of "low-bridge people"; a share would
  need a cut-off that sellers define (such as "level with or below the pupils") and nobody found by
  me has counted.

Status: PARTLY ANSWERED (group differences measured, Indian frame-design study found; a share of
people with a low bridge: not found by me)

## Question 6. Do MediaPipe's 478 face points include the ears?

Short answer: no, by Google's own description. The model card defines the points as eye and lip
corners, eyebrows, irises, face contours, cheeks and forehead; ears are not named, the model sees
only a cropped face, and it is not meant for heads turned more than 80 degrees. So for the arms of
the glasses, the ear position must come from somewhere else (a head model fitted to the face, as
Snap's "invisible head shape" does, docs/07 10.17).

**6.1** Google's model card names the face regions the points cover; ears are not among them
- **Evidence:** "Facial surface represented as 478 3D landmarks"; "Facial landmarks are 2D (x, y)
  or 3D (x, y, z) coordinate locations of facial features, such as lips or eyes corners, points on
  the eyebrows, irises and face contours and intermediate points on cheeks and forehead." Input:
  "Image of cropped face with 25% margin on each side, and resized to 256x256." Not suitable for
  faces "looking away from the camera (more than 80°)", "inclined from the vertical orientation
  (more than 8°)", or "only partially visible (less than 50% of the face)". "Model version
  09/15/2022 ... predicts 10 additional iris landmarks" (468 + 10 = 478, arithmetic). Authors Geng
  Yan and Ivan Grishchenko, Google; "Apache License, Version 2.0".
- **Source:** `evidence/sources/google-mediapipe-face-mesh-v2-model-card.pdf`, text extracted by me
  between 12:02 and 12:04 with `scripts/r16_pdf_text.py` into
  `evidence/sources/google-mediapipe-face-mesh-v2-model-card.pdf.txt` (pages 1, 2 and 6). The word
  "ear" does not occur in the card's text as a body part (searched by me). The saved Face
  Landmarker guide (`work/pages/ai.google.dev/mediapipe-face-landmarker-guide.txt`) also does not
  contain the word "ear" or "ears" (searched by me, 12:04).
- **Label:** COMPANY (Google's model card). JUDGEMENT: "not named" plus "cropped face" means the
  ears are not covered; a sentence from Google saying "ears are excluded" was not found by me.

**6.2** The same card gives the point error by world region; South Asia is mid-table
- **Evidence:** mean absolute error in tracking mode, as a percent of the distance between the eye
  centres: "Southern Asia 2.97", "Eastern Asia 2.22", "Europe 3.17", "Northern America 3.13",
  "Central America 3.27" (the worst), "Melanesia + Micronesia + Polynesia 2.06" (the best), "Total
  for all regions 2.62"; on the first picture ("Reacquisition mode") the total is "3.24". "When
  degrading the environment light, noise, motion or face overlapping conditions one can expect
  degradation of quality and increase of 'jittering'".
- **Source:** same model card text, page 5 and page 2
- **Label:** COMPANY. JUDGEMENT (arithmetic, assuming an eye-centre distance of about 60 mm, a
  value I did not measure): 2.62% is about 1.6 mm of error per point in the picture, which is the
  same size as the slip in Question 1, so per-picture points alone cannot show a 1 to 2 mm slide.

Status: ANSWERED (ears not covered, by Google's own definition of the points; no explicit "ears
excluded" sentence found)

## Question 4. NeRSemble and D3DFACS: may a company use them?

Short answer: D3DFACS (in the form handed out by the FLAME team) is non-commercial only. NeRSemble's
terms sit inside a Google sign-in form and could not be read without a login; the data repository
gives no licence. So neither is usable for the product on the evidence found; Multiface is already
known to be non-commercial (r11 3.3).

**4.1** The D3DFACS face-movement scans, as registered and handed out by the FLAME team, forbid
company use
- **Evidence:** "Data License. For non-commercial and scientific research purposes"; "the
  registered D3DFACS data"; "To use the data for the sole purpose of performing non-commercial
  scientific research. Any other use, in particular any use for commercial purposes, is
  prohibited. This includes, without limitation, incorporation in a commercial product, use in a
  commercial service, or production of other artifacts for commercial purposes including, for
  example, 3D models, movies, or video games." Citation asked: "Cosker2011" (the original authors).
- **Source:** https://flame.is.tue.mpg.de/datalicense.html (read 12:05; saved
  `work/pages/flame.is.tue.mpg.de/flame-data-license-d3dfacs.txt`)
- **Label:** COMPANY (the licence page). The original D3DFACS release by its authors (Cosker,
  Krumhuber, Hilton, 2011): its own terms were not found by me.

**4.2** NeRSemble: access only by a request form; the terms are inside it and could not be read
without a Google sign-in; the code repository has no licence
- **Evidence:** data repository README: "Request access to the NeRSemble dataset:
  https://forms.gle/rYRoGNh2ed51TDWX9"; "Once approved, you will receive a mail with the download
  link". GitHub's record of the repository tobias-kirschstein/nersemble-data: `"license":null`.
  The form answered "HTTP 401 Unauthorized" to the web reader (12:05; a sign-in is needed, and the
  brief forbids logins); our page script could not look up docs.google.com (12:05). The project
  page (tobias-kirschstein.github.io/nersemble) did not resolve on this PC (12:06, both routes).
- **Source:** https://github.com/tobias-kirschstein/nersemble-data (saved earlier by r11:
  `work/pages/github.com/nersemble-data-github.txt`, lines 141 to 146; README read again by me
  through GitHub's API at 12:05, saved `work/pages/api.github.com/nersemble-data-readme.md`,
  `nersemble-data-repo.json`)
- **Label:** COMPANY. Terms: NOT read. A search result offered only the assistant's memory that it
  is "non-commercial", which is not evidence and is not used here.

**4.3** What this means for us
- **Label:** JUDGEMENT, resting on 4.1, 4.2 and r11 3.3. Every moving-face dataset whose terms could
  be read (VOCASET, COMA, Multiface, FaceScape, D3DFACS, and RealDenseFace's AVA-256 part in 3.3)
  forbids company use. NeRSemble is gated by a form with unread terms; it should be treated as not
  usable until its terms are read by someone who may sign in. Recording our own moving-face data
  stays necessary.

Status: PARTLY ANSWERED (D3DFACS: non-commercial, read; NeRSemble: terms behind a sign-in form,
not read)

## Question 5. FLAME 2023 Open: eyeballs and eye region, size of the expression basis, does it work with SMIRK or DECA-style trackers, and may a company use SMIRK's model?

Short answer: what the public pages say: FLAME 2023 was the version with a "revised eye region";
FLAME 2023 Open is "the open release of FLAME 2023"; FLAME 2023 has 100 expression components plus
the jaw. Whether the Open file keeps the eyeballs, and its exact number of expression components,
are not stated on any page I could read (the files need a FLAME account; no download, as the brief
says). SMIRK, as shipped, does NOT use FLAME 2023 Open: its installer downloads FLAME 2020 (non-
commercial) and an EMOCA network (non-commercial), and its model was trained on datasets with
research-only terms. So SMIRK's code is MIT but its ready model is not a safe base for a product.

**5.1** FLAME 2023 is the version with the revised eye region, and FLAME 2023 Open is its open
release; FLAME has 300 shape and 100 expression components
- **Evidence:** FLAME news: "05/23: Updated FLAME with revised eye region (FLAME2023)"; "11/25:
  Released FLAME 2023 Open Model with the Open Source License (CC-BY-4.0)"; "11/25: Released
  conversion code to translate the expression parameters from the FLAME 2023 (flame2023.pkl) model
  to the FLAME 2023 Open (flame2023_Open.pkl)". Viewer: "the first 10 shape components (out of 300)
  and the first 10 expression components (out of 100), and pose articulations of head and jaw".
  A 2026 paper (FLINCH): "FLAME Open is the open release of FLAME 2023"; "FLAME 2023 ... in full
  with all 100 plus jaw (103)"; on a subtle eyelid movement FLINCH "keeps 99% ... against 86% for
  FLAME 2023".
- **Source:** FLAME home page (saved by r11, `work/pages/flame.is.tue.mpg.de/flame-home.txt`, lines
  26 to 28 and 50, read by me about 12:06); https://arxiv.org/abs/2611.38189 and
  https://arxiv.org/html/2611.38189 (read 12:07; saved `work/pages/arxiv.org/flinch-arxiv-2611.38189.txt`,
  `flinch-arxiv-html.txt` lines 235, 709)
- **Label:** COMPANY (FLAME's own page) and PAPER (FLINCH). That the expression count of the Open
  file is also 100: NOT stated on a page I read; the need for a conversion code suggests its
  expression basis differs from FLAME 2023's (JUDGEMENT).

**5.2** Whether FLAME 2023 Open keeps the eyeball joints: not found by me
- **Evidence:** a search summary says FLAME's pose covers "the neck, jaw, and eyeballs as
  articulated joints" (DECA-era paper, arXiv 1905.06817, not opened by me); nothing found says the
  same of the Open file. The answer is in the file itself, which needs a FLAME account to download.
- **Label:** JUDGEMENT (a record of what was not found). How to close it: open the file's keys
  after a download the owner agrees to.

**5.3** SMIRK's installer downloads FLAME 2020 and an EMOCA network, both non-commercial, and its
model was trained on research datasets
- **Evidence:** `quick_install.sh`: "# Download FLAME2020"; "mkdir -p data/FLAME2020/";
  "download.php?domain=flame&sfile=FLAME2020.zip"; "https://download.is.tue.mpg.de/emoca/assets/EmotionRecognition/image_based_networks/ResNet50.zip";
  also MediaPipe's "face_landmarker.task". README: "This command will also download the SMIRK
  pretrained model which can also be found on Google Drive"; no licence is stated for the model
  file apart from the repository's MIT licence (r11 2.5). Training data named in the README:
  "LRS3", "MEAD", "CelebA", "FFHQ256". r11 2.5: EMOCA's licence is "for non-commercial scientific
  research purposes"; r11 3.1: FLAME versions other than 2023 Open forbid commercial use.
- **Source:** https://github.com/georgeretsi/smirk (read through GitHub's API at 12:06 to 12:07, because
  github.com did not resolve on this PC; saved `work/pages/api.github.com/smirk-readme.md`,
  `smirk-quick_install.sh`)
- **Label:** COMPANY (the authors' install script and README). The licences of LRS3, MEAD, CelebA
  and FFHQ were not opened by me in this session.

**5.4** Does FLAME 2023 Open work with SMIRK or DECA-style trackers?
- **Evidence:** SMIRK is built for FLAME 2020 (5.3); RealDenseFace for "flame2023.pkl" (3.2); the
  FLAME team released code to convert expression values from FLAME 2023 to FLAME 2023 Open (5.1).
  No tracker found by me says it works with FLAME 2023 Open directly.
- **Label:** JUDGEMENT, resting on 5.1, 5.3, 3.2. The trackers do not run on the Open file as
  shipped; using them with it means re-training their networks with the Open model's basis, on data
  we may use. The conversion code only maps expression values; it does not make a non-commercial
  tracker commercial.

Status: PARTLY ANSWERED (eye region revised in FLAME 2023 and Open is its release; 100 expression
components for FLAME 2023; SMIRK's ready model tied to non-commercial FLAME 2020 and EMOCA parts;
eyeballs in the Open file and its exact basis size: not found by me)

## Question 7. Face shape from many pictures: the same method on one picture against many (error in mm); anything live in a browser or on a phone, with a licence a company may use

Short answer: yes, one published comparison holds the method fixed. In Deng et al. (2019), the
average error of single-picture results was 1.97 mm; simply averaging the shape over the pictures
of the same person gave 1.78 mm; their learned combining gave 1.67 mm (20 head angles per person,
53 people, rendered pictures). That is about 10% better from plain averaging and 15% better from
the learned way (arithmetic). Their code is MIT, but it needs the Basel Face Model 2009, whose
licence I did not read. No method found by me combines many pictures into one face shape AND runs
live in a browser or on a phone with a company-usable licence; the per-picture part does run on
phones (Google's face mesh: 2.5 ms on an iPhone XS).

**7.1** Same method, one picture against many: 1.97 mm, 1.78 mm by plain averaging, 1.67 mm by
learned combining
- **Evidence:** Deng, Yang, Xu, Chen, Jia, Tong, "Accurate 3D Face Reconstruction with
  Weakly-Supervised Learning: From Single Image to Image Set" (CVPR Workshops 2019). "Table 5.
  Multi-image reconstruction errors on MICC rendered images with different aggregation strategies":
  "Shape error mean 1.97 ±0.70"; "Shape averaging 1.78 ±0.59"; "Our S4: Elementwise Aggr. with cj
  1.67±0.54". Set-up: "We render 20 poses for each of the 53 subjects". "all shape aggregation
  methods including the naive shape averaging have a lower error than the mean of per-frame shape
  errors". The units are millimetres (the paper's Tables 1, 2 and 4 say "(mm)"; Table 5's caption
  does not repeat the unit, and its values sit in the same range: JUDGEMENT).
- **Source:** https://arxiv.org/pdf/1903.08527 (read 12:08; saved
  `work/pages/arxiv.org/deng2019-image-set-pdf.pdf.txt`, lines 503 to 513 and 640 to 700)
- **Label:** PAPER. Limits: rendered pictures of 3D scans, not real webcam video; a still face, not
  smiling or talking. The arithmetic: (1.97 - 1.78) / 1.97 = 9.6%; (1.97 - 1.67) / 1.97 = 15.2%.

**7.2** Deng's code is MIT, but it needs the Basel Face Model 2009
- **Evidence:** GitHub's records: sicxu/Deep3DFaceRecon_pytorch "MIT License";
  microsoft/Deep3DFaceReconstruction "MIT License". README: "Our method uses Basel Face Model 2009
  (BFM09) to represent 3d faces. Get access to BFM09 using this link". The PyTorch README does not
  mention the many-picture combining part beyond the paper's title (searched "aggregat",
  "multi-image").
- **Source:** GitHub API, read 12:09; saved `work/pages/api.github.com/sicxu_Deep3DFaceRecon_pytorch-repo.json`,
  `microsoft_Deep3DFaceReconstruction-repo.json`, `Deep3DFaceRecon_pytorch-readme.md`
- **Label:** COMPANY. The BFM09 licence: not read by me.

**7.3** RealDenseFace refines one shared face over keyframes live, but only on an RTX 4090
- **Evidence:** Question 3 above (3.4): "real-time online tracking at 84 FPS on an RTX 4090 GPU";
  offline it "refines a shared identity from multiple frames" (README). Its single-picture and
  video numbers are on different tests (r11 5.b), so it does not give a same-test comparison.
- **Label:** PAPER and COMPANY

**7.4** The per-picture face mesh runs in milliseconds on phones
- **Evidence:** Google, "Real-time Facial Surface Geometry from Monocular Video on Mobile GPUs"
  (arXiv 1907.06724), Table 1: "Full (256×256) 3.96% 2.5 7.4" (error as % of the eye distance;
  milliseconds on "iPhone XS" and "Pixel 3"); "Light (128×128) 5.15% 1 3.4". "Since our model is
  operating on a single-frame level, the only information that gets passed between frames is the
  rotated facial bounding rectangle". A search summary also reports a face CNN taking "around 33
  ms" a frame on a Huawei Mate 10 ("3D Face From X", arXiv 1808.05323; not opened by me).
- **Source:** https://arxiv.org/pdf/1907.06724 (read 12:09; saved
  `work/pages/arxiv.org/google2019-facial-surface-geometry-mobile-gpu.pdf.txt`, lines 181 to 240)
- **Label:** PAPER (Google's own)

**7.5** What this means for us
- **Label:** JUDGEMENT, resting on 7.1 to 7.4 and Question 3. Using many pictures of the same person
  does lower the shape error, and even plain averaging helps (7.1). Plain averaging of shape values
  is cheap enough for any phone. The parts that are hard are the face model and the network: those
  found are tied to non-commercial face models (BFM09 not checked; FLAME 2020 and 2023) or need an
  NVIDIA card. So the path is: a phone-speed per-picture fitter (7.4) on FLAME 2023 Open or GNM
  Head, plus averaging or a learned combining over keyframes, trained on data we may use. Not built,
  not measured.

Status: ANSWERED for the same-method comparison (1.97 mm single, 1.78 mm averaged, 1.67 mm learned);
PARTLY for "live in a browser or phone with a company licence" (per-picture yes; many-picture
combining live on a phone with a clean licence: not found by me)

## Question 8. Smoothing over time: evidence that the One Euro filter (or Kalman) reduces jitter for face points, with numbers; does any try-on vendor say what it uses?

Short answer: Google's own MediaPipe Face Landmarker applies a One Euro filter to the face points
when it tracks one face in a video stream; its source code gives the settings. Google's face-mesh
paper says the filter removes "visible jitter", with no number. A measured jitter reduction for face
points was not found by me; the original One Euro paper's comparison numbers could not be read
(bot checks). No glasses try-on vendor found by me names its filter; Fittingbox's patent names a
different method (fixing the face shape and expression factors, r11 1.5).

**8.1** MediaPipe Face Landmarker smooths the face points with a One Euro filter, for one face in
stream mode, with fixed settings
- **Evidence:** source file `face_landmarks_detector_graph.cc`: "Min cutoff 0.05 results into ~0.01
  alpha in landmark EMA filter when landmark is static."; "set_min_cutoff(0.05f)"; "Beta 80.0 in
  combination with min_cutoff 0.05 results into ~0.94 alpha in landmark EMA filter when landmark is
  moving fast."; "set_beta(80.0f)"; "set_derivate_cutoff(1.0f)". `face_landmarker_graph.cc`: "Apply
  smoothing filter only on the single face landmarks, because landmarks smoothing calculator doesn't
  support multiple landmarks yet."; smoothing is set to "use_stream_mode()"; with more than one face
  and smoothing on: "Currently face landmarks smoothing only support a single face."
- **Source:** https://github.com/google-ai-edge/mediapipe/tree/master/mediapipe/tasks/cc/vision/face_landmarker
  (read through GitHub's API at 12:10; saved
  `work/pages/api.github.com/mediapipe-face_landmarks_detector_graph.cc.txt` lines 158 to 169,
  `mediapipe-face_landmarker_graph.cc.txt` lines 462 to 474)
- **Label:** COMPANY (Google's own code). Which of the web modes count as "stream mode" was not
  checked line by line (JUDGEMENT: video and live modes). Note: the 2020 forum post in r11 2.8
  ("I am facing jittering issue") was about the older Face Mesh solution.

**8.2** Google's face-mesh paper: the One Euro style filter removes visible jitter; no number given
- **Evidence:** "this leads to human-noticeable fluctuations, or temporal jitter, in the trajectories
  of individual landmarks (although the entire mesh as a surface is less affected by this
  phenomenon)"; "we draw inspiration from human-computer interaction methods, specifically the 1 Euro
  filter"; "Our filter maintains a fixed rolling window of a few timestamped samples for velocity
  estimations, which are adjusted by the face size"; "Using this filter leads to human-appealing
  prediction sequences on videos without visible jitter." The paper shows "AR object rendering
  (glasses)" as an application. The human disagreement on the same points: "The estimated IOD MAD
  error was 2.56%."
- **Source:** arXiv 1907.06724 (7.4; saved copy lines 181 to 208, 222 to 226)
- **Label:** PAPER (Google). No before-and-after jitter number in it.

**8.3** The original One Euro paper's measured comparison: not read
- **Evidence:** a search summary of the HAL abstract: in a comparison with other filters, the 1€
  filter "has less lag using a reference amount of jitter reduction". The PDF did not open: hal.science
  failed the certificate check in our page script (12:09) and showed a bot check ("Anubis") to the
  web reader; core.ac.uk answered "HTTP 403" with "Just a moment..." (12:09). The authors' page
  (r11 5.d) gives the tuning steps and free code (BSD and MIT versions), not numbers.
- **Source:** https://hal.science/hal-00670496 (not read; refusal saved
  `work/pages/core.ac.uk/one-euro-core-robots.html`)
- **Label:** PAPER, NOT confirmed (search summary only)

**8.4** No glasses try-on vendor found that names its smoothing filter
- **Evidence:** one search (12:10) found: a Google patent on shoe try-on using "an extended Kalman
  filter for 3D rigid tracking" (search summary, not opened); GlassesGB (an avatar paper, r11 1.10)
  blending each frame with the previous one; a watch try-on thesis using buffers. Fittingbox's patent
  holds the person's face shape fixed and factors out expressions "for a more stable and accurate
  estimation" (r11 1.5), which is a different way to steady the frame.
- **Label:** JUDGEMENT (a record of what was not found). A product built on MediaPipe's Face
  Landmarker in video mode gets the One Euro filter of 8.1 without asking for it.

**8.5** What this means for us
- **Label:** JUDGEMENT, resting on 8.1 to 8.4. The smoothing step already exists inside the free
  tracker (8.1) with fixed settings tuned by Google, not for glasses. Whether those settings are
  right for a frame on the nose (the point error is about the same size as the slip, 6.2 and 1.1)
  must be measured on our rig: jitter of the frame when the head is still, and lag when it turns,
  with Google's settings and with our own. No number exists to borrow.

Status: PARTLY ANSWERED (which filter MediaPipe uses, and its settings: answered from the code; a
measured jitter reduction for face points: not found by me; vendors: none names its filter)

## Answer in short

- **Q1 slip in mm: PARTLY.** A 2026 motion-capture study (35 people, ten tasks, two eye trackers
  and two smart glasses): average slip 0.26 to 4.05 mm, differing by task, not by headset; data
  open. Per-task numbers, smiling, and ordinary spectacles: not read or not found.
- **Q2 low nose bridge, how many: PARTLY.** Group differences are measured (Farkas 2005: nose
  "very or extremely significantly wide" in Asian and Black groups against North American white
  people; an Indian frame-design study of 455 adults: frames "should set low and inclined"). A share
  of people with a low bridge: not found by me anywhere.
- **Q3 RealDenseFace: ANSWERED.** Code and weights public, both labelled MIT; but it needs the
  non-commercial FLAME 2023 file, was trained on non-commercial data (AVA-256 "cc-by-nc-4.0",
  FaceScape), and runs only on an NVIDIA card (84 pictures a second on an RTX 4090; no laptop or phone
  number).
- **Q4 NeRSemble and D3DFACS: PARTLY.** D3DFACS (FLAME team's copy): non-commercial only. NeRSemble:
  terms inside a Google sign-in form, not read; its repository has no licence.
- **Q5 FLAME 2023 Open: PARTLY.** It is "the open release of FLAME 2023", the version with the
  "revised eye region"; FLAME 2023 has 100 expression components plus jaw. Eyeballs in the Open
  file and its exact basis size: not found. SMIRK's ready model uses FLAME 2020 and an EMOCA network,
  both non-commercial.
- **Q6 MediaPipe and ears: ANSWERED.** Google's card defines the 478 points as eyes, lips,
  eyebrows, irises, face contours, cheeks and forehead, from a cropped face: no ears.
- **Q7 one picture against many: ANSWERED for the comparison, PARTLY for live use.** Same method:
  1.97 mm from single pictures, 1.78 mm by averaging, 1.67 mm by learned combining (Deng 2019).
  Nothing found that combines pictures live on a phone with a clean licence.
- **Q8 smoothing: PARTLY.** MediaPipe Face Landmarker itself runs a One Euro filter (min cutoff
  0.05, beta 80) for one face in stream mode; no measured jitter number for face points was found;
  no try-on vendor names its filter.

## What is still open on 4D after this

1. Which of the ten tasks in the 2026 slip study gave the 4.05 mm, whether smiling was a task, and
   where its open data sits: the full paper at dl.acm.org did not open on this PC (name lookup
   failure, then an SSL error).
2. How far ordinary spectacles (not eye trackers) slip, how much the lens-to-eye distance changes
   in wear, and nose-pad pressure: no measured study found by me.
3. A share of people with a low or flat nose bridge, in India or anywhere: not found. Only group
   averages exist, measured in different ways.
4. NeRSemble's terms: behind a Google sign-in form (not opened: no logins). The original D3DFACS
   release terms (Bath/Surrey), NPHM's licence, the BFM09 licence, DINOv3's licence, and the
   licences of LRS3, MEAD, CelebA and FFHQ: not read.
5. Whether FLAME 2023 Open keeps eyeballs and how many expression components it has: only the file
   itself can say; it needs a FLAME account and a download the owner has not asked for.
6. A measured jitter reduction for face points with the One Euro filter (or Kalman): not found. The
   original 2012 paper's comparison numbers could not be read (bot checks at hal.science and
   core.ac.uk).
7. No glasses try-on vendor found that names its smoothing method.
8. A method that combines many pictures into one face shape, runs live in a browser or on a phone,
   and allows company use: not found.
9. Earlier open items from r11 not taken up here (out of this brief): steady light estimation over
   time for the front camera, Snap's arm handling, MEGANE's code and speed, Apple's accuracy without
   the depth camera, whether Fittingbox's catalogue holds fit data, Ray-Ban, JINS and Warby Parker
   pages that did not open.
10. Nothing in this file was tested hands-on; every point is from pages and papers.

Pages saved under `work/pages/` (one copy per source; github.com did not resolve on this PC today,
so GitHub repositories were read through api.github.com and saved there). The wrong paper fetched
once by mistake (a study of eye spacing in Indian children, PMC9707680) was deleted. Refusals added
to `docs/research/skipped-and-why.md`.


FINISHED 12:13 (clock). Public keys in saved pages blanked with `scripts/redact_page_keys.py` (1 key
in 1 file, 12:12).
