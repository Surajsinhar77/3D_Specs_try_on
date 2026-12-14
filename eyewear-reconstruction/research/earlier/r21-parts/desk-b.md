# r21-B desk research: turning a real eyeglass frame into an accurate 3D model (glTF) on a CPU-only laptop

Writer: helper r21-B for agent r21 (only writer of this file).
Started: 2026-12-12 16:30 (clock read with Get-Date).
Status: FINISHED 17:12 (started 16:30). Desk research only; nothing downloaded or installed.

Labels used: SOURCE (page opened by me on 2026-12-12; URL, exact words, saved copy path),
SEARCH RESULT ONLY (snippet seen, page not opened), COMPANY CLAIM (a maker's own words about its
product), JUDGEMENT (my own reading). Saved copies are under `work/pages/<site>/`.

Order of the parts: A (TripoSR and Stable Fast 3D files, licences, CPU), B (licences of the
other tools and models), C (eyeglass-frame papers), D (thin, transparent and shiny objects),
E (method families and how they fail on frames), F (how accuracy is measured).

## Part A. TripoSR and Stable Fast 3D (SF3D): files, licence, CPU (topic 5)

**A1. TripoSR's weights are one file, model.ckpt, of 1,677,246,742 bytes (about 1.68 GB).
The other files are tiny (config.yaml 987 bytes, README.md 2,488 bytes, .gitattributes, and a
"figures" folder).**
- **Evidence:** Hugging Face file list (API): `"size":1677246742 ... "path":"model.ckpt"`,
  `"size":987,"path":"config.yaml"`, `"size":2488,"path":"README.md"`.
- **Source:** https://huggingface.co/api/models/stabilityai/TripoSR/tree/main (opened 2026-12-12
  16:30); copy `work/pages/huggingface.co/hf-api-triposr-tree.txt`.
- **Label:** SOURCE.

**A2. TripoSR (code and weights) is under the MIT licence, so company (commercial) use is allowed,
with the copyright notice kept.**
- **Evidence:** Model card: "License: MIT". README: "The model is released under the MIT license,
  which includes the source code, pretrained models, and an interactive online demo." LICENSE file:
  "MIT License / Copyright (c) 2024 Tripo AI & Stability AI / Permission is hereby granted, free of
  charge, to any person obtaining a copy ... to use, copy, modify, merge, publish, distribute,
  sublicense, and/or sell copies ... subject to the following conditions: The above copyright notice
  and this permission notice shall be included in all copies or substantial portions of the Software."
- **Source:** https://huggingface.co/stabilityai/TripoSR (copy `work/pages/huggingface.co/hf-triposr-card.txt`);
  https://raw.githubusercontent.com/VAST-AI-Research/TripoSR/main/README.md (copy
  `work/pages/raw.githubusercontent.com/triposr-readme.txt`);
  https://raw.githubusercontent.com/VAST-AI-Research/TripoSR/main/LICENSE (copy `.../triposr-license.txt`).
  All opened 2026-12-12 16:30 to 16:34.
- **Label:** SOURCE. That this means company use is allowed: JUDGEMENT from the MIT text (not legal advice).
  The card also has a "Misuse" paragraph (do not make disturbing or offensive models); it adds no
  revenue limit.

**A3. TripoSR's own script falls back to the CPU when no CUDA GPU is found.**
- **Evidence:** run.py: `"--device", default="cuda:0"`, help text "If no CUDA-compatible device is
  found, will fallback to 'cpu'"; code `if not torch.cuda.is_available(): device = "cpu"`.
- **Source:** https://raw.githubusercontent.com/VAST-AI-Research/TripoSR/main/run.py (opened 16:32);
  copy `work/pages/raw.githubusercontent.com/triposr-run-py.txt`.
- **Label:** SOURCE. How long it takes on a CPU: not stated anywhere I read (the only time given is
  "less than 0.5 seconds on an NVIDIA A100 GPU"; README) - NOT FOUND BY ME. Stability AI's launch post
  says "TripoSR runs under low inference budgets (even without a GPU)" and "our model is fully accessible
  to users with or without GPUs", with no CPU figure (COMPANY CLAIM; https://stability.ai/news/triposr-3d-generation,
  opened 16:58, copy `work/pages/stability.ai/stability-news-triposr.txt`; the same post says the MIT
  licence allows "commercialized, personal, and research use"). A search summary quoted a blog guessing
  "roughly 30 seconds per mesh" on CPU (SEARCH RESULT ONLY, not opened, not measured).

**A4. TripoSR needs the compiled package torchmcubes (marching cubes, C++ with optional CUDA).
torchmcubes builds a CPU-only version when there is no CUDA toolkit, but it needs a C++20 compiler
(on Windows: Visual Studio 2019 16.11 or later) and CMake 3.24 or later.**
- **Evidence:** TripoSR requirements.txt line: `git+https://github.com/tatsy/torchmcubes.git`.
  tsr/models/isosurface.py: `from torchmcubes import marching_cubes`, and on AttributeError it prints
  "torchmcubes was not compiled with CUDA support, use CPU version instead." and runs
  `self.mc_func(level.detach().cpu(), 0.0)`. torchmcubes README: "Backend is implemented with C++ and
  CUDA."; "C++20 compiler (GCC 10+, Clang 12+, or Visual Studio 2019 16.11+), required by recent
  PyTorch headers"; "CUDA Toolkit 12 or later (optional, only for GPU support ...)"; "Without a CUDA
  toolkit a CPU-only build is produced. CUDA tensors are then processed on the CPU with a warning.";
  "CMake (3.24 or later)"; install with `pip install --no-build-isolation git+https://github.com/tatsy/torchmcubes.git`;
  licence "Mozilla Public License 2.0, 2019-2026 (c) Tatsuya Yatagawa".
- **Source:** https://raw.githubusercontent.com/VAST-AI-Research/TripoSR/main/requirements.txt
  (copy `.../triposr-requirements.txt`); https://raw.githubusercontent.com/VAST-AI-Research/TripoSR/main/tsr/models/isosurface.py
  (copy `.../triposr-isosurface-py.txt`); https://raw.githubusercontent.com/tatsy/torchmcubes/master/README.md
  (copy `.../torchmcubes-readme.txt`). Opened 16:31 to 16:34.
- **Label:** SOURCE. JUDGEMENT: so a CPU run is supported by the code, but the install needs a
  C++ build on Windows. Whether Visual Studio Build Tools and CMake are already on this PC is for
  r21 to check in `memory/already-on-this-pc.md` (rule 23). A pure-Python replacement (for example
  scikit-image's marching_cubes, which is on this PC per CLAUDE.md) would need a small code change;
  that is my judgement, not something the TripoSR repo offers.

**A5. TripoSR's requirements pin old package versions: Pillow==10.1.0, transformers==4.35.0,
trimesh==4.0.5, xatlas==0.0.9, moderngl==5.10.0, plus rembg, gradio, imageio[ffmpeg].**
- **Evidence:** the requirements.txt lines as listed above.
- **Source:** copy `work/pages/raw.githubusercontent.com/triposr-requirements.txt` (opened 16:31).
- **Label:** SOURCE for the list. Checked for one pin: PyPI lists no Python 3.13 (cp313) wheel for
  Pillow 10.1.0 (0 file names with "cp313"; it has cp312 Windows wheels; uploaded 2023-10-15), so on this
  PC's Python 3.13 pip would have to build Pillow from source (SOURCE: https://pypi.org/pypi/Pillow/10.1.0/json,
  opened 16:57, copy `work/pages/pypi.org/pypi-pillow-10.1.0.txt`). JUDGEMENT: r21 should expect to
  relax the pins (or use an older Python); the other pins were not checked.

**A6. TripoSR's README says the default run "takes about 6GB VRAM for a single image input"; output
can be vertex colours or a baked texture (`--bake-texture`); marching-cubes resolution default 256
(`--mc-resolution`); chunk size default 8192 ("Smaller chunk size reduces VRAM usage but increases
computation time").**
- **Source:** README copy `.../triposr-readme.txt`; run.py copy `.../triposr-run-py.txt`.
- **Label:** SOURCE. JUDGEMENT: 6 GB is GPU memory; on the CPU it becomes normal RAM use, and
  1.68 GB of weights plus a 256^3 grid should fit in 16 GB, but no page I read states CPU RAM use.

**A7. TripoSR does not take the camera as input (it "guesses" it), and its accuracy numbers are
given without units, after aligning each result to the true shape; none is in millimetres.**
- **Evidence:** Tech report: "we have opted to allow the model to 'guess' the camera parameters (both
  extrinsics and intrinsics) during training and inference." Metrics: "We sample 10K points from these
  surfaces to calculate the Chamfer Distance (CD) and F-score (FS) ... we use a brute-force search
  approach to align the predictions with the ground truth shapes ... and further employ the Iterative
  Closest Point (ICP) method to refine the alignment." Results, GSO (about 300 objects): TripoSR CD
  0.111, FS@0.1 0.651, FS@0.2 0.871, FS@0.5 0.980. OmniObject3D: CD 0.102, FS@0.1 0.677, FS@0.2
  0.890, FS@0.5 0.986. Trained "for 5 days on 22 GPU nodes each with 8 A100 40GB GPUs" (model card).
- **Source:** https://arxiv.org/html/2403.02151 (opened 16:37; copy
  `work/pages/arxiv.org/arxiv-html-2403.02151-triposr.txt`); abstract page copy `.../arxiv-2403.02151-triposr.txt`.
