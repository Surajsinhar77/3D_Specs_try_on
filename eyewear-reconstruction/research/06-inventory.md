Status: FINISHED 20:35:47

# 06. Data, code and models inventory (research item 6)

Started 2026-12-13 at 19:59:13 (clock read). Agent: item-6 research agent. Plan:
`docs/02-RESEARCH-PLAN.md`, item 6. Already checked earlier and NOT redone here (cited only):
`research/earlier/r21-parts/desk-b.md` Parts A to C and B16, and `research/earlier/r21-frame-to-3d.md`
D.3 (TripoSR, SF3D, SPAR3D, TRELLIS, Hunyuan3D-2, Zero123++, InstantMesh, Wonder3D, 3DGS, 2DGS,
COLMAP, Meshroom, OpenMVS, RealityScan, OpenCV, Open3D, trimesh, scikit-image; papers Zhang 2024,
MEGANE 2023, Guzman & Agudo 2026, Wang ECCV 2020; HF "Ostgot/glasses-catalog").

USABLE means all of: free; licence allows company use; no login, account or request form; really
downloadable (link answers); for code and models, runs on this CPU-only laptop.

Labels: SOURCE (the page says it), COMPANY CLAIM (a maker's or author's own claim), SEARCH RESULT
ONLY (seen only in a search result), JUDGEMENT (this agent's reading), NOT TRIED.

## S. Summary

**Key question 1. Is there OPEN data of REAL eyeglass frames with an independent size or shape
reference known to 0.1 mm or better? NO (not found by me).**
- MEGANE's 43 real frames, the 2026 paper's 500 trace measurements and the 2024 paper's frames were never
  released (no link anywhere I looked: N1 to N4). The 2026 paper's tracer data would be the right
  kind of reference, but it is not public.
- The only open REAL frames with a 3D reference are 5 scanned novelty/children's plastic frames in
  OmniObject3D (CC BY 4.0, real-world scale, D1). No accuracy is stated per scan, so they cannot be
  called a 0.1 mm reference.
- So: **A small project-specific set is needed.** Smallest useful size (JUDGEMENT): 15 physical
  full-rim frames of the first scope: 5 for tuning and 10 held out for the test, all photos of one
  frame kept in one group. Each frame needs lens width, lens height, bridge (DBL) and temple length
  measured with a reference whose own uncertainty is 0.1 mm or less (for example a caliper with a
  stated accuracy of 0.03 mm or better, each measure repeated 3 times). Why 10 test frames: if all 10
  pass, the two-sided 95% lower limit on the true pass rate is 0.025^(1/10) = 69% (one-sided: 74%) (Clopper-Pearson, my
  arithmetic); with 20 test frames it is 83%. Fewer frames give a pass rate too loose to judge. Then
  the same again for each later frame type (thin metal, transparent, rimless, sports). A caliper
  measures dimensions only; a full 3D shape reference at 0.1 mm would need a metrology scanner (none
  is free), so shape can only be checked against held-out photos.

**Key question 2. Is there open data of real UNWORN frames from several views with any size
reference? NO, not confirmed. Of WORN frames with frame measurements? NO.**
- Real unworn frames from several views without any size reference: yes, one weak set. D4 is a robot
  dataset under Apache-2.0: real 640 x 480 video of glasses on a table, with grippers in the way and
  no camera calibration.
- OmniObject3D's own method films every object with an iPhone on a calibration board, which gives
  absolute scale. Its video folder has 193 archives for 190 categories, so a glasses archive is likely
  there, but I could not see it (D1: UNCLEAR). It would probably be over 200 MB, and it is the best
  lead to check next.
- Shops publish several studio views of a frame with the printed size readable on the arm (seen for
  one EyeBuyDirect product re-uploaded to Hugging Face: 5 product photos listed, 3 of them opened, "48□19-140" on the arm).
  Their terms forbid copying, commercial use and
  robots (N12, N16). A printed size is in any case only good to ±0.5 mm.
- Worn: the face datasets with glasses are academic or non-commercial only, and none gives frame
  sizes in mm (N18).

**Key question 3. Which openly licensed 3D frame models (computer-made truth) exist? Over 200 under CC
BY in Objaverse alone.**
- Objaverse 1.0 LVIS labels: "spectacles" 117 objects (112 CC BY, 2 CC BY-SA, 3 CC BY-NC) and
  "sunglasses" 105 objects (103 CC BY, 2 CC BY-NC-SA), plus "goggles" 56 objects (49 CC BY). That is
  about 215 company-usable eyewear models before counting unlabelled ones (D2).
- Some come out at a plausible real size (4 of 5 checked), but none states its lens width or bridge.
  Some carry brand names, which is a trademark risk.
- Also usable: Khronos SunglassesKhronos (CC BY 4.0, already on this PC, D2b), and code that makes
  exact frame fronts, glasses-3dp (MIT, D3).
- Not usable: ShapeNet (non-commercial, gated), Zhang 2024's 54 frames (not released), and all
  marketplace or no-licence sets (N11 to N13).

**Usable resources in short (details in D and C):**
- Data: OmniObject3D glasses (5 real scans, CC BY 4.0); Objaverse eyewear (about 215 CC BY models);
  Khronos sunglasses (CC BY 4.0); the LeRobot manipulate_glasses video (Apache-2.0, real camera, no
  scale).
- Code and models, CPU-capable by their makers' pages (SAM 2.1's pages do not say so: checker 04), none run here except OpenCV:
  - OpenCV 4.12 ChArUco calibration: present, self-test 24 of 24 corners on a computer-made image.
  - Segmentation: SAM 2.1 (Apache-2.0, 156 MB tiny), EfficientSAM (Apache-2.0, CPU ONNX 41 MB),
    MobileSAM (Apache-2.0, 28 MB ONNX), BiRefNet (MIT, 178 to 444 MB), rembg with u2net or IS-Net
    (MIT / Apache-2.0).
  - Rendering and fitting: Mitsuba 3 (BSD-style, Windows Python 3.13 wheel, CPU LLVM backend), or
    plain PyTorch.
  - Mesh and file tools: meshoptimizer/gltfpack (MIT), Draco/DracoPy (Apache-2.0), trimesh, Open3D,
    pygltflib, fast-simplification, pyfqmr (MIT), manifold3d (Apache-2.0).
  - glasses-3dp (MIT).
  - Copyleft only: Vid2Curve (GPL-3.0, thin structures, CPU, Linux-tested) and pymeshlab (GPL-3.0).
- Not usable on licence or hardware: nvdiffrast (non-commercial), BRIA RMBG-2.0 (CC BY-NC, gated),
  Kaolin (CUDA builds), SoftRas (CUDA kernels), PyTorch3D and redner (no Windows Python 3.13 wheel),
  glasses-detector weights (UNCLEAR: trained on non-commercial data).
- For item 5's small runs (no open real photos of an unworn frame with scale exist):
  - first, OmniObject3D glasses_002: the real scan plus 16 renders with exact cameras. These are
    computer-made pictures of a real object.
  - second, the LeRobot front video: real camera, for a segmentation check only.
  - The owner's own 165 photos (`try-ON/results/frame-capture/`) remain the only real multi-view
    photos of an unworn frame with any size reference (a bank card).

## D. Usable data

