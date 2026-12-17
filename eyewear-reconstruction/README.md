# Eyewear reconstruction: photos of a real frame into an accurate 3D model

A stand-alone project inside `try-ON`. Its output, a GLB/glTF file of one frame at real size, is the
input of the try-on project in the parent folder. Nothing else links the two projects.

Folder made on 2026-12-13 at 19:53:06, at the owner's word: "created inside this folder(try-ON) a seprate
new folder and put the all R&D work there so that systemtical good to trace and good system desing".

**Status (21:37:51):** the owner said "go"; all 9 research items are FINISHED and checked (checker 04: 340 claims,
310 confirmed, 24 partly right, 5 wrong, 1 unsupported; all corrections applied). Every item's recommendation
waits for the owner's word in `docs/03-DECISIONS.md`. Nothing is running.

## Read in this order

1. `docs/00-GOAL.md`: the owner's goal, word for word, and Claude's reading of it.
2. `docs/01-REVIEW-OF-OWNER-PLAN.md`: the owner's 8-point plan, checked: what was already done, and
   which of its sources hold.
3. `docs/02-RESEARCH-PLAN.md`: the rewritten plan to approve (items 1 to 9, order, stop rules, time
   boxes).
4. `research/earlier/`: the two earlier studies of this problem, r21 and r22.

## Layout: one place for each kind of thing

A folder is made when its first file goes in.

- `docs/`: numbered documents, one purpose each: goal, review, plan, `03-DECISIONS.md` (made with the
  first decision), and later the system design.
- `research/`: one file per research item, named by the plan's item number (for example
  `01-first-result.md`). `research/earlier/` holds r21 and r22.
- `scripts/`: research code, one folder per item (for example `scripts/05-routes/`). Each folder has a
  README giving its usage.
- `data/`: material from outside (datasets, 3D models), one folder each, with its licence file.
  `data/SOURCES.md` records one line per item: where it came from, the date and the licence.
- `models/`: model files, each with its licence and its re-download address.
- `results/`: what the runs produce, one folder per item. Never edited by hand; failed runs are kept.
- `logs/`: run logs, each with its start and end time.
- `work/`: scratch space, deleted when its item ends.
- Later, after the design: `app/`, the product code, split by the stages of the pipeline (for example
  capture, calibration, segmentation, reconstruction, materials, export, validation). Each stage is
  a replaceable part with a written input and output.

## Earlier work for this project, and where it is

- **Moved here on 2026-12-13, unchanged (the same SHA-256 before and after):**
  - `research/earlier/r21-frame-to-3d.md`
  - `research/earlier/r21-parts/desk-a.md`
  - `research/earlier/r21-parts/desk-b.md`
  - `research/earlier/r21-monitor-a-evidence.md`
  - `research/earlier/r21-monitor-b-rules.md`
  - `research/earlier/r22-real-frame-test.md`
  - `research/earlier/r22-monitor.md`
  - and the goal (from `try-ON/docs/12-...`).

  A short "Moved" note with the new path is left at each old path in `try-ON/docs/research/`, so the
  links in the checked report (docs/07), the checkers' records (docs/09) and docs/11 still lead here.
- **Left where they are, not moved:**
  - code: `try-ON/scripts/frame3d/` (r21), `try-ON/scripts/realframe/` (r22), `try-ON/scripts/capture/`
    (the photo-capture tool);
  - results: `try-ON/results/frame3d/` (378 MB), `try-ON/results/realframe/` (27 MB);
  - the owner's photos: `try-ON/results/frame-capture/` (69 MB).

  Why:
  - The scripts find their files from the `try-ON` folder (for example `PROJECT/results/frame3d`).
  - The capture tool writes into `results/frame-capture/`.
  - The checked report and the checkers' records cite these paths: each path is cited in 10 to 25
    files.

  Moving them would need code changes and new runs to prove nothing broke. New code and results of
  this project go only into this folder.
- **Saved page copies (the evidence for quotes):** `try-ON/work/pages/`, shared with the try-on
  research; not moved.
- **In the try-on report and decisions:** `try-ON/docs/07` sections 8f and 8g, Appendices Y and Z;
  `try-ON/docs/11` D10.

## Rules for work here

All rules in `try-ON/CLAUDE.md` and `try-ON/memory/` apply. The ones that matter most for this
project:

- Open source first. Use only free material whose licence allows company use, needs no login, and runs
  on this laptop's processor. Buy nothing.
- No research item waits for the owner's photos or measurements.
- A result on computer-made pictures is never proof for a real frame or a real camera. Say so in the
  same sentence.
- Write the pass limits before a run. Fix the test set. Keep all photos of one physical frame in one
  group. Never tune on the test set.
- Label every statement: MEASURED, SOURCE, COMPANY CLAIM, JUDGEMENT or NOT TRIED. Read the clock in
  the same step as writing any time.
- No tables in documents: plain blocks.


**Read first (2026-12-14):** `docs/05-ROOT-CAUSE-OF-FAILURE.md`: why items 10 and 11 failed (Claude expected mm from photos), the wrong assumptions, each point's success or fail, and the rules from now on.

**Lens research (2026-12-14):** `research/12-lens.md`: lens input, expected output, judging and steps; updated as tests run. Plan only until the owner's word.

**Gold reference (2026-12-14):** `research/12-lens.md` section 9 (formulas and learnings). Read it before R&D on any new component or new data set.

**Scale lessons (2026-12-15):** `docs/06-SCALE-LESSONS.md`: rules for 3M+ specs and the lens/front mistakes with evidence. Read before every new component.

**Test suite (2026-12-15):** `tests/run_all.py`: all tests of all parts must pass before any change is accepted. See `tests/README.md`.

**Parts done (2026-12-15):** lens `research/12-lens.md` (results/12-lens/lens-29.json); front `research/13-front.md` (results/13-front/front-29.json); hinge `research/14-hinge.md`, read its section 0 first (results/14-hinge/hinge-29.json; accepted as PROVISIONAL, not measured). Part order: `docs/06-SCALE-LESSONS.md` section E.
