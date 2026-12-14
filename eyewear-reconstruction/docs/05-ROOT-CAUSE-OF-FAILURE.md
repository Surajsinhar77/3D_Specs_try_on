# 05. Root cause of the failure of items 10 and 11: Claude's wrong thinking and assumptions

Written 2026-12-14 (clock read 06:43:49), at the owner's word: "this is the top most important finding
from our failure, claude thinking and assumption". Source of every number:
`research/10-shop-build.md` (13 test specs) and `research/11-temple-warning.md` (10 fresh specs).
Also recorded as mistakes 36 and 37 in `try-ON/memory/mistakes-made-in-the-first-discussion.md`.

Words used here: "spec" = one pair of glasses (one frame). Never a photo.

## 1. The root cause

Claude expected millimetres to come FROM the photo. A photo gives shape, never millimetres
(owner: "from a mango tree an apple will never come"). Claude took ONE seller number per spec,
measured everything else in photo pixels, and scaled pixels to mm with that one number. When that
number was wrong, every size built on it was wrong. This is the thinking that must change, not only
the method.

Correct thinking (owner's): sizes come from DATA (every listed measurement gathered to the maximum).
Photos give only shape and proportions, with no units. A missing measurement gets our own labelled
assumption, and a new spec model is built close to the real spec.

## 2. The wrong assumptions Claude made

1. Millimetres can come from photos. Wrong: the root cause.
2. The final ±0.5 mm limit is the target of every experiment. Wrong: the owner asked for less error.
3. The exact camera position and lens are needed. Wrong: that changes the problem instead of solving it.
4. A ruler or pattern board will be in the photo. Wrong: "in an exam you are not given the solution".
5. The seller numbers are all true. Wrong: on 4 of 19 specs the front width is impossible next to
   lens width + bridge + lens width. Claude found this only AFTER the run.
6. 3 or 4 photos without a top view are enough for depth and curve. Wrong.
7. The 3D model is the output. Wrong: the output is the list of numbers and labels per spec; 3D is
   drawn from it.

## 3. The process mistakes

1. Ran agents without first looking at each spec's photos and data and telling the owner what was
   missing or contradictory.
2. Checked the seller numbers after the build, not before, then ran item 11 on the same data.
3. Explained in words the owner did not ask for and did not understand.
4. Said "I dropped the idea" instead of saying which thinking was wrong.

## 4. The output we want (list per spec, before any 3D)

1. Lens: width, height, shape outline.
2. Bridge: width, height, shape.
3. Front: total width, rim thickness (top, bottom, sides), depth, curve (wrap), tilt.
4. Nose pads: present or not, position, size.
5. Hinge: position, size.
6. Temple (arm): total length, length before the bend, bend angle, thickness, width, opening.
7. Look: material, colour, see-through or not, matte or shiny.
8. For every value: where it came from (seller / photo shape / own assumption) and how sure.

## 5. Result of each point in items 10 and 11

Way F = the one seller number used was the front width. Way C = the one seller number used was
lens width + bridge.

1. Lens width: FAIL. Way F about 4 mm too small (median 3.95). Why: the seller's front width does
   not fit their own lens and bridge numbers. Way C used it as input, so not tested.
2. Lens height: SUCCESS. Way C within 1 mm on 10 of 13 (item 11: 6 of 10). Why: the seller's lens
   width + bridge and lens height agree with each other in the photo.
3. Lens shape: NOT PROVEN. Looked right on the photo overlays (all 13), never measured.
4. Bridge width: FAIL. Way F within 1 mm on 6 of 13. Same reason as lens width.
5. Bridge height and shape: NOT DONE. Outline only.
6. Front width: FAIL. Way C about 10 mm too big (median 10.11). Why: the seller numbers conflict.
7. Rim thickness: NOT CHECKED. Nothing to compare with.
8. Depth, curve, tilt: FAIL. Guessed (5 mm, flat, none). Why: no top view.
9. Nose pads: FAIL. Placed by rule. Why: not visible in the photos.
10. Hinge: FAIL. Placed by rule (6 mm behind the front). Why: hidden in the photos.
11. Arm length: FAIL. Median 6 mm (way F) and 9 mm (way C) off; item 11's angle fix worse (7 to
    11 mm). Zenni 0 of 5 measured. Why: the arm points away from the camera in the side photo, and
    the scale was carried over from the front photo, already wrong.
12. Arm bend, thickness, opening: FAIL. Guessed (3 mm, straight back).
13. Colour and material: NOT CHECKED. Colour = the photo's average colour.
14. Warning (how sure): FAIL. Photos alone caught 40% of wrong values; with the seller cross-check
    it flagged everything, correct values too.
15. 3D file: SUCCESS. Opens in three.js, 1.7 to 2.5 MB, named parts.

Total: 2 success, 3 not checked or not done, 10 fail.

## 6. Rules from now on

1. Before picking a method, ask: can this input give this output at all? If not, the method is
   wrong from the root.
2. Before any run: look at the data per spec, list what is found, missing and contradictory, and
   show it to the owner. The owner has no more data (2026-12-14): do not ask him for data again.
3. Data checks come before processing, never after.
4. Target = less error, step by step, not the final limit, unless the owner says so.
5. Never assume extra things in the input (ruler, board, known camera) to make the problem easy.
6. Sizes from data; photos for shape only; missing values = labelled own assumption.
7. Simple words; answer only what the owner asked.
