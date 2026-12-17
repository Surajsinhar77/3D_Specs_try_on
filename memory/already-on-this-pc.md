---
name: already-on-this-pc
description: What is already installed or downloaded on this PC (drives C:, D:, E:) with its path, so that nothing is installed or downloaded twice; and the check to do before any download or install. Update after every check.
metadata:
  type: reference
---

The owner, 2026-12-10: "don't duplicate install and download before download and install
you need to check al the c,d,e drive is there any existing if ecceitng then use the path
directly and if it possible there log file save into insdie this dir only if not possible
then it okay no issue."

## The check, before any download or install

1. Look in this file.
2. Search C:, D: and E: for the thing by its names (a program, a Python package, a model
   file). A search of all three drives can take more than 3 minutes: then it runs in the
   visible terminal (`CLAUDE.md`, rule 17). Its output is saved in `logs/`.
3. Found: use it from where it is. Do not copy it and do not fetch it again. Add its path
   to this file.
4. Not found: say "not found on C:, D:, E: by a search for <the names>". Then download or
   install into this folder, with the log in `logs/` where the tool allows, and add it here.
5. A download that came back empty, refused or wrong: delete it and add it to the last
   table here, with what to use instead.

A thing used from outside this folder stays outside it. So this folder alone is then not
complete on another PC: the first table below is the list of what would be missing.

## Programs found by name on 2026-12-10, 22:55 to 22:57

"Found by name" means the command answers in the shell. A second copy somewhere else on
the disk is not ruled out.

| Program | Path | Version |
|---|---|---|
| Python | `C:\Python313\python.exe` | 3.13.7 |
| pip | `C:\Python313\Scripts\pip.exe` | not read |
| Python launcher | `C:\WINDOWS\py.exe` | not read |
| Node | `C:\Program Files\nodejs\node.exe` | 22.19.0 |
| npm | `C:\Program Files\nodejs\npm.ps1` | not read |
| Git | `C:\Program Files\Git\cmd\git.exe` | 2.51.0.windows.1 |
| CMake | `C:\Program Files\CMake\bin\cmake.exe` | not read |
| curl | `C:\WINDOWS\system32\curl.exe` | not read |
| Chrome | `C:\Program Files\Google\Chrome\Application\chrome.exe` | not read |
| VS Code | `D:\Microsoft VS Code\bin\code.cmd` | not read |
| ffmpeg | `C:\Users\Lenovo\Documents\windows-retail-app\builds\x64\release\src\ffmpeg.exe` | not read. It sits in another project's build output and may go when that project is rebuilt |

Not found by name: conda, uv, ollama, es (the "Everything" file search).

## Python packages in `C:\Python313` on 2026-12-10 (117 packages in all, by `pip list`)

| Package | Version |
|---|---|
| numpy | 2.2.6 |
| pillow | 12.3.0 |
| opencv-python | 4.12.0.88 |
| opencv-contrib-python | 4.12.0.88 |
| torch | 2.11.0 |
| torchvision | 0.26.0 |
| onnx | 1.21.0 |
| onnxruntime | 1.26.0 |
| ultralytics | 8.4.41 |
| insightface | 1.0.1 |
| scikit-image | 0.26.0 |
| scipy | 1.17.1 |
| matplotlib | 3.10.8 |
| huggingface_hub | 1.17.0 |
| requests | 2.32.5 |

Looked for in that list and not there: mediapipe, dlib, trimesh, pyrender, open3d,
moderngl, pygltflib, transformers, diffusers, timm, flask, fastapi, uvicorn, playwright,
selenium. Other Python installs on the PC were not checked.

## Model files found on 2026-12-10

Only these folders were looked into, 4 levels deep, for files over 1 MB.