**D1. OmniObject3D, category "glasses" (5 real scanned frames in the open mirror): USABLE for
development (CC BY 4.0, no login on Hugging Face); NOT a 0.1 mm reference**
- Holds: 6,000 real objects (190 categories) scanned with "professional 3D scanners" (Shining 3D
  EinScan and Artec Eva). The "glasses" category in the Hugging Face mirror holds 5 objects:
  glasses_001, 002, 003, 004, 008 (tree API, 20:03: 5,897 object folders, 5 named "glasses_0..",
  37 more are "glasses_case"). All 5 are plastic or resin full-rim novelty or children's frames
  (captions: "A birthday creative glasses", "A creative glasses ... decorated with the shape of
  purple cat ears", "... round ear shape ..."), not conventional optical frames. Real-world scale is
  kept in the raw scans; the paper also has, per object, an iPhone 12 Pro 360-degree video on a
  calibration board with COLMAP poses and absolute scale (real photos of an UNWORN object). Whether
  the glasses have such videos in the release: UNCLEAR (see below).
- Licence: "The OmniObject3D dataset is released under the [CC BY 4.0]" (official README). The mirror
  hugging-3d/omniobject3d-3d-objects: card "license: cc-by-4.0".
- Login needed: official route YES ("Sign up [here](https://sso.openxlab.org.cn/login)", "openxlab
  login # Login, input AK/SK") = not usable that way. Official Google Drive folder: viewable without
  sign-in (20:04: folders blender_renders, blender_renders_24_views, point_clouds, raw_scans,
  text_description, videos_processed, each with "Download"). Hugging Face mirror: "gated": False.
- Download really works: YES for the mirror: glasses_002 model.glb (1,800,764 bytes), metadata.json,
  thumbnail.jpg downloaded 20:05, and its 16 official Blender renders (512 x 512, RGBA) with
  transforms.json (camera poses) at 20:31 (1,275,706 bytes in all) (section X). The renders are
  computer-made pictures of the real scan, with exact cameras. The mirror's model.glb is the raw
  scan simplified to
  100,000 triangles, untextured, in normalised render units (largest coordinate 0.4); the mm size
  comes back with metadata.json "scale": 0.004411293038105047 (raw to render) and "raw_max_abs":
  68.836151. Extent of glasses_002 in render units 0.5495 x 0.741 x 0.3316, so about 125 x 168 x 75 raw units (my arithmetic; raw units assumed mm, not stated in the files: JUDGEMENT). [WRONG, checker 04: computed with the wrong scale 0.0044; with the file's 0.0058109 it is about 95 x 128 x 57 raw units; item 5 measured 127.5 x 57.1 x 94.6 mm.] Original
  raw scan: 1,198,976 faces. The Google Drive "videos_processed" folder lists only its first 50
  archives (anise ... doll, 384 MB to 16.8 GB each) to a plain reader; whether "glasses.tar.gz" is
  there could not be seen (the full-list view "embeddedfolderview" is disallowed by robots.txt).
  The OpenXLab file page (rendered in Chrome, 20:33, no login needed to VIEW) shows the same folder
  "raw/videos_processed" with "193 个文件 第 1 页" (193 files, page 1), one archive per category
  (anise.tar.gz 3.13 GB ... belt.tar.gz 3.01 GB on page 1); the dataset header says "CC BY 4.0",
  "1426.2GB". With 190 categories in 193 files, a "glasses.tar.gz" of real videos is likely there
  (JUDGEMENT, not seen); other category archives are 56.6 MB to 16.83 GB, so it is probably over this
  item's 200 MB limit (not downloaded). Download from OpenXLab needs a login; from Google Drive it
  does not (large Drive files show a confirmation page; NOT TRIED).
- Evidence: paper: "The 3D scans can faithfully retain the real-world scale of each object";
  "we use the Shining 3D scanner ... and Artec Eva 3D scanner ... for objects in different scales";
  "After scanning each object, we capture its video with an iPhone 12 Pro mobile phone. The object is
  placed on or beside a calibration board ... we use the scales of the calibration board in both the
  SfM coordinate space and the real world to recover the absolute scale". No accuracy figure per
  scan is given in the lines read; scanner accuracy would be only the scanner maker's claim.
- Source: https://github.com/omniobject3d/omniobject3d README (20:02, copy
  `try-ON/work/pages/raw.githubusercontent.com/i6-omniobject3d-readme.txt`); paper
  https://ar5iv.labs.arxiv.org/html/2301.07525 (20:02, copy
  `try-ON/work/pages/ar5iv.labs.arxiv.org/i6-omniobject3d-ar5iv.txt`, lines 160 to 175); mirror
  https://huggingface.co/datasets/hugging-3d/omniobject3d-3d-objects (card copy
  `try-ON/work/pages/huggingface.co/i6-hf-hugging3d-omni-readme.txt`; glasses_001 metadata copy
  `.../i6-hf-hugging3d-glasses001-meta.txt`, 20:03); Drive folder copies
  `try-ON/work/pages/drive.google.com/i6-omniobject3d-gdrive*.txt` (20:04).
- Label: SOURCE for what the pages say. JUDGEMENT: the only open REAL scanned glasses at real scale
  found so far, but 5 novelty frames, thick plastic, scan accuracy unknown: good for a first real
  development sample (mesh at real scale + rendered views), NOT able to judge ±0.5 mm (no 0.1 mm
  statement). Other mirrors: Dubhe-zmc/OmniObject3D-V2 (CC BY 4.0) holds only point clouds of
  "glasses_case" for this topic; Implicit-Zoo/Omniobject3D-fine is tagged "cc-by-nc-sa-4.0" (a mirror
  that relabels the licence: not used).
  - CORRECTED by the lead at 21:21:08 (clock read in the same command; found by item 5's agent; the text above is
    kept): the metadata.json on disk has one scale field, "scale": 0.005810900147511153 (line 97), not
    0.004411...; item 5 used the file's value. Where 0.0044 came from was not found.

**D2. Objaverse 1.0, LVIS categories "spectacles" and "sunglasses" (and "goggles"): USABLE as
computer-made 3D frames for development (most are CC BY 4.0; no login); NO real size**
- Holds: Objaverse's LVIS annotation file names 117 "spectacles", 105 "sunglasses" and 56 "goggles"
  objects (out of 46,207 annotated objects in 1,156 categories). Licences read from Objaverse's own
  per-object metadata for all 278: spectacles 112 "by", 2 "by-sa", 3 "by-nc"; sunglasses 103 "by", 2
  "by-nc-sa"; goggles 49 "by", 1 "by-sa", 5 "by-nc", 1 "by-nc-sa". So 215 spectacles + sunglasses under
  CC BY and 2 under CC BY-SA are company-usable; the 5 NC ones are not. Only 46,207 of Objaverse's
  about 800,000 objects carry LVIS labels, so more eyewear exists unlabelled (JUDGEMENT; not counted).
  These are artists' or makers' 3D models: names include novelty items ("Minecraft Party Glasses"),
  brand-named copies ("Ray Ban IVS", "New Tomford2", "Cazal", "MATSUDA_M2026_MBK") and a few with
  maker-style codes ("F2RM-1502-AM", "H6212-AM(33M)", "FGM03-C6"). Face counts from 532 to 1,649,070.
- Licence: per object (Sketchfab licence at collection time). The two samples carry it inside the
  file: "'license': 'CC-BY-4.0 (http://creativecommons.org/licenses/by/4.0/)'" with author and source
  URL in asset.extras. The collection is tagged "license:odc-by" on Hugging Face.
- Login needed: no ("gated": False, API 20:11).
- Download really works: yes, 2 samples (20:15, section X): "Eyeglass Frames" (13,208,320 bytes,
  309,550 triangles, 14 meshes) and "Black Round Glasses" (2,266,216 bytes, 73,696 triangles). Units
  are arbitrary (box about 15.5 x 9.9 x 4.5 and 8.0 x 2.7 x 8.1 in file units, with node scales such
  as 0.001 and 44.8 inside): no mm truth.
- Size check of 5 models in world units (node transforms applied; box of the parts' boxes, so a
  slight overestimate when parts are rotated; my script `work/06-tmp/glb_world_bbox.py`, 20:29):
  "101FE001" 156.5 x 55.8 x 113.3; "6603" 118.7 x 39.3 x 138.5; "Eyeglass Frames" 158.8 x 58.4 x
  146.2; "MATSUDA_M2026_MBK" 0.1405 x 0.0491 x 0.1556; "Black Round Glasses" 0.008 x 0.0027 x 0.0081.
  So 4 of 5 come out at a plausible real size if read as mm (or m), and one is 0.008 world units wide (not
  real size). JUDGEMENT: some makers export at real size, but no model states its lens width, bridge
  or temple, so even these cannot serve as mm truth for a REAL frame; they are computer-made truth
  only, at their own (unverified) size. (The 3 extra models were read in `work/06-tmp/objaverse-peek/`
  and deleted at the end; not kept.)
- Evidence: counts printed by my script (`work/06-tmp/objaverse_lvis.py`, 20:14) from
  `lvis-annotations.json.gz`, `object-paths.json.gz` and 134 metadata shards of allenai/objaverse.
- Source: https://huggingface.co/datasets/allenai/objaverse (API 20:11; files 20:12 to 20:14, about
  482 MB of metadata shards held temporarily in `work/06-tmp/objaverse/`, deleted at the end).
- Label: SOURCE for counts and licences (as recorded by Objaverse; Sketchfab itself could not be
  opened from this PC, section K). JUDGEMENT: brand-named copies carry trademark risk beyond the
  copyright licence; for a company, use generic designs. These answer key question 3 (computer-made
  truth), never questions 1 or 2.