- **Label:** SOURCE. JUDGEMENT: the report does not say in the lines I read how the shapes were
  scaled; the F-score threshold (0.1) is in the scene units of the test shapes (my reading, not
  stated), so these numbers cannot be turned into mm, and the real size must come from elsewhere; for a 140 mm wide frame they say nothing about
  a 2 mm thick rim. Training data is Objaverse renders ("a carefully curated subset ... available
  under the CC-BY license", model card).

**A8. Stable Fast 3D (SF3D) weights are one file, model.safetensors, of 4,024,289,892 bytes (about
4.0 GB; "1B params", F32). The model is gated: one must log in to Hugging Face and accept the
licence to download it.**
- **Evidence:** file list: `"size":4024289892 ... "path":"model.safetensors"`, plus LICENSE.md 11,726
  bytes, config.yaml 2,405, README.md 5,430, sf3d.gif 2,809,667. Card: "You need to agree to share
  your Hugging Face information to access this model ... you have to accept the conditions to access
  its files and content." README: "Run `huggingface-cli login` in the environment and enter the token."
- **Source:** https://huggingface.co/api/models/stabilityai/stable-fast-3d/tree/main (copy
  `work/pages/huggingface.co/hf-api-sf3d-tree.txt`); https://huggingface.co/stabilityai/stable-fast-3d
  (copy `.../hf-sf3d-card.txt`); https://raw.githubusercontent.com/Stability-AI/stable-fast-3d/main/README.md
  (copy `work/pages/raw.githubusercontent.com/sf3d-readme.txt`). Opened 16:30 to 16:35.
- **Label:** SOURCE. JUDGEMENT: the login step clashes with this task's rule "do not log in anywhere";
  the owner would have to do it himself.

**A9. SF3D licence: Stability AI Community License. Free for commercial use only for individuals or
organisations with annual revenue of US $1,000,000 or less; above that an Enterprise licence must be
bought. Commercial use from research also requires registering with Stability AI.**
- **Evidence:** Card: "Community License: Free for research, non-commercial, and commercial use by
  organizations and individuals generating annual revenue of US $1,000,000 (or local currency
  equivalent) or less ... If your annual revenue exceeds US $1M, any commercial use of this model or
  derivative works thereof requires obtaining an Enterprise License directly from Stability AI."
  Licence page: "if a Core Model, or a Derivative Work thereof, is utilized in your research, and that
  research will be used for a commercial purpose (i.e., within a product or service), you must
  register with Stability AI and may also need to obtain a paid Enterprise License if the annual
  revenue ... exceeds $1M." Also: "you own outputs generated from the Core Models".
- **Source:** card copy `.../hf-sf3d-card.txt`; https://stability.ai/license (opened 16:36; copy
  `work/pages/stability.ai/stability-community-license.txt`).
- **Label:** SOURCE. JUDGEMENT: company use = CONDITIONAL (register; free under US $1M revenue;
  paid above). The licence file itself (GitHub copy, not gated) says: "If You are using or distributing
  the Stability AI Materials for a Commercial Purpose, You must register with Stability AI at
  (https://stability.ai/community-license). If at any time You or Your Affiliate(s), either individually
  or in aggregate, generate more than USD $1,000,000 in annual revenue ..."; the licence is "revocable";
  "You own any outputs generated from the Models"; distribution needs a "Notice" text file (SOURCE:
  https://raw.githubusercontent.com/Stability-AI/stable-fast-3d/HEAD/LICENSE.md, opened 16:59, copy
  `work/pages/raw.githubusercontent.com/sf3d-license-md.txt`; 11,726 bytes, same size as the gated
  LICENSE.md on Hugging Face).

**A10. SF3D runs on the CPU (documented), but it needs two compiled packages of its own
(texture_baker, uv_unwrapper); on Windows the README calls support "experimental" and asks for
Visual Studio 2022. Default run "takes about 6GB VRAM". Output is a GLB (glTF binary) with a UV
texture and predicted roughness and metallic values.**
- **Evidence:** README: "Optional: CUDA or MPS has to be available"; "For Windows (experimental):
  Visual Studio 2022"; "CPU backend will automatically be used if no GPU is detected in your system.
  If you have a GPU but are facing issues ... set the environment variable `SF3D_USE_CPU=1`"; "This will
  save the reconstructed 3D model as a GLB file"; "takes about 6GB VRAM". requirements.txt ends with
  `./texture_baker/` and `./uv_unwrapper/` and pins `numpy==1.26.4`, `transformers==4.42.3`,
  `rembg[gpu]==2.0.57`. Card: "generates a textured UV-unwrapped 3D mesh asset"; "predicts per-object
  material parameters (roughness, metallic)"; "expects an input size of 512x512 pixels"; "create a 3D
  model from a single image in under one second" (no hardware named in that sentence).
- **Source:** README copy `.../sf3d-readme.txt`; requirements copy `.../sf3d-requirements.txt`
  (opened 16:36); card copy `.../hf-sf3d-card.txt`.
- **Label:** SOURCE; "under one second" is a COMPANY CLAIM. CPU time and RAM: NOT FOUND BY ME.

**A11. TripoSR's inner 3D resolution is coarse for thin rims: its triplane is 32 cells per side, raised
to 64 by one transposed convolution (kernel 2, stride 2), inside a scene box of radius 0.87; the mesh is
then cut at marching-cubes resolution 256 by default.**
- **Evidence:** config.yaml: `plane_size: 32`, `num_channels: 1024`, `radius: 0.87 # slightly larger than
  0.5 * sqrt(3)`, `num_samples_per_ray: 128`, `cond_image_size: 512`. network_utils.py:
  `class TriplaneUpsampleNetwork ... self.upsample = nn.ConvTranspose2d(self.cfg.in_channels,
  self.cfg.out_channels, kernel_size=2, stride=2)`. run.py: `--mc-resolution`, default 256.
- **Source:** https://huggingface.co/stabilityai/TripoSR/raw/main/config.yaml (opened 17:05; copy
  `work/pages/huggingface.co/hf-triposr-config-yaml.txt`);
  https://raw.githubusercontent.com/VAST-AI-Research/TripoSR/main/tsr/models/network_utils.py (17:05; copy
  `work/pages/raw.githubusercontent.com/triposr-network-utils-py.txt`).
- **Label:** SOURCE for the numbers. JUDGEMENT (arithmetic, my reading of the code, not stated by the
  authors): one triplane cell spans 1.74/64 = about 0.027 of the scene box; if a 140 mm frame filled about
  one unit of that box, a cell would be roughly 3 to 4 mm, wider than a typical 2 to 5 mm rim (C1). The
  decoder interpolates between cells, so this is not a hard limit, but it suggests TripoSR will blur or
  lose thin rims and temples. r21's own test should check this.

**A11b. The SF3D paper (by Stability AI) confirms TripoSR's 64 x 64 triplane, says low-resolution
triplanes cause "noticeable artifacts" and that TripoSR "cannot model reflective objects"; SF3D raises the
triplane to 384 x 384. Its table (H100 GPU, same unit-less metrics as A7) compares the image-to-3D models
r21 is choosing between.**
- **Evidence:** "In TripoSR, the image is encoded using DINO and passed through a Transformer network to
  generate a 3D triplane at a resolution of 64x64 ... TripoSR only learns the view-independent colors and
  cannot model reflective objects."; "low-resolution (64x64) triplanes used in TripoSR and other networks
  introduce noticeable artifacts ... The increased capacity also improves the geometry."; "resulting in
  40-channel features at 384x384 resolution"; "We use H100 GPU for comparisons." Table 1, GSO (278 objects),
  columns Time [s], CD, FS@0.1: ZeroShape 0.9 s, 0.160, 0.489; OpenLRM 2.0 s, 0.160, 0.472; TripoSR 0.3 s,
  0.111, 0.645; LGM 64.6 s, 0.195, 0.376; CRM 10.2 s, 0.179, 0.411; InstantMesh 32.4 s, 0.138, 0.549;
  SF3D 0.5 s, 0.098, 0.701. OmniObject3D (308 objects), CD / FS@0.1: TripoSR 0.103 / 0.672; InstantMesh
  0.138 / 0.560; SF3D 0.090 / 0.726.
- **Source:** https://arxiv.org/html/2408.00653 (opened 17:10; copy
  `work/pages/arxiv.org/arxiv-html-2408.00653-sf3d.txt`).
- **Label:** SOURCE (the SF3D authors' own benchmark; they compete with the others, and they note the
  others make meshes with "drastically higher polygon counts"). JUDGEMENT: on these general-object tests
  SF3D is a little better than TripoSR, and both beat the slower multi-view models; none of the numbers
  says anything about 2 mm rims or real size.