| File | Size |
|---|---|
| `E:\hare krishna\stratup\tangoeye improvment\models\segformer-b2-ade\model.onnx` | 105.3 MB |
| `E:\hare krishna\stratup\tangoeye improvment\models\yoloe-11\yoloe-11l-seg-pf.pt` | 70.8 MB |
| `C:\Users\Lenovo\.cache\torch\checkpoints\osnet_x1_0_imagenet.pth` | 10.4 MB |
| `C:\Users\Lenovo\.cache\torch\checkpoints\osnet_x0_25_imagenet.pth` | 2.8 MB |
| `D:\personal project\NEXA-4\nexa4d\machine-learning\toolchain\models\qwen3-vl-8b-instruct\Qwen3VL-8B-Instruct-Q4_K_M.gguf` | 4,794.9 MB |
| `D:\personal project\NEXA-4\nexa4d\machine-learning\toolchain\models\qwen3-vl-8b-instruct\mmproj-Qwen3VL-8B-Instruct-F16.gguf` | 1,105.3 MB |
| `D:\personal project\NEXA-4\nexa4d\machine-learning\toolchain\models\qwen2.5-7b-instruct-q4_k_m.gguf` | 4,466.1 MB |
| `D:\personal project\NEXA-4\nexa4d\machine-learning\toolchain\models\qwen2.5-3b-instruct-q4_k_m.gguf` | 2,007.4 MB |
| `D:\personal project\NEXA-4\nexa4d\machine-learning\toolchain\models\bge-base-en-v1.5\bge-base-en-v1.5-f16.gguf` | 208.7 MB |

The program that runs the `.gguf` models (llama.cpp, with `llama-server`) is in
`D:\personal project\NEXA-4\nexa4d\machine-learning\toolchain\llama.cpp`.

Looked at and empty or absent:
- `C:\Users\Lenovo\AppData\Roaming\Ultralytics`: exists, no file over 1 MB.
- `C:\Users\Lenovo\AppData\Local\pip\cache`: exists, 0 files.
- `C:\Users\Lenovo\.cache\huggingface`, `C:\Users\Lenovo\.cache\ultralytics`,
  `C:\Users\Lenovo\.insightface`, `C:\Users\Lenovo\.ollama`: do not exist.

Not done: a search of the whole of C:, D: and E: for model files. No model for face
tracking or for try-on was looked for yet, because nothing has been chosen to build.

## Free space on the evening of 2026-12-10

| Drive | Free |
|---|---|
| C: | 6.4 GB |
| D: | 11.4 GB |
| E: | 20.7 GB |

## Found or added by the test setup (2026-12-11, about 00:30)

From `scripts/rig/README.md` and its search log `logs/find-existing-20261210-234616.txt`.
That search covered all of D: and E:, but on C: only `C:\Users`, `C:\Program Files`,
`C:\Program Files (x86)` and `C:\Python313` (checker, 2026-12-11).