**D2b. Khronos "SunglassesKhronos" glTF sample (already on this PC since r21): USABLE as one
computer-made frame (CC BY 4.0; Khronos logo excluded)**
- Holds: one sunglasses model with glTF materials (r21 used it as its only frame made by someone
  else). File `try-ON/work/downloads/sunglasses-khronos/SunglassesKhronos.glb`, 371,188 bytes (read
  20:32). Not downloaded again (rule 23).
- Licence (its LICENSE.md): "Creative Commons Attribution 4.0 International ... [SPDX license
  identifier: "CC-BY-4.0"]"; "This license excludes logos and associated trademarks."
- Label: SOURCE.

**D3. glasses-3dp (github.com/dnewcome/glasses-3dp): USABLE code to MAKE computer-made frame fronts
with exact, known geometry (MIT; Python, CPU)**
- Holds: "A small parametric toolkit for designing 3D-printable eyeglass frames that snap-retain real
  lenses. You give it a lens outline, a prescription, and a base curve; it builds a curved frame front
  with a proper retaining groove, plus matching left/right lens solids — exported as STL/STEP". It
  models the base curve, V-bevel, frame groove, curved cross-section and "DBL = PD − lens_width +
  2×decenter". Frame FRONT only (no temples or hinges named in the lines read).
- Licence: GitHub API "MIT License". Depends on "build123d is the only hard dependency" (build123d
  ships the OpenCASCADE kernel; their licences were not read by me: NOT CHECKED).
- Login needed: no. Download really works: README fetched (20:19); code not downloaded. CPU: plain
  CAD kernel, no GPU named (JUDGEMENT); needs a pip install (not done in this item).
- Source: https://github.com/dnewcome/glasses-3dp (search API 20:19; README copy
  `try-ON/work/pages/raw.githubusercontent.com/i6-glasses-3dp-readme.txt`).
- Label: SOURCE (author's README; 0 stars: an individual's small project). JUDGEMENT: useful to make
  exact-truth test fronts with real ISO-style dimensions (lens width, DBL, base curve), including the
  lens groove that photos cannot see. r21 already has its own part-model code in
  `try-ON/scripts/frame3d/` for the same purpose; this adds a groove and a curved front.

**D4. LeRobot "villekuosmanen/manipulate_glasses" (robot handling real glasses and sunglasses):
USABLE but weak (Apache-2.0; REAL camera video of UNWORN frames; no size reference, no camera
calibration, low resolution)**
- Holds: "total_episodes": 30, "total_frames": 16382, "total_videos": 90, three cameras
  ("observation.images.front", "left_wrist", "right_wrist"), 640 x 480, 20 fps, AV1. Tasks: "Pick up
  the sunglasses and open them ..." and "Pick up the glasses and open them, then place them back on
  the table" (episodes 20 onward are "glasses"). What I saw (front camera, episode 20, frame at 5 s):
  a thin dark full-rim pair of glasses on a wooden table, about 190 px wide, partly under the robot
  gripper, clutter behind (a basket, a bottle).
- Licence: card "license: apache-2.0".
- Login needed: no ("gated": False). Download really works: yes (front_episode_000020.mp4, 11,616,426
  bytes, 20:27, section X); ffmpeg on this PC decoded it.
- Source: https://huggingface.co/datasets/villekuosmanen/manipulate_glasses (card, meta/tasks.jsonl,
  meta/episodes.jsonl, tree API; 20:26 to 20:27).
- Label: SOURCE; frame description is what I saw. JUDGEMENT: it is the only open REAL-photo set of
  unworn eyeglasses from several viewpoints found so far, but it has no mm reference, no known camera,
  gripper occlusion and small images: usable only as a hard real test for segmentation (item 5, A6),
  not for size or shape accuracy. Other robot sets with eyeglasses: "myx160/eyeglasses_grasp_250episode"
  (three 640 x 480 cameras, 250 episodes: "Pick up the eyeglasses, fold the temples ...") has no
  licence in its card: NOT USABLE.

## C. Usable code and models

Segmentation (finding the thin frame in a photo; plan item 5, A6). Code and weights checked
separately. None was run here (no installs in this item); "CPU" lines are from the makers' pages.

**C1. SAM 2 / SAM 2.1 (Meta): USABLE (code AND checkpoints Apache-2.0; ungated on Hugging Face)**
- Holds: promptable image and video segmentation; the 2026 eyeframe paper fine-tuned a "SAM2-inspired"
  model (N2). Checkpoint sizes: sam2.1-hiera-tiny 155,908,064 bytes (model.safetensors), small
  184,305,280 bytes (HF tree API, 20:23).
- Licence: "The SAM 2 model checkpoints, SAM 2 demo code (front-end and back-end), and SAM 2 training
  code are licensed under [Apache 2.0]" (README); GitHub API "Apache License 2.0"; HF card
  facebook/sam2.1-hiera-tiny "license: apache-2.0", "gated": False.
- CPU: not stated as a requirement in the lines read; the only GPU part named is optional: "we use a
  GPU-based connected component algorithm ... as an optional post-processing step". Speed on this
  laptop: NOT TRIED.
- Source: https://github.com/facebookresearch/sam2 README (20:22, copy
  `try-ON/work/pages/raw.githubusercontent.com/i6-sam2-readme.txt`, lines 137 to 144); HF API 20:22.
- Label: SOURCE; CPU speed NOT TRIED.

**C2. EfficientSAM (yformer): USABLE (Apache-2.0 code and weights; ships CPU TorchScript and ONNX)**
- Holds: files "efficientsam_ti_cpu.jit" (41,247,427 bytes), "efficientsam_ti_encoder.onnx" (24,799,761)
  + "efficientsam_ti_decoder.onnx" (16,565,728), and larger "_s_" versions (about 106 MB) (HF tree
  yunyangx/EfficientSAM, 20:23). ONNX runs with onnxruntime 1.26, already on this PC (JUDGEMENT; not
  run).
- Licence: GitHub API "Apache License 2.0"; HF card "license: apache-2.0", "gated": False.
- Source: https://github.com/yformer/EfficientSAM; https://huggingface.co/yunyangx/EfficientSAM (API
  20:22 to 20:23). Label: SOURCE; NOT TRIED.

**C3. MobileSAM: USABLE (Apache-2.0); smallest SAM-style encoder found**
- Holds: rembg's mirror has "mobile_sam.encoder.onnx" 28,157,098 bytes and a quantised one 11,050,106
  bytes (GitHub release v0.0.0 of danielgatis/rembg, API 20:23).
- Licence: GitHub API for ChaoningZhang/MobileSAM: "Apache License 2.0". (A third-party HF copy,
  dhkim2810/MobileSAM, says "mit": not the original.)
- Download: GitHub release files; GitHub downloads ran at about 33 KB/s on this PC in an earlier
  session (CLAUDE.md, "This PC"), so the 28 MB file could take about 15 minutes (JUDGEMENT).
- Source: GitHub API 20:22 to 20:23. Label: SOURCE; NOT TRIED.

**C4. BiRefNet (high-resolution foreground masks, "Dichotomous Image Segmentation"): USABLE (MIT code
and MIT weights card); large**
- Holds: ZhengPeng7/BiRefNet model.safetensors 444,473,596 bytes; BiRefNet_lite 177,634,392 bytes (HF
  tree, 20:23); ONNX copies in rembg's release ("BiRefNet-general-bb_swin_v1_tiny-epoch_232.onnx"
  224,005,088 bytes; full models about 972 MB).
- Licence: GitHub API "MIT License"; HF card "license: mit", "gated": False. The training data's own
  terms were not read (JUDGEMENT: a possible provenance question for a company; check before
  shipping).
- CPU: rembg's README offers it under "CPU support" (`pip install "rembg[cpu]"`); speed NOT TRIED.
- Source: https://huggingface.co/ZhengPeng7/BiRefNet card (20:22, copy
  `try-ON/work/pages/huggingface.co/i6-birefnet-hf-card.txt`); GitHub API 20:22.
- Label: SOURCE; NOT TRIED. JUDGEMENT: of the general models, the one made for fine detail
  (thin structures) is the likeliest to keep 1 to 3 px rims; to be shown in item 5.

**C5. rembg (background removal wrapper, onnxruntime): USABLE (MIT) with model-by-model licences**
- Holds: CPU install "pip install "rembg[cpu]""; models listed: u2net, u2netp, u2net_human_seg,
  silueta, isnet-general-use (178,648,008 bytes), sam, birefnet-* , ben3, bria-rmbg.
