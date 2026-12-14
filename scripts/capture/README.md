# Frame capture tool

Made 2026-12-12 at the owner's request: photograph his own real glasses with the laptop camera,
live camera on the left and the saved photos on the right, everything saved inside this project.
It gives the input for the real-frame test (docs/11 D10, step 1).

Start: `powershell -NoProfile -ExecutionPolicy Bypass -File "E:\hare krishna\stratup\try-ON\scripts\capture\start-capture.ps1"`
(opens the server in its own window and the page in Chrome; allow the camera when Chrome asks).

Files:
- `server.js`: local server (Node standard library only, 127.0.0.1:8795). It writes ONLY into
  `results/frame-capture/<date-time>/` and refuses any other path. Log: `logs/capture-server.log`.
- `web/index.html`: the page. Steps: background only, front, left side, right side, from above,
  back, all the way round (auto photo every 2 s), the numbers inside the arm, optional ruler.
  Keys: Space = photo, A = auto on/off, Backspace = retake last (moved to `discarded/`), N = next step.
- `start-capture.ps1`: starts both.

- `contact_sheet.py SESSION_DIR [COLUMNS] [THUMB_WIDTH] [NUMBERS]`: one overview picture of a
  session's photos (or of chosen numbers, larger), to look at every photo.
- `sort_photos.py`: copies every photo of the 2026-12-12/13 sessions into
  `results/frame-capture/sorted/<view>/` by what it really shows (judged by the lead by eye; the step
  names in the file names were often wrong) and writes `sorted/index.csv`. Run 2026-12-13 00:29:
  138 of 138 photos placed.
- Hands-free mode (key H): the page says each step aloud, waits for Space / Enter / a click on the
  camera, counts down 5 s, takes the photos, then goes on to the next step.

Output per session `results/frame-capture/<YYYYMMDD-HHMMSS>/`: `NNN_<step>.jpg` (the camera's own
picture, not mirrored, JPEG quality 0.95) and `manifest.jsonl` (camera name, resolution and
settings, one line per photo, retakes). The photos can show the owner's face or room: they stay on
this machine and are not put into any report or appendix.