**A12. Other downloads TripoSR makes at run time: config.json only (not weights) from
"facebook/dino-vitb16" (Apache-2.0 tag; that repo's weight files are about 343 to 346 MB, not needed),
and the background-removal package rembg, which fetches its own model on first use (size not checked).**
- **Evidence:** tsr/models/tokenizers/image.py: `ViTModel(ViTModel.config_class.from_pretrained(
  hf_hub_download(repo_id=self.cfg.pretrained_model_name_or_path, filename="config.json", ...`; config.yaml:
  `pretrained_model_name_or_path: "facebook/dino-vitb16"`; run.py: `rembg_session = rembg.new_session()`,
  `image = remove_background(Image.open(image_path), rembg_session)`. HF API for facebook/dino-vitb16:
  `license: apache-2.0`, pytorch_model.bin 343,268,597 bytes.
- **Source:** https://raw.githubusercontent.com/VAST-AI-Research/TripoSR/main/tsr/models/tokenizers/image.py
  (17:06; copy `.../triposr-tokenizer-image-py.txt`); run.py copy as A3; API copy
  `work/pages/huggingface.co/hf-api-blobs-facebook__dino-vitb16.txt` (17:05).
- **Label:** SOURCE. rembg's model name, size and licence: NOT READ.
## Part B. Licences, CPU support and download sizes of the other tools and models (topic 3)

File sizes in this part come from the Hugging Face API (`/api/models/<repo>?blobs=true`), opened
2026-12-12 16:38, copies `work/pages/huggingface.co/hf-api-blobs-<owner>__<repo>.txt`; "total" is the
sum of every file in the repo (one need not download all). Licence tags are the `license` field of the
same API answer unless a licence file is quoted. "Company use" is my JUDGEMENT from the quoted text,
not legal advice.

**B1. Stable Point Aware 3D (SPAR3D, Stability AI). Single image to textured 3D mesh (GLB).
Licence: Stability AI Community License (same terms as SF3D, A9). Gated (login and accept). Weights:
model.safetensors 7,326,949,440 bytes (about 7.3 GB). CPU: documented, "really slow".**
- **Evidence:** API: `license: other, license_name: stabilityai-ai-community`, `gated: auto`. README:
  "CPU backend will automatically be used if no GPU is detected in your system. Note that this will be
  really slow."; "By default, SPAR3D consumes 10.5GB of VRAM ... low VRAM mode ... roughly 7GB";
  "For Windows (experimental): Visual Studio 2022"; "Run `huggingface-cli login`".
- **Source:** https://raw.githubusercontent.com/Stability-AI/stable-point-aware-3d/HEAD/README.md
  (opened 16:42; copy `work/pages/raw.githubusercontent.com/readme-Stability-AI__stable-point-aware-3d.txt`).
- **Label:** SOURCE. Company use: CONDITIONAL (free under US $1M revenue, register; paid above).

**B2. InstantMesh (TencentARC). Image to 3D: "4 sparse-view reconstruction model variants and a
customized Zero123++ UNet for white-background image generation" (README). Hugging Face licence tag:
apache-2.0. Files total 7,267,692,019 bytes (largest:
diffusion_pytorch_model.bin 1,732,056,502; instant_mesh_large.ckpt 1,514,818,077). CPU: not
documented; README asks for CUDA.**
- **Evidence:** API `license: apache-2.0`. README: "We recommend using `Python>=3.10`, `PyTorch>=2.1.0`,
  and `CUDA>=12.1`."; "Release Zero123++ fine-tuning code."; no word "CPU" in the README.
- **Source:** https://raw.githubusercontent.com/TencentARC/InstantMesh/HEAD/README.md (opened 16:41;
  copy `.../readme-TencentARC__InstantMesh.txt`); API copy `.../hf-api-blobs-TencentARC__InstantMesh.txt`.
- **Label:** SOURCE. JUDGEMENT: company use is UNCLEAR, not a plain yes: the tag says Apache-2.0, but
  its image-generation stage is a "customized Zero123++ UNet" (README), and Zero123++ weights are
  CC-BY-NC 4.0, "(or its derivatives)" included (B9); whether the customised UNet counts as a derivative
  is a legal question I did not settle. CPU-only: NO (not documented).