- Licence: rembg "MIT License" (GitHub API). Sources: U-2-Net and DIS (IS-Net) "Apache License 2.0"
  (GitHub API); BiRefNet MIT (C4); ben3 "(MIT)" per rembg's README. NOT usable: "bria-rmbg" =
  briaai/RMBG-2.0, card "license_name": "bria-rmbg-2.0" linking to "creativecommons.org/licenses/
  by-nc/4.0" and "gated": "auto" (non-commercial and gated).
- Source: https://github.com/danielgatis/rembg README (20:22, copy
  `try-ON/work/pages/raw.githubusercontent.com/i6-rembg-readme.txt`, lines 13 to 17, 335 to 353).
- Label: SOURCE; NOT TRIED.

**C6. glasses-detector (mantasu): UNCLEAR (code MIT; its pretrained weights come from datasets that
include non-commercial ones)**
- Holds: segmentation of "full", "frames", "legs", "lenses", "shadows" for glasses on faces; weights
  downloaded automatically (release notes v1.0.1: "enable automatic weight downloading").
- Licence: code "MIT" (GitHub API). The weights' own licence is not stated separately in the lines
  read. Training data listed in the README include "CelebA Mask HQ" and Kaggle sets such as "Glasses
  Segmentation Synthetic Dataset" (whose Kaggle page a search result showed as "CC BY-NC 4.0"; and
  "please note for some datasets you need to have created a free [Kaggle] account").
- Source: https://github.com/mantasu/glasses-detector README and releases (20:22, copy
  `try-ON/work/pages/raw.githubusercontent.com/i6-glasses-detector-readme.txt`).
- Label: SOURCE. JUDGEMENT: weights trained on non-commercial data are a risk for company use; the
  models are for glasses on FACES (worn), not frames on a table. Use only the MIT code idea, or
  retrain on our own masks.

Camera calibration.

**C7. OpenCV 4.12 ChArUco / chessboard calibration (already on this PC): USABLE (Apache 2 licence,
see desk-b B16); every needed function is present and a self-test passed**
- Holds (checked in the installed opencv 4.12.0, 20:24): cv2.calibrateCamera, calibrateCameraRO,
  findChessboardCorners, findChessboardCornersSB, solvePnP, undistort, getOptimalNewCameraMatrix,
  projectPoints; cv2.aruco.CharucoBoard, CharucoDetector, ArucoDetector, getPredefinedDictionary,
  calibrateCameraCharuco, interpolateCornersCharuco, GridBoard: all "True".
- Self-test: a generated 7 x 5 ChArUco board image (DICT_5X5_100) was detected with "charuco corners
  found = 24 of 24" (computer-made image only; says the functions work, not how well on a real
  camera).
- Licence: "OpenCV 4.5.0 and higher versions are licensed under the Apache 2 License" (desk-b B16).
- Login: no. CPU: yes (ran here). Install: none needed.
- Source: my script `work/06-tmp/cv_check.py` (run 20:24; deleted at the end).
- Label: MEASURED (presence and the generated-image self-test only).

Fitting a 3D model to outlines (differentiable or plain rendering) on CPU.

**C8. Mitsuba 3 (with Dr.Jit): USABLE (BSD 3-clause style; Windows wheel for Python 3.13; CPU
backend)**
- Holds: "a differentiable renderer ... can compute derivatives ... with respect to input parameters
  such as camera pose, geometry, BSDFs, textures"; "an LLVM backend targeting the CPU and a CUDA/OptiX
  backend targeting NVIDIA GPUs".
- Licence: LICENSE "Copyright (c) 2017 Wenzel Jakob ... Redistribution and use in source and binary
  forms, with or without modification, are permitted provided that the following conditions are met"
  (BSD-style; PyPI classifier "License :: OSI Approved :: BSD License"; GitHub API shows "Other").
- Download: PyPI mitsuba 3.9.1 has "mitsuba-3.9.1-cp313-cp313-win_amd64.whl"; drjit 1.5.0 has a cp313
  win_amd64 wheel (PyPI JSON, 20:25). Not installed (no installs in this item).
- Source: https://github.com/mitsuba-renderer/mitsuba3 README and LICENSE (20:24 to 20:25, copies
  `try-ON/work/pages/raw.githubusercontent.com/i6-mitsuba3-readme.txt`, `i6-lic-mitsuba3.txt`);
  https://pypi.org/pypi/mitsuba/json.
- Label: SOURCE; CPU speed for silhouette fitting NOT TRIED. JUDGEMENT: the strongest open,
  company-usable, CPU-capable differentiable renderer found; heavy for a simple silhouette loss.

**C9. Plain silhouette fitting with PyTorch (already on this PC) and r21's own code: USABLE (no new
licence)**
- Holds: torch 2.11.0 is installed (`try-ON/memory/already-on-this-pc.md`); a soft silhouette
  rasteriser or a distance-transform loss can be written in plain PyTorch/NumPy; r21's part model
  and measuring code are in `try-ON/scripts/frame3d/` (our own code).
- Label: JUDGEMENT (no external code needed for the simplest route; not built in this item).

**C10. Mesh tools for the 3 MB / 150,000-triangle budget: USABLE: meshoptimizer + gltfpack (MIT),
Draco / DracoPy (Apache-2.0), trimesh (MIT), Open3D (MIT), pygltflib (MIT), fast-simplification
(MIT), pyfqmr (MIT), manifold3d (Apache-2.0); pymeshlab is GPL-3.0 (usable only with copyleft)**
- meshoptimizer / gltfpack: GitHub API "MIT License"; "gltfpack is a tool that can automatically
  optimize glTF files to reduce the download size"; "You can download a pre-built binary for gltfpack
  on [Releases page] ... or install [npm package]"; output with "-c" needs "EXT_meshopt_compression";
  "three.js supports it in r122+" (the try-on uses three.js r160). Simplification is part of it (the
  README line 10 says "It will also simplify the ..." and "-si" is the option named for point
  clouds; the mesh simplification flag itself was not quoted by me).
- Draco: GitHub API "Apache License 2.0"; DracoPy 2.2.0 "Apache-2.0" with a cp313 win_amd64 wheel.
- trimesh: "The MIT License (MIT) Copyright (c) 2023 Mi..." (PyPI), pure-Python wheel; Open3D 0.20.0
  "MIT" with a cp313 win_amd64 wheel (its GitHub API shows "Other"; desk-b B16 read its LICENSE: MIT);
  pygltflib 1.16.5 MIT (pure wheel); fast-simplification 0.2.0 "MIT" (cp313 win wheel); pyfqmr 0.5.0
  "MIT" (cp313 win wheel); manifold3d 4.0.0 Apache (cp313 win wheel).
- pymeshlab 2025.7.post1: "GPL3" (PyPI), GitHub API "GNU General Public License v3.0": usable only
  under GPL-3.0's copyleft (if shipped inside our program, our program must be GPL too); fine for
  offline research use (JUDGEMENT, not legal advice).
- None installed here (trimesh, open3d, pygltflib are NOT on this PC: already-on-this-pc.md).
- Source: GitHub API (20:24); PyPI JSON (20:25); gltfpack README (20:25, copy
  `try-ON/work/pages/raw.githubusercontent.com/i6-gltfpack-readme.txt`).
- Label: SOURCE; NOT TRIED.

Thin-structure reconstruction code.

**C11. Vid2Curve (thin structure reconstruction from an image sequence): USABLE only under GPL-3.0
copyleft; CPU C++ (OpenMP, Ceres); tested on Linux only**
- Holds: "the reference implementation for thin structure reconstruction from an image sequence";
  input "a sequence of segmented binary images" plus "the internal parameters of the camera"; "The
  project doesn't provide image distortion function, thus the input images should be undistorted in
  advance"; output "curves_mesh.obj and curves.obj" (a tube mesh and the curve skeleton) and camera
  poses. Dependencies: OpenCV, Boost, Ceres solver, OpenMP, glog, Eigen (no GPU named).
- Licence: GitHub API "GNU General Public License v3.0" (copyleft: a program that includes it must be
  released under GPL-3.0 too; research use is fine: JUDGEMENT, not legal advice).
- Platform: "mainly developed and tested at Manjaro Linux"; a Windows build is NOT TRIED (CMake is on
  this PC; Boost, Ceres, glog are not known to be).