- three.js r160 is already on the PC at `D:\personal project\NEXA-3\web\gl\`. The test
  setup uses it from there, read only (rule 23), and changes nothing on D: (rule 24).
- ffmpeg 7.0.2 is used from `C:\Users\Lenovo\Documents\windows-retail-app\builds\x64\release\src\ffmpeg.exe`.
- Downloaded: the Lee Perry-Smith head scan from the official three.js repository, CC BY
  3.0 Unported (Infinite Realities / triplegangers.com); licence copy beside it in
  `work/downloads/leeperrysmith/`. Every download is recorded in `work/downloads/RECORD.md`.
- Port 8765 on this PC is taken by `watchdog-agent.exe`; the test setup's local server
  uses port 8791.
- numpy and opencv do not load when Python runs with `-I` here (tested); scripts that need
  them run without `-I`.
- `results/rig/` holds about 2 GB: four 35-second head videos as `.y4m` files of 484 MB
  each, which Chrome's fake camera needs.

## Lens Studio 5.25.2 (agent r7, 2026-12-11; to be uninstalled when the Snap test ends)

Searched first: the lead (about 02:20, program folders, AppData, D:\ and E:\ two levels)
and r7 (02:52, the usual install folders): not on the PC. Then:

- Installer: `work/downloads/lensstudio/Lens_Studio_5.25.2_win_setup.exe`, 788,856,176
  bytes (record in `work/downloads/RECORD.md`).
- Installed 02:59 into `E:\hare krishna\stratup\try-ON\work\tools\LensStudio\`
  (1,825,199,808 bytes). The installer demanded administrator rights; the owner allowed it.
- Left on C: by the install (removed by its uninstaller `work\tools\LensStudio\unins000.exe`;
  do not delete by hand): `C:\ProgramData\Microsoft\Windows\Start Menu\Programs\Snap Inc\`
  (2 shortcuts, 2,311 bytes); registry `HKLM\Software\Microsoft\Windows\CurrentVersion\Uninstall\{B954B84D-3FAE-41AD-820F-4BDAC71A17FB}_is1`
  and `HKCR\LensStudio`.
- Written on C: by its first run (03:01; measured 03:04): `C:\Users\Lenovo\AppData\Local\Snap\`
  (17 files, 2,512,031 bytes) and `C:\Users\Lenovo\AppData\Roaming\Snap\` (28 files,
  1,377,180 bytes). An uninstaller usually leaves such folders; check after uninstalling.
- On this network Lens Studio cannot reach Snap's asset library (TLS handshake fails), so
  its sample projects do not load.
- **Removed 2026-12-11, 03:37 to 03:41.** Uninstalled with its own uninstaller (the owner
  allowed Windows' prompt); checked 03:39: install folder gone, Start-menu folder gone, both
  registry keys gone. r7 then deleted the installer (`work/downloads/lensstudio/`), its
  temp folders in `work/`, and the two folders its run made on C:
  (`AppData\Local\Snap`, `AppData\Roaming\Snap`, created 03:01). **Still on C:**
  `C:\Users\Lenovo\AppData\Local\Temp\is-T8XE98PASE-uninstall.tmp` (the uninstaller's own
  copy, 5,016,656 bytes, owned by the administrator process: "Access denied" to r7; Inno
  Setup normally deletes it itself or at the next restart). Lens Studio is NOT on the PC
  now: a new test would download it again (788,856,176 bytes, about 80 s here).

## Hand model (agent r15, 2026-12-11, 11:49 to 11:52)

- Searched first: every 3D model file (.glb .gltf .fbx .vrm .blend .dae .usdz) on E:, D: and
  all of C: except the Windows folder, by `scripts/rig/find-3d-models.ps1` (216,570 folders, 158
  s; log `logs/find-3d-models-20261211-114917.txt`): 118 model files, no hand.
- Downloaded: WebXR Input Profiles "generic-hand" `right.glb` (MIT, Copyright (c) 2019 Amazon)
  into `work/downloads/webxr-generic-hand/`, with `LICENSE.md`; recorded in
  `work/downloads/RECORD.md`. Served to the rig pages under `/hand/` by `scripts/rig/server.js`.
- Two hand videos made from it: `results/rig/videos/head-v2-hand-front/` and
  `head-v2-hand-turn/` (484 MB `.y4m` each).

## MediaPipe for the browser (agent r17, 2026-12-11, 12:23 to 12:30)

- Searched first: every file or folder on E:, D: and all of C: except the Windows folder whose
  name holds face_landmarker, hand_landmarker, tasks-vision, tasks_vision, vision_wasm,
  vision_bundle or mediapipe (`scripts/proto/find-mediapipe.ps1`, 217,356 folders, 307 s; log
  `logs/find-mediapipe-20261211-122329.txt`).
- Found and used read only: `D:\personal project\NEXA\assets\models\hand_landmarker.task`
  (7,819,105 bytes), served by `scripts/proto/serve.js`. Also on D:: NEXA's Python package
  mediapipe 0.10.35 in `D:\personal project\NEXA\.venv\` (Python only, no browser files).
- Downloaded (recorded in `work/downloads/RECORD.md`): `@mediapipe/tasks-vision` 1.3.0 browser
  files (Apache-2.0) into `work/downloads/mediapipe-tasks-vision-1.3.0/`; Google's
  `face_landmarker.task` (3,758,596 bytes, Apache 2.0) into `work/downloads/face-landmarker/`.
- Four new rig videos of 484 MB each: `results/rig/videos/head-v3-pinch/`, `head-v3-pinch-turn/`,
  `head-v3-pinch-turn-r/`, `head-v3-touch/`.

## Rig videos made by agent r18 (2026-12-11, 14:44 to 15:23; nothing downloaded or installed)

- Six more rig videos of 484 MB each, made with the rig's renderer and the WebXR hand already
  here: `results/rig/videos/head-v4-pinch-turn20/`, `head-v4-pinch-turn-r20/`, `head-v4-pinch-p2/`,
  `head-v4-touch/`, `head-v5-pinch-turn10z/`, `head-v5-pinch-turn-r12z/`. Brotli for Python was
  looked for (import) and is not installed; it was not installed.

## Downloads that failed, and what to use instead

For web pages, see `docs/research/skipped-and-why.md` (sites that refused or failed).
Nothing has been installed for this project.

## Agent r21, frame to 3D (2026-12-12, 17:13 to the end of its run)

- Searched first: `scripts/frame3d/find-existing-frame3d.ps1` (C:\Users, C:\Program Files (x86 too),
  C:\Python313, C:\ProgramData, all of D:\ and E:\; 1,420,598 items, 17:13:52 to 17:16:37; log
  `logs/find-frame3d-20261212-171352.txt`) for TripoSR, model.ckpt, omegaconf, einops, transformers,
  trimesh, open3d, pygltflib, torchmcubes, PyMCubes, rembg, pycolmap, COLMAP, SunglassesKhronos, DINO,
  lpips, xatlas, pymeshlab. Found only: transformers 5.14.1 (with torch 2.13 cpu, safetensors 0.8.0,
  tokenizers 0.22.2) in `E:\personal_project_2.o\baby_ai\.venv` (Python 3.13.7): used from there, read
  only, by `scripts/frame3d/m4_triposr.py`; xatlas only inside Unreal Engine sources (not used).
- Downloaded (details and hashes in `work/downloads/RECORD.md`): Khronos SunglassesKhronos (CC BY 4.0)
  in `work/downloads/sunglasses-khronos/`; TripoSR weights (MIT, 1,677,246,742 bytes) in `models/triposr/`
  (see the clean-up note at the end of the r21 research file for whether it was kept); TripoSR code (MIT)
  in `work/downloads/triposr-code/`; DINO config.json (454 bytes, fetched by TripoSR at run time) in
  `work/hf-cache/`.
- Installed: omegaconf 2.3.0, einops 0.7.0, antlr4-python3-runtime 4.9.3 with `pip --target` into
  `work/pylib/` (2,037,758 bytes); pip cache deleted 19:03.
- Copied (read only source, MIT): three.js r160 `three.module.min.js`, `GLTFLoader.js` and
  `BufferGeometryUtils.js` from `D:\personal project\NEXA-3\web\gl\` into `scripts/frame3d/web/`.
- Found by r21: Python's `psutil` 7.2.2 is installed in C:\Python313.
- Correction (r21, 2026-12-12 19:18): the line "Nothing has been installed for this project" in the section "Downloads that failed" above was true when written; since 18:05 r21 has installed omegaconf, einops and antlr4-python3-runtime into `work/pylib/` (see this section). That older line is left as it was written.
- r21 clean-up 2026-12-12 21:23: TripoSR weights `models/triposr/model.ckpt` (1,677,246,742 bytes) DELETED; re-download from https://huggingface.co/stabilityai/TripoSR/resolve/main/model.ckpt (MIT). Also deleted: `work/downloads/triposr-code/`, `work/pylib/` (omegaconf, einops, antlr4), `work/hf-cache/`. So TripoSR is NOT on this PC now. Kept: `work/downloads/sunglasses-khronos/` (CC BY 4.0).
- Found 2026-12-17 (part 9 small details): Tesseract OCR v5.5.0.20241111 at `C:\Program Files\Tesseract-OCR\tesseract.exe` (languages: eng, osd), and Python `pytesseract` 0.3.13 in C:\Python313. Use from there; do not install another OCR.