**B3. TRELLIS (Microsoft), image to 3D (its weight files include mesh, Gaussian "gs" and
radiance-field "rf" decoders, by their names). Models and most code: MIT. Needs "An NVIDIA GPU with at
least 16GB of memory". Some parts have other licences; its setup installs nvdiffrast (`--nvdiffrast
Install nvdiffrast`), whose licence is NON-COMMERCIAL. Weights (TRELLIS-image-large) total 3,299,240,850
bytes.**
- **Evidence:** README: "TRELLIS models and the majority of the code are licensed under the MIT
  License. The following submodules may have different licenses: diffoctreerast ... derived from the
  diff-gaussian-rasterization project ... Modified Flexicubes ..."; "Hardware: An NVIDIA GPU with at
  least 16GB of memory is necessary."; "The code is currently tested only on Linux." nvdiffrast
  LICENSE: "Nvidia Source Code License (1-Way Commercial) ... 3.3 Use Limitation. The Work and any
  derivative works thereof only may be used or intended for use non-commercially ... 'non-commercially'
  means for research or evaluation purposes only and not for any direct or indirect monetary gain."
- **Source:** https://raw.githubusercontent.com/microsoft/TRELLIS/HEAD/README.md (opened 16:39; copy
  `.../readme-microsoft__TRELLIS.txt`); https://raw.githubusercontent.com/NVlabs/nvdiffrast/HEAD/LICENSE.txt
  (opened 16:44; copy `.../lic-nvdiffrast.txt`).
- **Label:** SOURCE. CPU-only: NO (GPU "necessary"). Company use: CONDITIONAL (MIT weights, but the
  GPU renderers it uses carry their own terms; nvdiffrast is research-only).

**B4. TRELLIS.2 (Microsoft, 4B). MIT for model and code; "An NVIDIA GPU with at least 24GB of
memory is necessary"; dependencies nvdiffrast and nvdiffrec "governed by" their own licences.
Weights total 16,237,485,044 bytes. One CPU number in the README is for data conversion only.**
- **Evidence:** README: "This model and code are released under the MIT License. Please note that
  certain dependencies operate under separate license terms: nvdiffrast ... nvdiffrec"; "< 10s (Single
  CPU): Textured Mesh -> O-Voxel"; "< 100ms (CUDA): O-Voxel -> Textured Mesh"; generation times
  "Tested on NVIDIA H100 GPU".
- **Source:** https://raw.githubusercontent.com/microsoft/TRELLIS.2/HEAD/README.md (opened 16:40; copy
  `.../readme-microsoft__TRELLIS.2.txt`).
- **Label:** SOURCE. CPU-only: NO.

**B5. Hunyuan3D-2 (Tencent). Image to shape, then texture. Licence: "Tencent Hunyuan 3D 2.0
Community License"; it does NOT apply in the EU, UK and South Korea; above 1 million monthly active
users a separate licence from Tencent is needed; outputs may not be used to improve other AI models.
Repo total 74,886,107,122 bytes (many variants; one shape model file is about 4.9 GB). "6 GB VRAM for
shape generation and 16 GB for shape and texture". CPU: not documented.**
- **Evidence:** LICENSE: "THIS LICENSE AGREEMENT DOES NOT APPLY IN THE EUROPEAN UNION, UNITED KINGDOM
  AND SOUTH KOREA"; "If, on the Tencent Hunyuan 3D 2.0 version release date, the monthly active users
  of all products or services made available by or for Licensee is greater than 1 million monthly
  active users in the preceding calendar month, You must request a license from Tencent"; "You must not
  use the Tencent Hunyuan 3D 2.0 Works or any Output or results ... to improve any other AI model";
  distribution needs a "Notice" file. README: "It takes 6 GB VRAM for shape generation and 16 GB for
  shape and texture generation in total."; "Hunyuan3D 2.0 supports Macos, Windows, Linux"; no word
  "CPU". Hunyuan3D-2mini (same licence link): total 25,258,959,889 bytes, shape model about 3.8 GB.
- **Source:** https://raw.githubusercontent.com/Tencent-Hunyuan/Hunyuan3D-2/HEAD/LICENSE (opened 16:43;
  copy `.../hunyuan3d-2-license.txt`); README copy `.../readme-Tencent-Hunyuan__Hunyuan3D-2.txt` (16:40).
  The Hugging Face copy of LICENSE.txt gave HTTP 404 by the raw path I tried.
- **Label:** SOURCE. Company use: CONDITIONAL (India is inside the "Territory"; the 1 million MAU line
  matters for a billion-user goal). CPU-only: NOT DOCUMENTED.

**B6. Shap-E (OpenAI). "Generating Conditional 3D Implicit Functions" from text or a "synthetic view
image" (README). Hugging Face licence tag: MIT.
Files total 4,900,988,326 bytes (with fp16 copies; prior 1.26 GB, renderer 0.9 GB).**
- **Evidence:** API `license: mit`; sizes as listed.
- **Source:** API copy `.../hf-api-blobs-openai__shap-e.txt`.
- **Label:** SOURCE for tag and sizes. The GitHub README (opened 17:01, copy
  `.../readme-openai__shap-e.txt`) has no licence line and no CPU or GPU line; the image route is
  "conditioned on a synthetic view image ... you should remove background". CPU-only: NOT DOCUMENTED.
  GitHub LICENSE file: NOT READ.

**B6b. Regard3D (classic photogrammetry GUI): "The Regard3D source code is released under the MIT
license. The numerous third-party libraries have other licenses".** Source:
https://raw.githubusercontent.com/rhiestan/Regard3D/HEAD/README.md (opened 17:03; copy
`.../readme-rhiestan__Regard3D.txt`). Label: SOURCE. CPU need: NOT READ.

**B7. Wonder3D. Single image to multi-view images, then a mesh by optimisation (its README has
"Instant-NSR Mesh Extraction" and "NeuS-based Mesh Extraction" steps). Hugging Face licence tag: agpl-3.0. Files total 2,597,400,151 bytes.**
- **Evidence:** API `license: agpl-3.0`.
- **Source:** API copy `.../hf-api-blobs-flamehaze1115__wonder3d-v1.0.txt`.
- **Label:** SOURCE for the tag. CONFLICT: the GitHub README says "Wonder3D is under MIT lincense
  [sic], it's free to use it with an acknowledgement" (https://raw.githubusercontent.com/xxlong0/Wonder3D/HEAD/README.md,
  opened 17:03, copy `.../readme-xxlong0__Wonder3D.txt`), while the Hugging Face weights are tagged
  agpl-3.0. Company use: UNCLEAR until the conflict is resolved (JUDGEMENT). CPU: the README installs
  `tiny-cuda-nn` (an NVIDIA CUDA library) for its default mesh step, and says the NeuS alternative
  "consumes less GPU memory"; so CPU-only: NO (JUDGEMENT from those lines; no CPU mode is described).

**B8. CRM (Hugging Face "Zhengyi/CRM", code "thu-ml/CRM") and LGM ("ashawkey/LGM"). Hugging Face licence tag: MIT for both. CRM files
total 12,805,606,362 bytes (two diffusion models of about 6.16 GB each plus CRM.pth 475 MB). LGM
total 4,980,679,925 bytes (model.safetensors 1.66 GB; fp16 830 MB).**
- **Source:** API copies `.../hf-api-blobs-Zhengyi__CRM.txt`, `.../hf-api-blobs-ashawkey__LGM.txt`.
- **Label:** SOURCE for tags and sizes. CRM README (opened 17:01, copy `.../readme-thu-ml__CRM.txt`)
  runs with `CUDA_VISIBLE_DEVICES="0" python run.py` and lists as not done "Optimize inference code to fit
  in low memery GPU"; no CPU mode described, so CPU-only: NOT DOCUMENTED. LGM README: the path I tried
  (raw.githubusercontent.com/3DTopia/LGM/HEAD/README.md) gave HTTP 404; not read.

**B9. Zero123++ (SUDO AI; image to multi-view images). Code Apache 2.0; weights CC-BY-NC 4.0, which
the authors say means no commercial product pipeline. Files total 5,577,694,838 bytes.**
- **Evidence:** README: "The code is released under Apache 2.0 and the model weights are released
  under CC-BY-NC 4.0. This means that you cannot use the model (or its derivatives) in a commercial
  product pipeline, but you can still use the outputs from the model freely." Title: "Zero123++: A Single
  Image to Consistent Multi-view Diffusion Base Model"; v1.2 note: "The model always outputs a set of views
  assuming a normalized object size instead of changing w.r.t. the input." (so no real size, as with A7).
- **Source:** https://raw.githubusercontent.com/SUDO-AI-3D/zero123plus/HEAD/README.md (opened 16:43;
  copy `.../readme-SUDO-AI-3D__zero123plus.txt`); API copy (no licence tag in the API).
- **Label:** SOURCE. Company use: NO for the weights in a product pipeline.

**B10. Original 3D Gaussian Splatting code (Inria and MPII): research and evaluation only; commercial
use needs Inria's explicit consent. The 2D Gaussian Splatting (2DGS) repo carries the same licence
text.**
- **Evidence:** LICENSE.md: "Licensors grant non-exclusive rights to use the Software for research
  purposes to research users (both academic and industrial), free of charge, without right to
  sublicense.. The Software may be used 'non-commercially', i.e., for research and/or evaluation
  purposes only."; "THE USER CANNOT USE, EXPLOIT OR DISTRIBUTE THE SOFTWARE FOR COMMERCIAL PURPOSES
  WITHOUT PRIOR AND EXPLICIT CONSENT OF LICENSORS. YOU MUST CONTACT INRIA FOR ANY UNAUTHORIZED USE".
  The 2DGS LICENSE.md opens with the same "Gaussian-Splatting License" heading and the same clauses.
- **Source:** https://raw.githubusercontent.com/graphdeco-inria/gaussian-splatting/HEAD/LICENSE.md
  (opened 16:45; copy `.../lic-inria-gaussian-splatting.txt`);
  https://raw.githubusercontent.com/hbb1/2d-gaussian-splatting/HEAD/LICENSE.md (16:48; copy `.../lic-2dgs.txt`).
- **Label:** SOURCE. Company use: NO (research only). CPU: the original code uses a CUDA rasteriser
  (JUDGEMENT from the dependency name diff-gaussian-rasterization in B3; its README not opened).

**B11. COLMAP: new BSD licence (commercial use allowed with notices; third-party parts licensed
separately). Without a CUDA GPU, everything except COLMAP's own dense reconstruction runs (on the CPU,
"significant slow-down").**
- **Evidence:** "The COLMAP library is licensed under the new BSD license. Note that this text refers
  only to the license for COLMAP itself, independent of its thirdparty dependencies, which are
  separately licensed." FAQ: "If you do not have a CUDA-enabled GPU but some other GPU, you can use all
  COLMAP functionality except the dense reconstruction part. However, you can use external dense
  reconstruction software as an alternative"; "you can run all steps on the CPU by specifying the
  appropriate options (e.g., --FeatureExtraction.use_gpu=false ...). But note that this might result
  in a significant slow-down". For weak texture: "it can help to have a high resolution of the input
  images ... and a large patch window radius".
- **Source:** https://colmap.github.io/license.html (opened 16:49; copy
  `work/pages/colmap.github.io/colmap-license-page.txt`); https://colmap.github.io/faq.html (16:49; copy
  `.../colmap-faq.txt`). (The raw LICENSE.txt path on GitHub gave 404.)
- **Label:** SOURCE. Company use: YES (BSD). CPU-only: PARTLY (sparse yes; COLMAP dense no).

**B12. OpenMVS: GNU AGPL v3. AliceVision and Meshroom: MPL 2.0. Meshroom's depth-map step needs an
NVIDIA CUDA GPU; without one only "Draft Meshing" works.**
- **Evidence:** OpenMVS LICENSE begins "GNU AFFERO GENERAL PUBLIC LICENSE Version 3, 19 November 2007
  ... specifically designed to ensure cooperation with the community in the case of network server
  software." AliceVision COPYING.md: "AliceVision is licensed under the MPL2 license". Meshroom README:
  "The project is released under MPLv2". Meshroom FAQ: "The depth map computation is implemented with
  CUDA and requires an NVIDIA GPU."; "Can I use Meshroom without an NVIDIA GPU? Yes, but you must use
  Draft Meshing to complete the reconstruction."
- **Source:** https://raw.githubusercontent.com/cdcseacave/openMVS/HEAD/LICENSE (16:46; copy
  `.../lic-openmvs.txt`); https://raw.githubusercontent.com/alicevision/AliceVision/HEAD/COPYING.md
  (16:47; copy `.../lic-alicevision.txt`); https://raw.githubusercontent.com/alicevision/Meshroom/HEAD/README.md
  (16:50; copy `.../readme-alicevision__Meshroom.txt`);
  https://meshroom-manual.readthedocs.io/en/latest/faq/needs-cuda/needs-cuda.html (16:51; copy
  `work/pages/meshroom-manual.readthedocs.io/meshroom-faq-needs-cuda.txt`).
- **Label:** SOURCE. Company use: OpenMVS YES but AGPL (network use counts as distribution; keeping it
  as an offline in-house tool avoids that, JUDGEMENT); AliceVision/Meshroom YES (MPL 2.0, file-level
  copyleft, JUDGEMENT). CPU-only: Meshroom PARTLY (draft quality only). OpenMVS CPU: its README (opened 16:58,
  copy `.../readme-cdcseacave__openMVS.txt`) has no line with "CUDA", "GPU" or "CPU"; it says the scalable
  script splits a scene "when the scene does not fit the memory this machine has available". So CPU-only
  use is NOT CONFIRMED by a source I read.

**B13. RealityScan (Epic, formerly RealityCapture): free for individuals and companies under US $1
million revenue in the past 12 months; paid seats above that. Not open source.**
- **Evidence:** "Under $1 million USD in revenue? Free to use / For individuals and small businesses
  that made less than $1 million USD in revenue in the past 12 months, educational institutions, and
  students. All RealityScan features"; "Over $1 million USD in revenue? RealityScan seats".
- **Source:** https://www.realityscan.com/en-US/license (opened 16:50, rendered; copy
  `work/pages/www.realityscan.com/realityscan-license.txt`).
- **Label:** SOURCE. GPU need: the official requirements page refused me (WebFetch:
  "SSL ... WRONG_VERSION_NUMBER"; fetch_page: URLError), so only SEARCH RESULT ONLY: a search summary
  said that without a supported NVIDIA (or, from version 2.2, AMD) GPU the app does image registration
  but cannot create models or textures. Not verified.

**B14. LPIPS (the image-similarity metric code, PerceptualSimilarity): BSD 2-clause style licence
(commercial use allowed with notices).**
- **Evidence:** "Copyright (c) 2018, Richard Zhang, Phillip Isola, Alexei A. Efros, Eli Shechtman,
  Oliver Wang ... Redistribution and use in source and binary forms, with or without modification, are
  permitted provided that the following conditions are met: * Redistributions of source code must
  retain the above copyright notice ..."
- **Source:** https://raw.githubusercontent.com/richzhang/PerceptualSimilarity/HEAD/LICENSE (16:49;
  copy `.../lic-lpips.txt`).
- **Label:** SOURCE. JUDGEMENT: LPIPS uses pretrained AlexNet/VGG backbones whose weights come from
  torchvision; their terms were not read.

**B15. torchmcubes (needed by TripoSR): Mozilla Public License 2.0.** See A4. Label: SOURCE.

## Part C. Papers on 3D reconstruction of eyeglass frames (topic 1)

**C1. The 2024 paper with "usually less than 5 mm" is Zhang et al., "Mesh deformation-based
single-view 3D reconstruction of thin eyeglasses frames with differentiable rendering" (arXiv
2408.05402, 10 Aug 2024; Graphical Models vol. 135, October 2024, 101225).**
- **Evidence:** Introduction: "The eyeglasses frame can further be broken down into different thin
  elements, such as frame, temple, bridge, tip, nose pads and so on. In most cases, the width of the
  thickest part of the frame is usually less than 5 mm. These thin elements have insufficient surface
  detail and few textures to extract features." Abstract: "Reconstructing eyeglasses frames from a
  single image with traditional depth and image-based methods is extremely difficult due to their
  unique characteristics such as lack of sufficient texture features, thin elements, and severe
  self-occlusions."
- **Source:** https://arxiv.org/abs/2408.05402 (copy `work/pages/arxiv.org/arxiv-2408.05402-thin-eyeglasses.txt`);
  https://arxiv.org/html/2408.05402v1 (copy `work/pages/arxiv.org/arxiv-html-2408.05402-thin-eyeglasses.txt`).
  Opened 2026-12-12 16:52.
- **Label:** SOURCE. The 5 mm sentence has no citation or measurement behind it in the text; it is the
  authors' statement.

**C2. How that paper works and what it needs: a template mesh of a full-rim frame with 42 keypoints is
deformed (free-form deformation) to match ONE front photo, using a differentiable renderer and losses on
silhouette, keypoints, symmetry, shading. Run on a Windows 10 PC with an RTX 2070 (8 GB): keypoint
detector 0.25 s, camera pose 4 min, deformation 7 min per image.**
- **Evidence:** "we first define a class-specific eyeglasses frame template with pre-defined keypoints";
  "We implement our method with Pytorch on a Windows 10 PC with an Intel Core i7-9700KF processor (3.6
  GHz), 16 GB RAM, and a 8 GB NVIDIA GeForce RTX 2070 graphics card." Table 1 (inference time): Keypoint
  Detector 0.25s; Keypoint Refiner 0.003s; Camera Pose Estimation 4min; Unsupervised free-form deformer
  7min. Training data: "we employ the Cinema 4D modeling software to create a total of 54 3D full-frame
  eyeglass models ... six different types ... Each type of frame comes in nine different sizes that adhere
  to the China national standard GB/T 14214."
- **Source:** HTML copy as in C1.
- **Label:** SOURCE. JUDGEMENT: the optimisation (4 + 7 min on a mid GPU) would be slower on our CPU;
  no CPU time is given. No code or data link was found in the HTML text (searched "github",
  "available"): NOT FOUND BY ME.

**C3. Its accuracy is on synthetic frames only, as a vertex distance normalised by the bounding-box
diagonal (average 0.1016) and silhouette IoU (average 0.9275); NOT in millimetres. Real frames were
judged only by eye, "due to the difficulty of obtaining accurate measurements of real eyeglass frames".**
- **Evidence:** "we conducted quantitative experiments only on synthetic datasets due to the difficulty of
  obtaining accurate measurements of real eyeglass frames."; "RE = (1/n_v) sum ||v_i - v~_i|| ... the
  reconstructed model and its ground truth are normalized by the diagonal distance of the ground-truth
  model's bounding box."; Table 3: Rectangle_1 RE 0.0750 IoU 0.9488 ... Octagonal_2 0.0960 / 0.8819;
  "Average 0.1016 0.9275".
- **Source:** HTML copy as in C1.
- **Label:** SOURCE. JUDGEMENT (arithmetic, not in the paper): for a frame about 140 mm wide and 45 mm
  tall the box diagonal is roughly 150 mm, so RE 0.10 would be of the order of 15 mm average vertex
  error, far above a 2 to 5 mm rim. This reading assumes the diagonal is of a full frame model and
  should be checked before it is repeated.

**C4. The same paper says multi-view stereo (PMVS, COLMAP, 68 photos) gave "significant noise and
missing parts" on a frame, and that depth cameras "may fail to capture" thin frames. Its own limits:
fixed template topology (fails on a different bridge, on "abrupt changes in thickness or hollows"),
needs a near-front photo and a contrasting background; it covers full-rim frames only.**
- **Evidence:** "There are 68 input images for PMVS and COLMAP. As shown in Fig. 13, the reconstruction
  results given by multi-view stereo algorithms contain significant noise and missing parts, let alone the
  required multiple input images and post-processing."; "due to the low resolution of most depth cameras,
  they may fail to capture eyeglasses frames primarily consisting of thin or filamentary structures.";
  "RGB images of eyeglasses frames lack sufficient texture features, and are only a few pixels wide in
  some places."; Limitations: "it can only reconstruct surfaces with fixed topology ... our method cannot
  recover the structure of the bridge well ... not good at the reconstruction of structures with abrupt
  changes in thickness or hollows ... we recommend using common full-frame eyeglasses"; "as the shooting
  angle increases, the reconstruction accuracy begins to decrease"; "we recommend selecting a background
  that contrasts well with the color of the eyeglass frames". Also: "to the best of our knowledge, there
  are no reconstruction algorithms specially designed for thin eyeglasses frames in the literature."
- **Source:** HTML copy as in C1.
- **Label:** SOURCE (the authors' own comparison; the photo-capture settings of their COLMAP run are not
  given in the lines I read).

**C5. MEGANE ("Morphable Eyeglass and Avatar Network", arXiv 2302.04868, Feb 2023; authors'
employer not checked by me) built real 3D meshes of 43
eyeglasses this way: lenses removed, frame on an AR checkerboard with green background in a well-lit
room, about 70 photos per frame with a hand-held DSLR, cameras solved with OpenCV and COLMAP, then NeuS
(a neural surface method) trained 300k iterations on an NVIDIA V100 GPU (about 8 hours per frame), mesh
by marching cubes at 512^3.**
- **Evidence:** "We capture the Eyeglasses dataset consisting of 43 eyeglasses. The lenses from the
  eyeglasses were removed before capturing. We place the eyeglasses in a well lit indoor room. In
  addition, we place a AR-checker board with green background under the eyeglasses"; "we capture around
  70 images from different view points with a hand-held DSLR camera. The camera intrinsics are calibrated
  in advance and fixed during the entire capture. We use the OpenCV detector and COLMAP for camera
  extrinsic and intrinsic calibration."; "We employ NeuS to reconstruct the 3D mesh of each eyeglasses ...
  NeuS was trained for 300k iterations with an NVIDIA V100 GPU, which takes around 8 hours. Once trained,
  a 3D mesh of the glasses can be extracted using marching cubes with a grid resolution of 512".
  Abstract: the model handles "translucent plastic and metal" and "lens insertion" is done afterwards.
- **Source:** https://arxiv.org/abs/2302.04868 (copy `work/pages/arxiv.org/arxiv-2302.04868-megane.txt`);
  https://arxiv.org/html/2302.04868 (copy `work/pages/arxiv.org/arxiv-html-2302.04868-megane.txt`). Opened 16:53.
- **Label:** SOURCE. No mm accuracy of these meshes was reported in the lines I read. Whether the 43-frame
  data was released: NOT FOUND BY ME. JUDGEMENT: this is the closest published recipe to what r21 wants
  (real frame, multi-view photos, a marker board for scale and camera), but 8 GPU hours per frame on a
  V100 is far from our CPU-only laptop.

**C6. Guzman and Agudo, "Breaking the Sub-Millimeter Barrier: Eyeframe Acquisition from Color Images"
(arXiv 2602.16281, Feb 2026, accepted to CAI 2026): measures the lens-opening contour (frame "trace"),
not a full 3D model, from 4 calibrated cameras of an InVision system with the frame worn by a person;
best mean error 0.4238 mm, maximum 1.8466 mm, "88% of measures under 1 mm".**
- **Evidence:** "The full pipeline includes image acquisition, frame segmentation ..., depth estimation
  ..., and multi-view processing ... for precise frame contour measurement."; "It has four calibrated
  cameras ... A single shot captures images from the four cameras synchronously."; "This combination
  obtains a minimum, maximum and mean error of 0.00001 mm, 1.8466 mm and 0.4238 mm, respectively";
  "our method produces 88% of measures under 1 mm"; "the poorest results arise in regions that are
  heavily occluded"; trained on "500 measurements (4 images for each one)" from real InVision systems;
  "the study will concentrate on full-frame glasses".
- **Source:** https://arxiv.org/abs/2602.16281 (copy `work/pages/arxiv.org/arxiv-2602.16281-submm-frame.txt`);
  https://arxiv.org/html/2602.16281v1 (copy `.../arxiv-html-2602.16281-submm-frame.txt`). Opened 16:53.
- **Label:** SOURCE. Note: the table captions say "minimum, maximum and median error" while the text
  says "mean error"; the 0.4238 mm figure is one of the two. JUDGEMENT: shows sub-mm is reachable for the
  2D lens contour with calibrated multi-camera hardware and learned priors; it is not a 3D frame model.

**C7. Wang, Wang and Xu, "Eyeglasses 3D shape reconstruction from a single face image" (ECCV 2020):
recovers glasses shape from one face photo using glasses landmarks, segmentation and priors (planar,
symmetric frame; face-glasses relative motion).**
- **Evidence:** read with WebFetch (no saved copy; fetch_page refused with "SSL: CERTIFICATE_VERIFY_FAILED"):
  title and authors "Yating Wang, Quan Wang, Feng Xu"; the tool summarised the abstract (prior knowledge
  "including the relative motion between face and glasses and the flat, symmetric structure of glasses";
  "promising results" in qualitative and quantitative experiments). The tool would not give the abstract
  word for word.
- **Source:** https://www.ecva.net/papers/eccv_2020/papers_ECCV/html/5056_ECCV_2020_paper.php (16:53).
- **Label:** SOURCE (summary only, not exact words); accuracy numbers NOT READ.

**C8. Other eyeglasses items found but not opened: Maninchedda et al., "Fast 3D Reconstruction of Faces
with Glasses" (CVPR 2017; per the search snippet it reconstructs a rough glasses geometry from one image);
a Hugging Face dataset "Ostgot/glasses-catalog" whose card says "3D models of sunglasses for AR virtual
try-on. Generated with TRELLIS.2 (multidiffusion, 3 photos per product)" (opened; its API answer has no
licence field at all, and the files are brand-named folders such as "dolcegabbana_4170_703_8g/model.glb"
with photo_1 to photo_3.jpg).**
- **Source:** search results 16:52; https://huggingface.co/datasets/Ostgot/glasses-catalog (opened
  16:53; copy `work/pages/huggingface.co/hf-dataset-glasses-catalog.txt`); API
  https://huggingface.co/api/datasets/Ostgot/glasses-catalog (17:11; copy
  `.../hf-api-dataset-glasses-catalog.txt`). JUDGEMENT: no licence declared plus brand product photos =
  not usable for a company without permission; but it is a public example of the "3 product photos ->
  TRELLIS.2 -> GLB" route, which r21 could look at (not downloaded by me).
- **Label:** SEARCH RESULT ONLY for Maninchedda; SOURCE for the glasses-catalog sentence. JUDGEMENT: no
  openly licensed, measured (mm-true) 3D eyeglass dataset was found by me; marketplace models
  (TurboSquid, CGTrader) appeared in search results with editorial or paid licences (SEARCH RESULT ONLY).

## Part D. Thin, transparent and shiny objects (topic 2)

**D1. Wire objects: Liu, Ceylan, Lin, Wang, Mitra, "Image-based Reconstruction of Wire Art"
(SIGGRAPH 2017) rebuild wire objects as 3D curves from 3 photos, because normal depth and image methods
fail on "lack of features, thin elements, and severe self-occlusions". They compare against PMVS and
Line3D++ run on 15 views.**
- **Evidence:** "We present an image-based method to reconstruct wire objects from a few input images (3
  views in our experiments)."; "Reconstructing such objects with traditional depth and image based
  methods is extremely difficult due to their unique characteristics such as lack of features, thin
  elements, and severe self-occlusions."; "we tackle the challenging image correspondence problem across
  featureless wires by first generating multiple candidate 3D curve segments and then solving a global
  selection problem that balances between image and smoothness cues"; "comparisons with PMVS (Furukawa
  and Ponce 2010) and Line3D++ (Hofer et al. 2016) run on a set of input images consisting of 15 views."
- **Source:** https://geometry.cs.ucl.ac.uk/projects/2017/wire-art-reconstruction (opened 16:55; copy
  `work/pages/geometry.cs.ucl.ac.uk/ucl-wire-art-reconstruction.txt`).
- **Label:** SOURCE. Accuracy numbers and compute: NOT READ (only the project page). JUDGEMENT: the 2024
  eyeglasses paper (C1) uses nearly the same words for frames; a metal wire frame (temples, rimless
  bridges) fits this curve-based family better than a surface-based method.

**D2. Curve methods from multi-view edge maps: NEF (CVPR 2023) learns a "Neural Edge Field" from
calibrated views and fits parametric 3D curves; CurveGaussian (ICCV 2025) optimises 3D parametric curves
directly with "edge-oriented Gaussian components". Both need calibrated multi-view images; both were
judged on CAD-like data (NEF: "our benchmark with synthetic data"; CurveGaussian: "the ABC dataset and
real-world benchmarks").**
- **Evidence:** NEF abstract: "We study the problem of reconstructing 3D feature curves of an object from
  a set of calibrated multi-view images ... NEF is optimized with a view-based rendering loss where a 2D
  edge map is rendered at a given view and is compared to the ground-truth edge map". CurveGaussian
  abstract: "reconstructing 3D parametric curves directly from multi-view edge maps ... one-stage approach
  ... eliminating error accumulation"; "Accepted by ICCV 2025".
- **Source:** https://arxiv.org/abs/2303.07653 (copy `work/pages/arxiv.org/arxiv-2303.07653-nef.txt`);
  https://arxiv.org/abs/2506.21401 (copy `.../arxiv-2506.21401-curvegaussian.txt`). Opened 16:54.
- **Label:** SOURCE. GPU need, licences, accuracy in mm: NOT READ. JUDGEMENT: these give curves (centre
  lines), not a surface with thickness; a frame would still need a tube or profile swept along the curve.

**D3. Transparent objects (lenses, clear acetate): NeTO (2023) reconstructs only SOLID transparent
objects and needs a special capture rig: an LCD monitor showing Gray-code stripe patterns behind the
object, a turntable and a camera.**
- **Evidence:** Abstract: "capturing 3D geometry of solid transparent objects from 2D images via volume
  rendering. Reconstructing transparent objects is a very challenging task, which is ill-suited for
  general-purpose reconstruction techniques due to the specular light transport phenomena." Setup: "The
  system consists of a static LCD monitor, a turntable, and a camera. The monitor displays horizontal and
  vertical stripe patterns that form a Gray-coded background ... The silhouette mask information and
  environment matte can be extracted from the patterns displayed on the monitor."; other methods use
  "specially designed hardware setups ... polarization, tomography, a moving point light source, light
  field probes and gray-coded patterns".
- **Source:** https://arxiv.org/abs/2303.11219 (copy `work/pages/arxiv.org/arxiv-2303.11219-neto.txt`);
  https://arxiv.org/html/2303.11219 (copy `.../arxiv-html-2303.11219-neto.txt`). Opened 16:54 to 16:55.
- **Label:** SOURCE. JUDGEMENT: a frame with lenses is not one solid refracting body, so NeTO's
  "solid" assumption does not fit; but the idea of a screen behind the object to get clean silhouettes
  could be tried with a laptop or phone screen (an idea, untested).

**D4. TransparentGS (SIGGRAPH 2025): Gaussian-splatting inverse rendering for transparent objects; it
says plain 3D Gaussian Splatting "falls short in recovering transparent objects with nearby contents".**
- **Evidence:** Abstract: "specular reflection and refraction continue to pose significant challenges due
  to the instability and incorrect overfitting of radiance fields to high-frequency light variations.
  Currently, even 3D Gaussian Splatting (3D-GS), as a powerful and efficient tool, falls short in
  recovering transparent objects with nearby contents due to the existence of apparent secondary ray
  effects."; "accepted by SIGGRAPH 2025".
- **Source:** https://arxiv.org/abs/2504.18768 (copy `.../arxiv-2504.18768-transparentgs.txt`; 16:54).
- **Label:** SOURCE. GPU need and licence: NOT READ (JUDGEMENT: built on 3D-GS, so likely CUDA).

**D5. Shiny objects (metal frames): Ref-NeRF (2021) says NeRF methods "often fail to accurately capture
and reproduce the appearance of glossy surfaces"; NeRO (SIGGRAPH 2023) reconstructs reflective objects
from posed photos without masks, but training took about 20 hours (surface) plus 5 hours (material) per
object on a 2080Ti GPU. NeRO's real ground truth was made by painting the objects matte and scanning them
with an EinScan Pro 2X scanner; it reports Chamfer distance.**
- **Evidence:** Ref-NeRF: "While NeRF-based techniques excel at representing fine geometric structures
  with smoothly varying view-dependent appearance, they often fail to accurately capture and reproduce the
  appearance of glossy surfaces." NeRO: "Multiview reconstruction of reflective objects is extremely
  challenging because specular reflections are view-dependent and thus violate the multiview consistency,
  which is the cornerstone for most multiview reconstruction methods."; "The whole training process takes
  about 20 hours for the surface reconstruction and 5 hours for the BRDF estimation on a 2080Ti GPU.";
  "We paint non-reflective substances on objects and scan objects with an EinScan Pro 2X scanner."; "we
  adopt the Chamfer distance (CD) between the reconstructed surfaces and the ground-truth surfaces".
- **Source:** https://arxiv.org/abs/2112.03907 (copy `.../arxiv-2112.03907-refnerf.txt`);
  https://arxiv.org/abs/2305.17398 and https://arxiv.org/html/2305.17398 (copies
  `.../arxiv-2305.17398-nero.txt`, `.../arxiv-html-2305.17398-nero.txt`). Opened 16:54 to 16:55.
- **Label:** SOURCE. JUDGEMENT: 25 GPU hours per object is far beyond a CPU laptop; for us the useful
  lesson is the capture trick (matte coat, or cross-polarised light) and that view-dependent shine breaks
  photo matching.

## Part E. Method families and how they fail on frames (topic 3)

**E1. Classic photogrammetry (multi-view stereo) on frames: noisy and missing thin parts.** The 2024
eyeglasses paper ran PMVS and COLMAP on 68 photos of a frame and got "significant noise and missing
parts" (C4); MEGANE avoided MVS for the surface and used COLMAP only for the cameras, with a checkerboard
under the frame, then NeuS for the surface (C5); COLMAP's own FAQ says weakly textured surfaces need
"high resolution of the input images" and a "large patch window radius" (B11).
- **Label:** SOURCE (via C4, C5, B11). JUDGEMENT: frames are thin, low-texture and often shiny, which is
  the worst case for patch matching.

**E2. Scanners and scanning sprays: optical scanners need a matte coat on transparent or reflective
objects; the AESUB maker says the spray is "absolutely necessary for transparent or reflective objects".
Some sprays evaporate by themselves.**
- **Evidence:** "Spraying the object with a special spray before the scanning process ensures a clean and
  matte surface, which not only improves the scan quality, but also enables the scan for some products in
  the first place. The spray is absolutely necessary for transparent or reflective objec[ts]" (line cut
  in my saved text); "The essential advantage is the ability to digitize components that cannot be scanned
  by optical scanners without the spray. This includes transparent but also reflective, high-gloss ...
  components"; "self-volatilizing sprays ... the applied coating evaporates again after a while without
  leaving any residue."
- **Source:** https://www.3dnatives.com/en/aesub-spray-3d-scan-220320214/ (interview with AESUB's
  founder, 22 March 2021; opened 16:55; copy `work/pages/www.3dnatives.com/3dnatives-aesub-spray.txt`).
- **Label:** COMPANY CLAIM (a spray maker's founder). JUDGEMENT: a spray is a purchase, and the owner said
  buy nothing; NeRO (D5) also used a matte coat for its ground truth scans.

**E3. What a commercial eyewear digitizer does (Fittingbox 3D Studio): frames are posted to its studio,
a "patented StudioBox shoots the glasses from various angles", 3D modelling is "either automatic or
requires the intervention of our 3D designers", then a quality check; "usually requires 3 weeks"; "up to
5,000 frames per month" on one part of the page and "4.000 frames per month in average" on another;
"digitizes frames at the accurate size".**
- **Evidence:** the quoted lines above; also "195,000+ frames are already available in our Database";
  "our process covers the renderings of both the frames and lenses".
- **Source:** https://fittingbox.com/en/digital-frames/3d-studio (opened 16:56, rendered; copy
  `work/pages/fittingbox.com/fittingbox-3d-studio.txt`).
- **Label:** COMPANY CLAIM. Camera count, photos per frame and accuracy in mm: NOT FOUND BY ME. The
  cheaper photo-based route is in E3b (opened).

**E3b. Fittingbox also sells a cheaper "3D From Photo" route: the shop uploads "at least two product
images: one frontal view and another at a 90 degree side angle"; the result is described as "VTO Frames
with basic renderings", made "with an automatic process"; "Some type of frames are not suitable to be
digitized from photos."**
- **Evidence:** the quoted lines; the shop checks "if the asset is compliant to the photos through the 3D
  view" before use; "Digitization is free of charge within the limit of products included in your app
  subscription plan". The premium route is the "Patented Studiobox with human quality check".
- **Source:** https://info.fittingbox.com/en/virtual-try-on/shopify-app/digitize-my-products (opened 17:08,
  rendered; copy `work/pages/info.fittingbox.com/fittingbox-shopify-digitize.txt`); also
  https://fittingbox.com/en/digital-frames/solutions/3d-assets (17:08; copy
  `work/pages/fittingbox.com/fittingbox-3d-assets.txt`: "4000+ frames per month", "195,000+ frames of
  1,200+ brands").
- **Label:** COMPANY CLAIM. Which frame types are "not suitable" (the "restrictions" link) and the accuracy
  of the photo route: NOT READ. JUDGEMENT: even the market leader treats 2-photo models as "basic" and
  keeps a scanning box for quality; this matches the template-from-front-photo paper (C2 to C4).
**E4. Neural fields (NeRF, NeuS, 2DGS) and 3D Gaussian Splatting: the published frame recipe (MEGANE,
NeuS) took about 8 GPU hours per frame (C5); NeRO 25 GPU hours (D5); the original 3D Gaussian Splatting
and 2DGS code is research-only (B10).** CPU-only training times for these: NOT FOUND BY ME.
- **Label:** SOURCE (via C5, D5, B10). JUDGEMENT: on this i7-1355U with no GPU these are impractical per
  frame, unless a CPU implementation exists (not searched for lack of time).

**E5. Single-image and few-image AI image-to-3D (TripoSR, SF3D, SPAR3D, InstantMesh, TRELLIS,
Hunyuan3D-2 ...): none of the pages I read gives accuracy in millimetres or any claim about thin
structures; all were trained on general objects (Objaverse renders for TripoSR and SF3D); TripoSR's
camera is guessed, so real size must come from elsewhere (A7).** The thin-eyeglasses paper says general
methods "still perform poorly or fail to recover thin and small parts" (C4, its words, citing ref. 13).
- **Label:** SOURCE for what the pages say; JUDGEMENT that the absence of thin-structure claims matters.

**E6. Silhouette / visual hull / space carving: the best shape silhouettes alone can give is the
"visual hull", the largest object that casts the same silhouettes from the cameras used; so hollows that
never show in any silhouette cannot be recovered.**
- **Evidence:** Laurentini's group page: "the visual hull VH(O,VR) of an object O relative to a viewing
  region VR of R3 is the largest object that produces the same silhouettes (or shadows) as O observed from
  viewpoints ... belonging to VR. The visual hull is also the closest approximation of O that can be
  obtained by volume intersection from silhouettes". Original paper: Laurentini, "The visual hull concept
  for silhouette-based image understanding", IEEE TPAMI 16(2), 1994 (title and venue from a search result;
  paper not opened).
- **Source:** https://cgvg.polito.it/vhull.html (opened 17:00; copy `work/pages/cgvg.polito.it/polito-visual-hull.txt`).
- **Label:** SOURCE for the definition; failure on frames specifically: NOT FOUND BY ME. JUDGEMENT: a
  frame seen from the front and from above gives silhouettes that already show most of its shape (rims,
  bridge, temples are thin and seen edge-on or face-on), and silhouettes do not need surface texture or
  care about shine; the lens groove and the inner side of the rim are hidden hollows a visual hull cannot
  get. Silhouette carving is plain CPU work (no GPU needed). Accuracy then depends on camera calibration
  and mask quality; no published mm figure for frames was found by me.

## Part F. How 3D reconstructions are validated (topic 4)

**F1. F-score at a distance threshold d (Tanks and Temples, Knapitsch et al.): precision = percentage
of reconstructed points closer than d to the ground truth; recall = percentage of ground-truth points
closer than d to the reconstruction; F = harmonic mean.**
- **Evidence:** "For a reconstructed point r in R, its distance to the ground truth is defined as
  e_{r->G} = min_{g in G} |r - g|"; "P(d) = 100/|R| sum [e_{r->G} < d] where [.] is the Iverson bracket";
  "R(d) = 100/|G| sum [e_{g->R} < d]"; "F(d) = 2P(d)R(d)/(P(d)+R(d))"; "The F-score at a given threshold d
  is the harmonic mean of precision and recall at this threshold. It has the property that if either
  P(d) -> 0 or R(d) -> 0, then F(d) -> 0." Also: "MeshLab or CloudCompare cab be used for evaluation too.
  Make sure you set the ground-truth file as a reference, and align the reconstruction to it."
- **Source:** https://www.tanksandtemples.org/tutorial/ (Appendix B, opened 16:56; copy
  `work/pages/www.tanksandtemples.org/tanksandtemples-tutorial.txt`).
- **Label:** SOURCE (the benchmark's own page, not the 2017 paper PDF). JUDGEMENT: for a frame, d should
  be stated in mm (e.g. F@0.5 mm and F@1 mm), unlike the unit-less d of A7.

**F2. Chamfer-L1 distance, volumetric IoU and normal consistency (as defined in Occupancy Networks,
Mescheder et al., CVPR 2019).**
- **Evidence:** "The Chamfer-L1 distance is defined as the mean of an accuracy and and a completeness
  metric. The accuracy metric is defined as the mean distance of points on the output mesh to their
  nearest neighbors on the ground truth mesh. The completeness metric is defined similarly, but in opposite
  direction. We estimate both distances efficiently by randomly sampling 100k points from both meshes and
  using a KD-tree"; "Like Fan et al. we use 1/10 times the maximal edge length of the current object's
  bounding box as unit 1."; "we define a normal consistency score as the mean absolute dot product of the
  normals in one mesh and the normals at the corresponding nearest neighbors in the other mesh."; "Volumetric
  IoU is defined as the quotient of the volume of the two meshes' union and the volume of their
  intersection." (sic: the sentence as printed puts union first; IoU is intersection over union).
- **Source:** https://ar5iv.labs.arxiv.org/html/1812.03828 (opened 16:56; copy
  `work/pages/ar5iv.labs.arxiv.org/ar5iv-1812.03828-occupancy-networks.txt`).
- **Label:** SOURCE. JUDGEMENT: the "1/10 of the bounding box as unit 1" convention shows why such
  numbers are not millimetres; for a 140 mm frame, unit 1 would be 14 mm.

**F3. Hausdorff distance: the worst case, "the greatest of all the distances from a point in one set to
the closest point in the other set".**
- **Evidence:** "Informally, two sets are close in the Hausdorff distance if every point of either set is
  close to some point of the other set ... In other words, it is the greatest of all the distances from a
  point in one set to the closest point in the other set."
- **Source:** https://en.wikipedia.org/wiki/Hausdorff_distance (opened 16:56; copy
  `work/pages/en.wikipedia.org/wikipedia-hausdorff-distance.txt`).
- **Label:** SOURCE (an encyclopedia, not an original paper). JUDGEMENT: for frames the Hausdorff (or a
  high percentile) matters because one missing temple tip is a visible failure even when the mean is small.

**F4. Silhouette IoU: used by the 2024 eyeglasses paper as "projection error ... determined by the IoU
(Intersection over Union) ... between the projection of the reconstructed model and its input image"
(C3: average 0.9275 on synthetic frames).**
- **Source:** as C1. **Label:** SOURCE.

**F5. Image metrics PSNR, SSIM, LPIPS. SSIM "is a method for measuring the similarity between two images
... can be viewed as a quality measure of one of the images being compared, provided the other image is
regarded as of perfect quality" (Wang, Bovik, Sheikh, Simoncelli 2004). LPIPS (Zhang et al., CVPR 2018)
says "the most widely used perceptual metrics today, such as PSNR and SSIM, are simple, shallow functions,
and fail to account for many nuances of human perception" and "deep features outperform all previous
metrics by large margins on our dataset". LPIPS code licence: BSD-style (B14).**
- **Source:** https://www.cns.nyu.edu/~lcv/ssim/ (opened 16:56; copy `work/pages/www.cns.nyu.edu/nyu-ssim-page.txt`);
  https://arxiv.org/abs/1801.03924 (opened 16:56; copy `work/pages/arxiv.org/arxiv-1801.03924-lpips.txt`).
  PSNR definition page: Wikipedia answered HTTP 429 (too many requests), copy
  `work/pages/en.wikipedia.org/wikipedia-psnr.txt`; not retried.
- **Label:** SOURCE. JUDGEMENT: these compare renders to photos (look), not geometry; they do not prove
  size or shape.

## Part E (continued). What the big eyewear digitizers say, and a patent that names the problem

**E7. ZEISS (frame scanner for ZEISS Virtual Try-on, interview 7 April 2022): "Frames are not suitable
for a simple scan because the material is either partially transparent or highly reflective"; uniform
lighting was "the greatest challenge"; frames must be measured "true to scale" for virtual centration;
5,500 frames converted by January 2022; method details are "a trade secret".**
- **Evidence:** the quoted lines, plus: "cameras with ZEISS lenses are used in the process. We perform a
  variety of measurements on the frames using these cameras and other hardware. The results ... are then
  automatically transferred to a largely photorealistic 3D model using specially developed software."
  Started "in 2017 with a ZEISS venture"; "Two more scanner prototypes were created".
- **Source:** https://www.zeiss.com/vision-care/en/newsroom/news-overview/2022/interview-zeiss-frame-scanning.html
  (opened 17:04; copy `work/pages/www.zeiss.com/zeiss-frame-scanning-interview.txt`).
- **Label:** COMPANY CLAIM. No mm accuracy given.

**E8. A Carl Zeiss Vision patent (US12033280B2, "Method and apparatus for generating a 3D reconstruction
of an object") states in its background that ordinary photogrammetry scanners do not suit spectacle
frames, that structured-light scanning needs a sprayed coating, and it describes using both reflected-light
images and images with light "guided in the object imaging beam path" (back-lit, silhouette-like images)
with a voxel ("tomographic") reconstruction, "in particular, to specify an accurate 3D reconstruction for
thin objects". It also cites an earlier patent (US 9,357,204 B2) that reconstructs spectacles on a
rotating plate from silhouettes seen by several cameras.**
- **Evidence:** "Commercially available 3D scanners, which provide a 3D reconstruction for an object by
  means of photogrammetry, are not suitable for the three-dimensional measurement of spectacles and
  spectacle frames since they have very thin and partly reflective structures. In order to be able to
  measure spectacles and spectacle lenses by means of a structured light projection, these parts must
  generally be provided with a surface coating, which is applied by means of a spray, for example. The
  accurate measurement of objects by laser line scanning requires the provision of high-power laser
  radiation and high-resolution cameras"; "U.S. Pat. No. 9,357,204 B2 discloses the creation of the 3D
  reconstruction of a pair of spectacles by virtue of the pair of spectacles being disposed on a rotating
  rotary plate and being moved therewith in front of a plurality of image capturing devices ... each
  showing a silhouette of the pair of spectacles."; "It is advantageous if a tomographic reconstruction of
  the object is ascertained ... In this way, it is possible, in particular, to specify an accurate 3D
  reconstruction for thin objects."; assignee "Carl Zeiss Vision International GmbH".
- **Source:** https://patents.google.com/patent/US12033280B2/en (opened 17:04; copy
  `work/pages/patents.google.com/google-patents-US12033280B2.txt`).
- **Label:** SOURCE (a patent's own background text; a patent is a claim of invention, not a test result).
  JUDGEMENT: (1) two independent makers (ZEISS, the 2024 paper) say plain photogrammetry fails on frames;
  (2) back-lit silhouettes plus voxel carving is what at least one big maker patented for thin frames, so
  a silhouette route is technically sound but may touch patents; the owner put patent review outside R&D
  (memory note `rnd-stage-no-device-tests.md`), so this is only flagged, not checked. Who owns US
  9,357,204 B2: NOT CHECKED.

## Part B (continued). Licences of plain CPU building blocks (for a silhouette or measuring route)

**B16. OpenCV 4.5.0 and later: Apache 2 licence (3-clause BSD for 4.4.0 and earlier). Open3D: MIT.
trimesh: MIT. scikit-image: BSD-3-Clause (some files carry other notices). All four allow company use with
notices kept (JUDGEMENT from the licence names).**
- **Evidence:** "OpenCV 4.5.0 and higher versions are licensed under the Apache 2 License."; "OpenCV 4.4.0
  and lower versions ... are licensed under the 3-clause BSD license."; Open3D LICENSE: "The MIT License
  (MIT) Open3D: www.open3d.org Copyright (c) 2018-2026"; trimesh LICENSE.md: "The MIT License (MIT)
  Copyright (c) 2023 Michael Dawson-Haggerty"; scikit-image LICENSE.txt: "Files: * Copyright: 2009-2022 the
  scikit-image team License: BSD-3-Clause", followed by per-file entries for some files.
- **Source:** https://opencv.org/license/ (17:08; copy `work/pages/opencv.org/opencv-license.txt`);
  https://raw.githubusercontent.com/isl-org/Open3D/HEAD/LICENSE (17:09; copy `.../lic-open3d.txt`);
  https://raw.githubusercontent.com/mikedh/trimesh/HEAD/LICENSE.md (17:09; copy `.../lic-trimesh.txt`);
  https://raw.githubusercontent.com/scikit-image/scikit-image/HEAD/LICENSE.txt (17:10; copy
  `.../lic-scikit-image.txt`).
- **Label:** SOURCE. What each can do (camera calibration with marker boards, Chamfer and F-score,
  glTF export, marching cubes) was NOT read on their pages today; CLAUDE.md says opencv and scikit-image
  are already installed on this PC; Open3D and trimesh: not checked (rule 23 is r21's to do).

## Short summary for r21 (JUDGEMENT, built only on the blocks above)

1. Download choice. TripoSR is the only image-to-3D model read here that is at the same time MIT
   (company use yes), documented to fall back to CPU, ungated (no login) and small (one 1.68 GB file).
   Its costs: torchmcubes must be compiled (C++20 compiler, CMake) or swapped for a Python marching
   cubes; old pins (Pillow 10.1.0 has no Python 3.13 wheel); 64 x 64 triplanes, which its own successor
   paper says cause artifacts, and which look coarse for 2 to 5 mm rims (A4, A5, A11, A11b).
2. SF3D is better on the general benchmark and outputs GLB with UV texture and metal/roughness, and runs
   on CPU, but it is 4.0 GB, gated (login), Windows "experimental", needs two compiled packages, and is
   free for company use only under US $1M revenue with registration (A8 to A10). SPAR3D: same licence,
   7.3 GB, CPU "really slow" (B1).
3. Not usable on this laptop or for a company: TRELLIS and TRELLIS.2 (NVIDIA GPU 16 or 24 GB required;
   nvdiffrast research-only), Hunyuan3D-2 (no CPU path documented; licence excludes EU/UK/South Korea and
   needs Tencent's permission above 1 million monthly users), Zero123++ weights (CC-BY-NC), InstantMesh
   (unclear, built on a customised Zero123++), original 3D Gaussian Splatting and 2DGS code (research only).
4. No source gives image-to-3D accuracy in millimetres; all those numbers are unit-less after alignment
   (A7, A11b, F2). Real size has to come from the capture (a marker board, as MEGANE did, C5) or from
   known frame measurements.
5. For thin, shiny, partly transparent frames, two makers and one paper say plain photogrammetry fails
   (C4, E7, E8). What worked in published or patented work: many photos plus a marker board plus a neural
   surface (MEGANE, 8 GPU hours, C5); a template fitted to a front photo (C2, minutes on a GPU, accuracy
   only on synthetic data, C3); back-lit silhouettes plus voxel carving (ZEISS patent, E8); curve-based
   methods for wire parts (D1, D2). Of these, only silhouette carving is plainly CPU work (E6).
6. Accuracy checks to use: F-score at thresholds in mm (F1), Chamfer accuracy and completeness in mm
   (F2), Hausdorff or a high percentile for worst-case gaps (F3), silhouette IoU against photos (F4);
   PSNR/SSIM/LPIPS only for look, not shape (F5).

## Not found / not read, and why

- TripoSR, SF3D, SPAR3D time and RAM on a CPU: no measured number on any page I opened (only "really
  slow" for SPAR3D and a blog guess of about 30 s for TripoSR, not opened).
- Any image-to-3D model's accuracy in millimetres, or on thin structures: not found by me.
- A real-frame accuracy in mm for a full 3D frame model: not found by me (the only mm figures are for the
  2D lens contour, C6). The 2024 template paper measured synthetic frames only.
- An openly licensed, measured 3D eyeglasses dataset: not found by me. MEGANE's 43 frames: release not
  checked. Zhang et al. 2024's 54 synthetic frames: no data link in the paper text.
- Wang, Wang, Xu ECCV 2020 accuracy: the page refused fetch_page ("SSL: CERTIFICATE_VERIFY_FAILED");
  WebFetch gave only a summary; the PDF was not read.
- RealityScan hardware requirements page: refused (WebFetch "SSL ... WRONG_VERSION_NUMBER"; fetch_page
  URLError). Only a search summary was seen.
- Wikipedia PSNR and SSIM pages: HTTP 429 (too many requests); not retried. SSIM taken from its authors'
  page instead; PSNR definition not quoted.
- Meshroom requirements page: the URL I tried gave 404; the FAQ page was used instead.
- LGM README (404 at the path tried), Shap-E LICENSE file, rembg model, OpenMVS CPU behaviour, CPU
  support of Shap-E, CRM, LGM, NeuS, nerfstudio, gsplat: not read (time).
- Fittingbox StudioBox camera count and accuracy; which frames are "not suitable" for its photo route:
  not published on the pages I read.
- Owner of patent US 9,357,204 B2 and any patent check: not done (patent review is outside this R&D stage).
- Original papers not opened: Knapitsch et al. 2017 (the benchmark's own tutorial page was used),
  Laurentini 1994 (his group's page was used), Maninchedda et al. CVPR 2017, Slender3D (AAAI), NEAT,
  SketchSplat (seen only as search results).
- Topic 2 "thin-structure NeRF/Gaussian splatting" with real frames: no paper on eyeglass frames found by
  me beyond C1 to C6.

Scratch files: `work/frame3d-tmp/sum_hf_sizes.py` and `work/frame3d-tmp/fetch_arxiv_batch.ps1` were used
for this file and then deleted (rule 18).

Status: FINISHED 17:12