- Source: https://github.com/Totoro97/Vid2Curve README (20:29, copy
  `try-ON/work/pages/raw.githubusercontent.com/i6-vid2curve-readme.txt`); search API 20:29.
- Label: SOURCE; NOT TRIED. JUDGEMENT: matches thin METAL frames (wire-like rims and temples; the
  goal's second scope), not thick acetate. The NEF code (yunfan1202/NEF_code, CVPR 2023, "3D Parametric
  Curve Reconstruction from Multi-view Images") has GitHub licence None: NOT USABLE.

## N. Not usable (with the reason)

**N1. MEGANE's 43 real eyeglasses (Li et al., CVPR 2023, arXiv 2302.04868): NOT USABLE (no data or
code released that I could find)**
- Holds (per the paper, desk-b C5): 43 real frames, lenses removed, about 70 DSLR photos each on an
  AR checkerboard, NeuS meshes. No mm accuracy of the meshes reported.
- Licence: none found (nothing released).
- Login needed: not applicable.
- Download really works: no download link exists on the project page. The page's only links are
  "arXiv" and "Video"; its text ends with the BibTeX. The arXiv HTML copy has no "github", "release"
  or "available" statement about data (grep of the saved copy). GitHub repository search
  "megane glasses" (API, 20:00) gave 5 repositories, none by the authors and none about this paper.
- Evidence: project page sections "Abstract", "Training of the Model", "Interpolate Between
  Eyeglasses", "Relighting", "Eyeglasses Lens Insertion", "Few-shot Fitting on Unseen Eyeglasses",
  "BibTeX": no "Code", "Data" or "Dataset" link. Authors: "Australian National University, Meta Reality
  Labs Research".
- Source: https://junxuan-li.github.io/megane, opened 19:59 (copy
  `try-ON/work/pages/junxuan-li.github.io/i6-megane-project.txt`); API answer
  `work/06-tmp/api/gh-megane.json` (deleted at the end); arXiv copy
  `try-ON/work/pages/arxiv.org/arxiv-html-2302.04868-megane.txt`.
- Label: SOURCE (what the page shows). "Not released" = not found by me; a request to the authors was
  not made (not allowed in this work).

**N2. Guzman & Agudo 2026 (arXiv 2602.16281): 1,002 segmentation images and 500 trace measurements
of WORN frames: NOT USABLE (no release found)**
- Holds (per the paper): "1,002 images, each one with a labeled mask" from "more than 20 InVision
  systems"; "A new dataset with 500 measurements (4 images for each one)", traces from "a commercial
  tracer device", "600 points per eye frame". Worn frames (people), 4 calibrated cameras.
- Licence: none found.
- Login needed: not applicable.
- Download really works: no link. The saved arXiv HTML copy has no "github", "available", "upon
  request" or data-availability line (grep, 20:00). Web search (19:59) found no repository; GitHub
  repository search "eyeframe" (20:00) gave 25 results, all unrelated (shops, websites).
- Evidence: conclusion: "we introduce two dedicated datasets: one with high-quality mask annotations
  for segmentation, and another with ground-truth trace measurements" (no access statement follows).
- Source: copy `try-ON/work/pages/arxiv.org/arxiv-html-2602.16281-submm-frame.txt` (lines 53, 64,
  163; read again 20:00); https://arxiv.org/abs/2602.16281.
- Label: SOURCE for what the paper says; "not released" = not found by me. Also: the people in the
  photos are customers; such data would hardly be released openly (JUDGEMENT).

**N3. Zhang et al. 2024 (arXiv 2408.05402), 54 computer-made frames and code: NOT USABLE (no link)**
- Holds (per the paper, desk-b C2): 54 Cinema 4D frames, 6 types x 9 sizes (GB/T 14214).
- Licence: none found. Download: no link in the arXiv text (desk-b C2, and 01 A5); GitHub repository
  search "eyeglasses frame reconstruction" (API, 20:00) gave 0 results; "eyeglasses reconstruction"
  gave 1 (N4 below, a different paper).
- Source: `work/06-tmp/api/gh-eyeglass-frame-recon.json`, `gh-eyeglasses-recon.json` (deleted at the
  end). Label: SOURCE / not found by me.

**N4. Wang, Wang & Xu, ECCV 2020 official repository (github.com/wang-yating/EyeglassesReconstruction):
NOT USABLE (empty: README and one picture; no licence)**
- Holds: 2 files only: README.md (1,062 bytes) and teasor.png (669,357 bytes) (GitHub contents API,
  20:00). No code, no data.
- Licence: GitHub API "license": None.
- Evidence: README: "## Dataset TODO ## Install TODO ## Usage TODO".
- Source: https://github.com/wang-yating/EyeglassesReconstruction; README copy
  `try-ON/work/pages/raw.githubusercontent.com/i6-wang-eyeglassesrecon-readme.txt` (20:00:58).
- Label: SOURCE.

**N5. Google Scanned Objects (GSO, about 1,030 scanned household items): NOT USABLE for this goal (no
eyewear in it), though its licence is fine (CC BY 4.0)**
- Holds: real scanned objects; Gazebo Fuel search answered for "glasses" only 3 GoogleResearch items,
  all "Nintendo 3DS XL" (its description mentions "without the need for special glasses"); "sunglasses",
  "eyewear", "spectacles", "eyeglasses": 0 results each (Fuel API, 20:01).
- Licence: "license_name": "Creative Commons Attribution 4.0 International" (Fuel API answer).
- Login needed: no. Download really works: not tried (nothing relevant).
- Source: https://fuel.gazebosim.org/1.0/models?q=glasses (and the 4 other words), 20:01; answers in
  `work/06-tmp/api/fuel-*.json` (deleted at the end).
- Label: SOURCE (search of the Fuel index; it searches names and descriptions).

**N6. Amazon Berkeley Objects (ABO): NOT USABLE for this goal (eyewear listings have catalogue photos
only: 0 with a 3D model, 0 with a 360-degree spin)**
- Holds: 147,702 products, CC BY 4.0. I read all 16 listing files (`listings/metadata/listings_0..f
  .json.gz`, 147,702 listings in all): about 90 listings have product type "EYEWEAR" or "SUNGLASSES"
  (plus "SAFETY_GLASSES"), each with "3dmodel_id" empty and "spin_id" empty. The 7,953-row 3D model
  table has no eyewear word in any path. Where an eyewear listing has "item_dimensions", it is a
  package-like size in cm with one decimal (example: "SUNGLASSES" B06Y41Q7Z8: height 4.8 cm, length
  14.5 cm, width 5.7 cm), not lens width or bridge.
- Licence: "A CC BY 4.0-licensed dataset of Amazon products"; "This work is licensed under the
  Creative Commons Attribution 4.0 International Public License (CC BY 4.0)."
- Login needed: no (public S3 bucket; listing and download worked, 20:08 to 20:11).
- Download really works: yes (about 87 MB of listing metadata read into `work/06-tmp/abo/`, deleted
  at the end; nothing kept).
- Source: https://amazon-berkeley-objects.s3.amazonaws.com/index.html (20:08, copy
  `try-ON/work/pages/amazon-berkeley-objects.s3.amazonaws.com/i6-abo-index.txt`); S3 files above.
- Label: SOURCE (counted by my script `work/06-tmp/abo_check.py`, deleted at the end).

**N7. CO3D v2 (Common Objects in 3D, Meta): NOT USABLE (no eyewear category; code CC BY-NC)**
- Holds: real turntable-like phone videos of 50 MS-COCO categories. The download list
  `co3d/links.json` has no eyeglasses, sunglasses or spectacles; the only "glass" is "wineglass".
- Licence: README "The CO3D codebase is released under the [CC BY-NC 4.0](LICENSE)."
- Source: https://github.com/facebookresearch/co3d README and links.json (20:06, copies
  `try-ON/work/pages/raw.githubusercontent.com/i6-co3d-readme.txt`, `i6-co3d-links.txt`).
- Label: SOURCE.

**N8. MVImgNet and MVImgNet2.0: NOT USABLE (request form needed; own terms of use; code
non-commercial)**
- Holds: MVImgNet "6.5 million frames from 219,188 videos crossing objects from 238 classes";
  MVImgNet2.0 "~520k real-life objects and 515 categories". Whether eyewear is a class was not checked
  (the access rule already fails).
- Licence: "The data is released under the MVImgNet Terms of Use, and the code is released under the
  Attribution-NonCommercial 4.0 International License." (2.0: the same with "MVImgNet2.0 Terms of
  Use").
- Login needed: yes, a form: "Please fill out this [form](https://docs.google.com/forms/...) to get the
  download link and password." (2.0: a Microsoft Forms link.)
- Source: https://github.com/GAP-LAB-CUHK-SZ/MVImgNet and .../MVImgNet2.0 READMEs (20:06, copies
  `try-ON/work/pages/raw.githubusercontent.com/i6-mvimgnet-readme.txt`, `i6-mvimgnet2-readme.txt`). The
  project page gaplab.cuhk.edu.cn failed (name lookup error, 20:02).
- Label: SOURCE.

**N9. uCO3D (UnCommon Objects in 3D, Meta, CVPR 2025): UNCLEAR for eyewear; NOT USABLE for size
(objects scaled to a common size, no mm)**
- Holds: "~170,000 turn-table videos capturing objects from the LVIS taxonomy of object categories",
  "~1000 categories, grouped into 50 super-categories" (super-categories include "clothing_accessories",
  "personal_items"). Whether eyeglasses or sunglasses are among the categories: the download index
  `category_to_archives.json` lists only super-categories and no word "glass"; the paper text has no
  "sunglass", "eyeglass", "spectacle" or "goggle" (grep, 20:07). Not confirmed either way.
- Licence: "The data are released under the [CC BY 4.0 license](LICENSE)." (GitHub API: CC-BY-4.0.)
- Login needed: no for the scripts (not run). Size: "The full dataset (processed version) takes
  ~19.3 TB"; a 52-video subset is "~9.6 GB" (random categories): over this item's 200 MB limit.
- Scale: "we align all objects so they have a horizontal ground plane, similar scale, centring, and
  orientation": no metric size (crowd-sourced phone videos, no reference object stated).
- Source: https://github.com/facebookresearch/uco3d README and category_to_archives.json (20:06 to
  20:07, copies `try-ON/work/pages/raw.githubusercontent.com/i6-uco3d-readme.txt`,
  `i6-uco3d-category-archives.txt`); https://arxiv.org/html/2501.07574 (20:07, copy
  `try-ON/work/pages/arxiv.org/i6-uco3d-arxiv-html.txt`).
- Label: SOURCE; JUDGEMENT: even if it holds sunglasses, it has no size reference, so it cannot
  answer key questions 1 or 2.

**N10. Digital Twin Catalog (DTC, Meta, 2,000+ scanned objects with DSLR and Aria captures): NOT
USABLE (email submission and a dataset licence agreement to download; eyewear not confirmed)**
- Holds: "2,000 scanned 3D object models, featuring millimeter geometric accuracy relative to their
  physical counterparts", "100 DSLR-captured evaluation data of 50 objects", structured-light scanner
  "by Covision Media". Millimetre-level, not 0.1 mm. No eyewear word found in the paper text.
- Login needed: yes, personal details: "By submitting your email and accessing the DTC Dataset, you
  agree to abide by the" dataset license agreement (read with WebFetch, which gave quoted fragments;
  the project fetcher got HTTP 500 at 20:07).
- Licence: the agreement text (/datasets/dtc/license/) was not read. The arXiv paper itself is
  "License: CC BY-NC-SA 4.0" (that is the paper's licence, not necessarily the data's).
- Source: https://www.projectaria.com/datasets/dtc/ (WebFetch, about 20:08; no saved copy);
  https://arxiv.org/html/2504.08541v2 (20:08, copy `try-ON/work/pages/arxiv.org/i6-dtc-arxiv-html.txt`).
- Label: SOURCE (WebFetch summary with quotes for the access rule).

**N11. ShapeNet (ShapeNetCore, ShapeNetSem): NOT USABLE (gated request form; non-commercial only)**
- Evidence: Hugging Face API "gated": "manual"; the gate asks for "full name", "PI/Advisor",
  "Affiliation" and the checkbox "I agree to use this dataset for non-commercial use ONLY"; terms:
  "Researcher shall use the Database only for non-commercial research and educational purposes."
  Whether it holds eyewear was not checked (the access rule already fails).
- Source: https://huggingface.co/api/datasets/ShapeNet/ShapeNetCore and .../ShapeNetSem-archive (20:16;
  answers in `work/06-tmp/api/`, deleted at the end). Label: SOURCE.

**N12. Hugging Face "shravya11/eyeglasses-dataset" (21,766 shop photos, tagged CC BY 4.0): NOT USABLE
(the photos are a shop's own product photos; the uploader cannot give them a CC licence)**
- Holds: "Total Images: 21,766", grouped by product: "1,474 unique product models" in train. Each
  product folder has `product/` photos (for example `mt6960_0.jpg` to `_3.jpg` and `_m0.jpg`) and
  `review/` photos (customer photos, likely of people wearing the frame: not opened by me).
- What I saw (3 photos of product "mt6960", 20:17): studio photos of an unworn metal frame on a grey
  background, front and three-quarter views, 2400 x 1200 pixels; the temple print reads "ST MICHEL S
  48□19-140 C6" and the other temple "eyebuydirect". So these are EyeBuyDirect's product photos, with
  the printed size readable in the photo.
- Licence: card "License: CC BY 4.0"; no source or permission statement in the card (1,133 bytes).
- Login needed: no. Download really works: yes (3 photos into `work/06-tmp/peek/`, deleted at the end).
- Source: https://huggingface.co/datasets/shravya11/eyeglasses-dataset (card and file list 20:16 to
  20:17; card copy `work/06-tmp/cards/`, deleted at the end).
- Label: SOURCE for what the card and photos show. JUDGEMENT: a CC tag set by a person who scraped a
  shop gives no right to a company to use the shop's photos; treat as "no valid licence". But it is
  evidence that shop pages publish 4 or more studio views per frame with the printed size readable
  (see the shop-page part below).

**N13. Other eyewear photo or 3D sets on Hugging Face with no licence: NOT USABLE (no licence found)**
- "dnth/eyewear-retrieval-dataset" (20,964 rows with "brand", "product_type", "image"; card has no
  licence), "svjack/eyewear-dataset" (20,964 images; no licence), "Ostgot/glasses-photos",
  "Ostgot/glasses-3d-models", "Ostgot/glasses-3d-output" (cardData None: no card, no licence; the same
  owner's "glasses-catalog" was already judged in desk-b C8), "SkubiXTX/Under-rim_glasses_dataset"
  (no card). "Adi-0-0-Gupta/Eyewear-Dataset-1024": README answered HTTP 401 (private or removed).
- Source: Hugging Face API and cards, 20:16 to 20:18 (answers in `work/06-tmp/`, deleted at the end).
- Label: SOURCE.

**N14. Zenodo search (public API, 20:18): no measured frame dataset; the eyewear items found are NOT
USABLE or not data**
- Queries "eyeglass frame", "spectacle frame", "eyeglasses 3D", "glasses frame dataset", "eyewear
  dataset" (12 best matches each). Found: "Diverse Dataset for Eyeglasses Detection: Extending the
  Flickr-Faces-HQ (FFHQ) Dataset" (record 14252074, labels only, "cc-by-nc-nd-4.0": non-commercial, not
  usable); "Glasses" (record 10363042, CC BY 4.0, 4 thumbnail files; per the search result it comes
  from Objaverse / Sketchfab, so it is covered by D2); "Eyes on Fandat" (a 1,481-byte CSV of face
  labels and suggested frame shapes, no frame geometry); "Algorithmic Eyewear" (record 15571483:
  "a collection of 100 unique AI artworks ... created using Midjourney 4", GitHub licence None: not
  data, not usable); "ION Exchangeable Glasses Dataset" (record 10894643: "restricted"). Everything else
  was papers or unrelated.
- Source: https://zenodo.org/api/records?q=... (answers `work/06-tmp/api/zenodo-*.json`, deleted at
  the end); https://github.com/jayrosen-design/Algorithmic-Eyewear README (20:19, copy
  `try-ON/work/pages/raw.githubusercontent.com/i6-algorithmic-eyewear-readme.txt`).
- Label: SOURCE (search answers). Not proof that nothing exists.

**N15. Other parametric-frame repositories found on GitHub (20:19): NOT USABLE or not checked
further**
- "BobH222/freecad-eyewear-project" ("Parametric FreeCAD eyewear/frame design"), "SharpCoder/glasses-
  generator" ("An older project where I tried to parametrically generate frames"),
  "chrystalquek/parametric-glasses": GitHub "license": None = no licence found, NOT USABLE.
  "f1yn/project-helios" ("A fully parametric glasses design, optimized for 3D printing"): licence
  "Other" (NOASSERTION) and README answered HTTP 404 at the path tried: UNCLEAR, not used.
  "ad-si/physibles" (MIT, a mixed collection that includes "glasses"): not opened (time).
- "zajalist/optiframe" (MIT): measures LENS outlines on a printed "100 × 70 mm sheet" with "its 50 mm
  ruler line"; its "SAM 2.1 edge proposal" needs "NVIDIA CUDA GPU"; its own README: "The proposed
  0.5 mm target is a validation gate, not a demonstrated accuracy claim." Not a dataset; its
  calibration-sheet idea is noted for item 3 (JUDGEMENT).
- Source: GitHub search API answers (20:19); README copy
  `try-ON/work/pages/raw.githubusercontent.com/i6-optiframe-readme.txt`.
- Label: SOURCE.

**N16. Shop product pages (several studio photos + printed size): NOT USABLE (the terms of EyeBuyDirect and Zenni forbid copying, commercial use and robots; Warby Parker's terms could not be read, HTTP 403) [checker 04]**
- What exists: shops publish several studio views of each UNWORN frame plus its printed size. Seen
  in N12: EyeBuyDirect's front and three-quarter photos with "48□19-140" readable on the temple. Such
  a printed size is a ±0.5 mm reference at best (ISO 12870 tolerance), so even with permission it
  could not judge ±0.5 mm (JUDGEMENT, one-fifth rule).
- EyeBuyDirect terms: "All text, graphics, user interfaces, visual interfaces, photographs ... are
  owned, controlled, and licensed by Eyebuydirect"; "this license does not include any use of data
  mining, robots, or similar data gathering and extraction tools"; "You agree not to modify,
  distribute, disclose or create works wholly or partially based on the Services."
- Zenni Optical terms: "images, sounds, videos, photographs and other content ... ("Materials") are
  owned by, used with permission or under license by Zenni"; "The Service and the Materials are for
  your information and personal use only and not for commercial exploitation"; "use any robot, spider
  or other automatic program or device, or manual process to monitor, copy, summarize, or otherwise
  extract information from this Service" (listed among prohibited uses).
- Warby Parker terms: refused, HTTP 403 to the project fetcher (20:20) and to WebFetch (20:21): not
  read (section K).
- Source: https://www.eyebuydirect.com/terms-of-use (20:20, copy
  `try-ON/work/pages/www.eyebuydirect.com/i6-eyebuydirect-terms.txt`, lines 151, 155, 173);
  https://www.zennioptical.com/terms-of-use (20:21, copy
  `try-ON/work/pages/www.zennioptical.com/i6-zenni-terms2.txt`, lines 298 to 337; the first path tried,
  /terms, gave HTTP 404).
- Label: SOURCE. No product images were collected from any shop site.

**N17. Differentiable renderers that fail a rule: nvdiffrast (non-commercial), PyTorch3D (no CPU
Windows wheel; GPU advised), Kaolin (CUDA wheels), redner and SoftRas (no Python 3.13 Windows wheel;
SoftRas is CUDA code)**
- nvdiffrast: NOT USABLE. "Nvidia Source Code License (1-Way Commercial)"; "3.3 Use Limitation. The
  Work and any derivative works thereof only may be used or intended for use non-commercially";
  "'non-commercially' means for research or evaluation purposes only". Not on PyPI (HTTP 404).
- PyTorch3D: licence fine ("BSD License For PyTorch3D software"), but UNCLEAR on this laptop: "Several
  components have underlying implementation in CUDA ... A subset of these components have CPU
  implementations in C++/PyTorch. It is advised to use PyTorch3D with GPU support"; prebuilt wheels
  are "with CUDA for Linux"; PyPI pytorch3d 0.7.4 has no cp313 Windows wheel (3 files). It would need
  a source build with a C++ compiler.
- Kaolin (NVIDIA): code "Apache License 2.0" (GitHub API), but installation is "pip install
  kaolin==0.18.0 -f https://nvidia-kaolin.s3.us-east-2.amazonaws.com/torch-{TORCH_VERSION}_cu
  {CUDA_VERSION}.html" (CUDA builds); CPU-only use not documented in the lines read: NOT USABLE here
  (JUDGEMENT).
- redner: "MIT", but last pushed "2022-08-19"; PyPI redner 0.4.28 has no cp313 Windows wheel:
  NOT USABLE without a source build. SoftRas: "MIT License"; its rasteriser is CUDA code: folder
  `soft_renderer/cuda` holds "soft_rasterize_cuda.cpp" and "soft_rasterize_cuda_kernel.cu" (GitHub
  contents API, 20:26): NOT USABLE on this laptop without porting.
- Source: LICENSE copies `try-ON/work/pages/raw.githubusercontent.com/i6-lic-nvdiffrast.txt`,
  `i6-lic-pytorch3d.txt`; `i6-pytorch3d-install.txt`; `i6-kaolin-readme.txt` (20:24 to 20:25); GitHub
  and PyPI APIs (20:24 to 20:25).
- Label: SOURCE.

**N18. WORN-glasses face datasets: NOT USABLE (academic or non-commercial only), and none has frame
measurements in mm**
- Specs on Faces (SoF): "42,592 (2,662×16) images for 112 persons ... who wear glasses"; "The dataset
  is FREE for reasonable academic fair use"; ground truth is "17 facial landmarks" and glasses/face
  rectangles ("the glasses/face rectangles of approximately 110 images are inaccurate"): no frame
  size. Source: https://sites.google.com/view/sof-dataset (20:28, copy
  `try-ON/work/pages/sites.google.com/i6-sof-dataset.txt`).
- Microsoft Face Synthetics (computer-made faces, class "GLASSES = 16"): "can be used for
  **non-commercial** research". Source: https://github.com/microsoft/FaceSynthetics README (20:28, copy
  `try-ON/work/pages/raw.githubusercontent.com/i6-facesynthetics-readme.txt`).
- FFHQ eyeglasses labels (Zenodo 14252074): "cc-by-nc-nd-4.0" (N14). CelebAMask-HQ (used by
  glasses-detector, C6): its terms not read by me (NOT CHECKED).
- "yu0809/video-glasses-removal" (frame segmentation trained on "procedurally rendered 3D glasses"
  over "55k public no-glasses faces"): GitHub licence "Other" (NOASSERTION), not read further;
  its README's own numbers are its author's claims ("On clean, near-frontal real photos
  glasses-detector still has higher outline recall (0.94 vs. 0.90 F)"). Source: README copy
  `try-ON/work/pages/raw.githubusercontent.com/i6-video-glasses-removal-readme.txt` (20:27).
- A web search for photos of people wearing glasses WITH ground-truth frame width, lens height or
  pupillary distance (20:28) found only patents and the sets above: not found by me.
- Label: SOURCE.

**N19. NAVI (Google, 36 scanned objects with in-the-wild photos): NOT USABLE for this goal (no eyewear
object)**
- The public object list (slides "NAVI Dataset list of objects (public)") names 36 objects from
  "3d_dollhouse_sink" to "weisshai_great_white_shark" (toys, showpieces, a shoe, a drill, bottles);
  no glasses, sunglasses or spectacles (grep and full read of the slide text, 20:30). Licence page not
  read (not needed).
- Source: https://github.com/google/navi README (20:30, copy
  `try-ON/work/pages/raw.githubusercontent.com/i6-navi-readme.txt`); slides
  https://docs.google.com/presentation/d/1LCWUBQHs3oGi1bwCQjgLm8-etV9Y8ldPSpFN0BLoi6o/htmlpresent
  (20:30, copy `try-ON/work/pages/docs.google.com/i6-navi-objects-slides.txt`).
- Label: SOURCE.

## F. Not found by me

Each line: what was looked for, where, and the result. One search finding nothing is not proof that
nothing exists.

- Open data of REAL frames with an independent reference known to 0.1 mm or better (metrology
  scanner, CMM or caliper, published with photos): not found by me. Looked in: MEGANE (N1), Guzman &
  Agudo 2026 (N2), Zhang 2024 (N3), Wang 2020 (N4), GSO (N5), ABO (N6), CO3D (N7), MVImgNet 1 and 2
  (N8), uCO3D (N9), DTC (N10), ShapeNet (N11), OmniObject3D (D1: real scans at real scale but no
  accuracy figure, 5 novelty frames), NAVI (N19); Hugging Face dataset search for "eyeglasses",
  "eyewear", "sunglasses", "spectacles", "glasses", "glasses-frame" (20:16); Zenodo API, 5 queries
  (20:18); GitHub repository search (8 queries, 20:00 to 20:19); web searches (19:59 to 20:30,
  standard and extended).
- Open data of real UNWORN frames from several views WITH a size reference: not found by me. The only
  real multi-view unworn sets found have no size reference (D4 robot videos) or are a shop's photos
  without a valid licence (N12). OmniObject3D's iPhone videos on a calibration board would qualify
  if its glasses videos exist (D1: UNCLEAR, the Drive listing could not be read past 50 entries).
- Open data of WORN frames with frame measurements in mm: not found by me (N18; only patents
  describe such measuring).
- Public frame-tracer files (VCA "TRCFMT" lens-shape traces) as an outline reference: a web search
  (20:29) found only a format description on a vendor wiki, no sample sets: not found by me.
- Wikimedia Commons: "Category:Eyeglass frames" holds 5 files and 8 subcategories (API, 20:21); no
  systematic multi-view + printed-size photos seen; not opened further.
- Objaverse-XL (Thingiverse, GitHub and other sources) eyewear count: not counted (time; its
  per-object names are not in the main annotation I know of: NOT CHECKED).
- Thingiverse and Printables printable frames: not counted (section K).
- An eyeglass-FRAME segmentation model (for frames on a table) with a company licence: not found by
  me. Hugging Face model search "glasses-segmentation", "eyeglasses", "eyeglass", "glasses-detector"
  (20:34) gave a FLUX.1-Kontext-dev LoRA ("jroessler/flux-kontext-segmentation-glasses", base model
  FLUX.1-Kontext-dev, whose licence was not read), image classifiers, robot policies and an ONNX file
  with no card ("joze2344/glasses-detector"); none checked further. More HF dataset searches
  ("glasses-3d", "eyewear-3d", "glasses-mesh", "frame-3d-glasses", 20:34) found only the Ostgot sets
  (N13).
- Material / BRDF estimation from a few photos on CPU with a company licence: not searched in this
  item (time spent on data first; left to item 9's short check).

## K. Skipped and why

For the lead to copy into `try-ON/docs/research/skipped-and-why.md` (not edited by me).

- Sketchfab (model pages and API): `[SSL: WRONG_VERSION_NUMBER] wrong version number (_ssl.c:1032)`
  from the project tools (api.sketchfab.com, 20:15, two models) and `error:100000f7:SSL
  routines:OPENSSL_internal:WRONG_VERSION_NUMBER` from WebFetch (sketchfab.com model page, 20:15).
  Instead: licences read from Objaverse metadata and from inside the GLB files (D2).
- Printables search: `URLError: <urlopen error [SSL: WRONG_VERSION_NUMBER] wrong version number
  (_ssl.c:1032)>` (20:29). Not retried.
- Thingiverse search: HTTP 200 but "text 0 letters" (page built by script; 20:29). Its API needs a
  token (not used). Not retried.
- Warby Parker terms of use: HTTP 403 to the project fetcher (20:20) and "The server returned HTTP 403
  Forbidden." to WebFetch (20:21).
- Roboflow Universe eyeglass dataset page: HTTP 403, title "Just a moment..." (bot check; 20:31).
  Roboflow downloads were not tried (an account is normally asked: NOT CHECKED).
- Kaggle "Glasses Segmentation Synthetic Dataset" page: HTTP 200, "text 0 letters" (script page;
  20:27). Its licence was seen only in a search result ("CC BY-NC 4.0"); downloads from Kaggle need
  "a free Kaggle account" (glasses-detector README).
- Digital Twin Catalog page (projectaria.com/datasets/dtc): HTTP 500 to the project fetcher (20:07);
  WebFetch worked and showed the email-submission rule (N10).
- MVImgNet project page gaplab.cuhk.edu.cn: `URLError: <urlopen error [Errno 11001] getaddrinfo
  failed>` (20:02). The GitHub README was used instead.
- OmniObject3D Google Drive "videos_processed" folder: only the first 50 archives are listed to a
  plain reader; the full-list view `drive.google.com/embeddedfolderview` is "NOT FETCHED: the site's
  robots.txt disallows this page" (20:04). Whether glasses videos exist: UNCLEAR.
- Hugging Face "Adi-0-0-Gupta/Eyewear-Dataset-1024": README "HTTP 401" (private or removed; 20:17).
- Zenni terms at /terms: HTTP 404 (20:20); /terms-of-use worked (N16).
- Name lookups failed once each and worked on retry: api.github.com (20:00), raw.githubusercontent.com
  (20:00), fuel.gazebosim.org (20:01) (`getaddrinfo failed`).

## X. Samples downloaded

All under `eyewear-reconstruction/data/`, each folder with a LICENCE.txt; one line per file in
`data/SOURCES.md` (URL, date and time, licence, bytes, SHA-256). Total 30,208,908 bytes (about
30 MB) of the 200 MB allowed (sum read from the disk at 20:32; LICENCE.txt and SOURCES.md included).

- `data/omniobject3d-glasses/glasses_002/`: model.glb (1,800,764 bytes, SHA-256 c0e33647...2376f),
  metadata.json (2,983), thumbnail.jpg (18,932), renders/000.png to 015.png + transforms.json
  (1,275,706 bytes together). CC BY 4.0. A REAL scanned children's/novelty plastic frame (cat-ear
  shape), mesh simplified to 100,000 triangles, normalised units (mm back via metadata "scale").
- `data/objaverse-eyewear/`: 06659320c6024a2ea7a23d5c6f697b2c.glb "Eyeglass Frames" (13,208,320
  bytes, SHA-256 b6eb5144...d6a54) and 97a01b34ff944f928e39fb947b1ed09d.glb "Black Round Glasses"
  (2,266,216 bytes, SHA-256 55f04841...cf0cc). CC BY 4.0 (authors in LICENCE.txt). Computer-made.
- `data/lerobot-manipulate-glasses/`: front_episode_000020.mp4 (11,616,426 bytes, SHA-256
  51f5528c...0974b), info.json, README.md. Apache-2.0. Real camera, unworn glasses, no scale.
- Full SHA-256 values: `data/SOURCES.md`.

## C2. Disk clean-up

- E: free at the start of the item: 8.92 GB (read 19:58, 8.923828125 GB). E: free at the end:
  9,538,273,280 bytes (about 8.88 GiB; read 20:35:19).
- Deleted at 20:16: 134 Objaverse metadata shards in `work/06-tmp/objaverse/` (483,356,098 bytes),
  used only to read the licences of the 278 eyewear objects.
- Deleted at 20:35: the whole `eyewear-reconstruction/work/06-tmp/` folder (128,576,508 bytes in
  158 files; E: free went from 9,407,356,928 to 9,536,311,296 bytes). It held: my scripts (api.py,
  hf_files.py, hf_tree_count.py, hf_cards.py, dl.py, glb_bbox.py, glb_world_bbox.py, omni_glasses.py,
  objaverse_lvis.py, objaverse_path.py, abo_check.py, abo_all.ps1, zenodo_search.py, pypi_check.py,
  sizes.py, cv_check.py, dl_omni_renders.ps1), API answers (97 files), ABO listing metadata (about
  88 MB), Objaverse annotation files (about 21 MB), 3 extra Objaverse models read for size (about
  4 MB), thumbnails and peek photos. The empty `eyewear-reconstruction/work/` folder was removed too.
- Deleted at 20:35: `try-ON/work/pages/www.zennioptical.com/i6-zenni-terms.html` and `.txt` (the
  1,961,461-byte HTTP 404 page; the error is recorded in section K).
- Freed in all: 483,356,098 + 128,576,508 + 1,961,461 = 613,894,067 bytes (about 614 MB).
- Kept: the samples in `data/` (30,208,908 bytes, section X) and 94 page copies named `i6-*` in
  `try-ON/work/pages/` (the evidence for the quotes; about 9.7 MB), with their lines in
  `try-ON/logs/fetch-log.csv` (written by the fetcher).
- Programs: none of mine still running (process list checked at 20:34: no process with
  "eyewear-reconstruction", "06-tmp" or "chrome-runs" in its command line except the checking shell
  itself). Nothing installed; nothing written to C: or D:.
