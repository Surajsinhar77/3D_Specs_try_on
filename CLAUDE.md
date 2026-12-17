# Try-ON: a live 3D spectacles try-on product, better than Fittingbox

Claude loads this file automatically when it is opened in this folder. It holds the
context, the owner's rules and the current state. Everything about this project lives
inside this folder only, so that the folder can be moved to another PC.

Created 2026-12-10, 22:35, from a long chat held in another workspace. That chat is
written up in `docs/`. Nothing of the product has been built yet. R&D is NOT complete
(owner, 2026-12-11: "you are false saying R&D completed"). Done by 2026-12-11, 06:20: the
desk research (r1 to r4, checked in `docs/05`); the hands-on tests of every product
reachable from this PC (r5, r7) and the measurements (r6), all checked by checker v2 in
`docs/06`; results merged into `docs/03` ("Hands-on tests") and `docs/04` (section 4c,
measured targets). Still open: the list "Not answered yet" at the end of `docs/03`
(Snap's real eyewear template, phones and real low-end PCs, open eyes and hair, some
products not measured, sites blocked by this PC's network).

Memory index: @memory/MEMORY.md

## RESUME HERE (state on 2026-12-11 at 08:40, before the laptop was turned off at about 09:30)

The owner went to the office and continues from there. Done by 08:40, at his request ("one
dedicated .md ... for each sentence and fact there should be evidence"):

1. `docs/07-LIVE-3D-GLASSES-TRY-ON-RESEARCH-REPORT.md`: THE R&D report, complete (sections 0 to 13). Every statement is a
   row with its evidence, source and checked status. Section 7 (why frontier AI models have
   not replaced live try-on) is merged from `docs/research/r9-...` (rows F1.1 etc.).
2. `docs/08-REPORT-CHECK.md`: checker v3's verdicts: 0 wrong, 0 unsupported; all 69 corrections
   it asked for are in docs/07. Its list "Not yet checked at 08:38" is the open part (e.g.
   sections 3.3, 3.4, 3.7, 8.21, 8.43, some dates in section 7).
3. R&D is still NOT complete: see docs/07 section 12 and docs/03 "Not answered yet" (real
   phones and low-end PCs, Snap's real template, open eyes and hair, sellers never asked,
   willingness to pay unknown).

Added later on 2026-12-11 (10:20 to 11:45), at the owner's word: the report was renamed from
`docs/07-RD-REPORT.md` to `docs/07-LIVE-3D-GLASSES-TRY-ON-RESEARCH-REPORT.md` and got three new
sections: 13 (4D: what it is, which deep problems it can solve), 14 (his idea of taking the
glasses off and on with the hand: verdict "do part A, the hand handled correctly, in the core;
part B, the gesture, as research after the core works", with three small tests not yet run) and
15 (development challenges, ranked). Sources are section 16. Sections 13 to 15 were NOT checked
by a separate checker, except the quotes the lead checked (marked in their Checked lines).

On 2026-12-11 at 14:24 the owner said "don't look for the solution whatever till now that is
enough ... save into the .md ... full thing in details with evidence". So by 14:31: statements
13.15 to 13.21 and 14.13 to 14.15 were checked by checker v5 (round 2 of docs/09), and every
research file was added to the report in full as Appendices A to U (word for word, tables turned
into blocks, each labelled with how far it was checked; docs/01, docs/02, the frontier-AI file
and the checkers' records left out on purpose, as the appendix intro says). Prototype version 3
(r18) was still running; the owner was asked whether to stop it. No new solution work starts.
By 15:41: r18 finished (15:34); its results are statement 14.15b and Appendix V; the one-page
summary at the top of the report (S.1 to S.8, for investors) was checked by checker v6, and 14.15b
by checker v7 (rounds 3 and 4 of docs/09). The report is the file the owner sends to investors.
Nothing was running at 15:41.

Evening of 2026-12-11 to 2026-12-12 09:10: engineering open problems in `docs/10`; the owner's
"prepare the AI before the click" idea tested (r19, r20); Step 1 decisions in `docs/11`. On
2026-12-12 (09:00 to 09:10) the r19 and r20 results went into the report as section 8e (statements
8.56 to 8.63), in S.3 and S.4, and in full as Appendices W and X. The lead re-read the numbers in the
result files. Checker v8 checked section 8e (09:09 to 09:21; round 5 of `docs/09`: 90 claims, 0
wrong, 28 partly right, 1 unsupported). By 09:23 every correction was made in docs/07 (with
`scripts/report/apply_checker_v8.py`), docs/10 and docs/11. Nothing was running at 09:24. Next: the
owner's Step 1 questions, one at a time, each explained in detail in the chat. Question 1 (start-up)
answered at about 13:10: D7 in docs/11; the deep look at the 0.1 s page stop and the slow-network
test wait until all Step 1 questions are answered (owner: "later ... once i will answer all").
Question 2 (frame size) answered at about 14:56: D8 in docs/11 (the iris way while we develop here;
later a team mate's stand-alone size application, a separate project, is joined in). Question 3 (real
frames into 3D) was made its own deep R&D at about 16:20 by the owner: agent r21 runs it
(`docs/research/r21-frame-to-3d.md`, about 5 hours); he decides Q3 after its results; a checker
should check r21 when it finishes. Question 4 answered at about 17:34: D9 in docs/11 (version 1 is
finished only when it passes 10 targets, measured on the test head in Chrome on this laptop, the
look judged by the owner's eye). Question 5 (R5, what version 1 must NOT have yet) was asked in the
chat at about 17:40; the owner has not answered it yet. r21 FINISHED at 21:24: 0 of 35 judged runs passed every limit
(synthetic renders only); results reported in the chat; the lead fixed S.5 (web-budget count) at
about 21:25 and stopped r21's 10 leftover waiter shells (5 pairs at about 21:24, 5 more at 21:27).
Checker v9 started about 21:26 on r21 (round 6
appended to docs/09) FINISHED 21:55: 101 claims, 78 confirmed, 20 partly right, 2 wrong, 1
unsupported; its 24 corrections applied to r21 at 21:56 (`scripts/report/apply_checker_v9.py`); r21's
results are in docs/07 as section 8f (8.64 to 8.73), a bullet in S.3, a note in 10.12, and Appendix Y
(added 21:58). "Nothing running at 21:58" was WRONG (mistake 32): a leftover tail.exe from 2026-12-11
ran until the lead stopped it at 22:07; at 22:07 only the progress window (scripts/watch-progress.ps1)
runs, and no agent. Question 3 answered at about 22:46: D10 in docs/11 (real-frame test with the
owner's own glasses first; way 2 with 3 photos, full-rim only; hand-set materials; files under 3 MB;
AI photo-to-3D dropped; way 5 later). D9 amended at about 22:58 with the owner's word (the frame file
counts in the 5 MB; the frame's own size check within ±0.5 mm; the look as in D10; version 1 passes
only on both the test head and the owner's real camera). Question 5 answered at about 23:07: D11 (no
hand tracker in version 1; the 11 points left out are only POSTPONED, never removed; launch only after
version 1 AND all 11; `memory/nothing-deferred-is-dropped.md`). ALL Step 1 questions are answered
(D7 to D11). Next, as the owner set them, each started on his word: the deep look at the 0.1 s page stop, the
slow-network start-up test, and the real-frame test (needs the owner's photos of his own glasses).
At about 23:58 the owner asked for a capture tool for his own glasses (he rotates them 360 degrees in
front of the laptop camera); built in `scripts/capture/`, server running in its own window, page
opened in Chrome; his photos go to `results/frame-capture/`. Next after his photos: the lead looks at
every photo, then the real-frame test (r21's M1 code needs changes: it assumed exact studio cameras).
By 2026-12-13 00:29: 138 photos in 5 sessions, all looked at by the lead and sorted by real view into
`results/frame-capture/sorted/` (index.csv). Usable for the 3D build (session 20261213-001931, white
paper behind): background, 3 front, 2 back, 3 edge-on, 3 three-quarter, 2 rough side, 16 other angles.
Missing: the printed size numbers (photos unreadable; the owner must read and type them) and a clean
side view. His frame is a thin round metal frame (the hard type, D10 "later"). Also kept: 30 photos
wearing the glasses and 9 of his hand touching / taking off the real glasses (for later).
The printed size on his frame is worn off; size reference instead: his bank card (ISO ID-1 85.60 x
53.98 mm, assumed, not measured), session 20261213-003555, best photo 009 (sorted folder 14). All 159
photos sorted at 00:42. Owner said "go" at about 00:50 ("don't stuck, don't cheat, don't mislead,
don't waste my token, do systematic and robust way"). Started about 00:53: agent r22 (real-frame test,
`docs/research/r22-real-frame-test.md`, code `scripts/realframe/`, results `results/realframe/`) and
monitor M22 (`docs/research/r22-monitor.md`; hashes the owner's photos to prove they stay untouched).
After r22: agent r23 (the 0.1 s page-stop test and the slow-network test, one after the other, on the
idle laptop: timing tests must not share the CPU with r22), then a checker on r22 and r23. C: had only
0.96 GB free at 00:51 (agents gated at 0.5 GB).
r22 FINISHED 01:50: 3D copy of the owner's glasses built (0.24 MB, 9,544 triangles); held-out shape
check 0 of 28 fit (v1 and v2; v2 tool revised after seeing failures); front sizes agree with held-out
card #12 within its 95% uncertainty (lens width -1.02 mm, U95 2.07); arms assumed 140 mm; some inputs
set by eye. M22 FINISHED 01:51: 0 leaks, 88 numbers checked, 0 wrong, owner's 165 photos unchanged by
hash. r23 (page stop + slow network) and monitor M23 started about 01:52.
r23 FINISHED 03:30 (66 judged runs, all valid). Test 1: before the click, face-only in a worker (c1,
c2) had 0 long tasks in 12 of 12 runs, glasses 0.41 to 0.46 s after the click, but the worker's face
step was about 2 times slower in 4 of 12 runs; face-only on the page (b) still 1 stop of 74 to 86 ms;
NEW: 2 stops AFTER the click in every way (camera start about 0.1 s, first 3D drawing 0.13 to 0.23 s).
Test 2 (Chrome simulated Slow/Fast 4G, brotli, r22's frame drawn): 6.46 MB on the wire (20.3 MB
unpacked); Slow 4G ready only at 48 to 50 s; Fast 4G ready at about 10 s; under-5 MB and 15 s on
Slow 4G fail. Checker v10 on r22 + r23 (round 7 in docs/09) FINISHED 03:53: r22 25 items (20
confirmed, 5 partly right, 0 wrong), r23 41 items (28 confirmed, 13 partly right, 0 wrong); its 25
corrections applied at 03:54 (`scripts/report/apply_checker_v10.py`). r22 and r23 are in docs/07 as
sections 8g (8.74 to 8.77) and 8h (8.78 to 8.83), S.3 updated, Appendices Z and AA (03:55); results
noted under D7 and D10 in docs/11. At 03:55 no agent ran, but Claude wrongly left its own progress
window open (mistake 32 again; owner angry at 09:57); Claude closed it at 09:57:10, and the check
after found 0 processes with the project path in their command line. Next on the
owner's word: the high-level design (Step 2), starting with "where the AI runs" and the download size.

2026-12-13 evening (19:33:58): NEW GOAL from the owner: the frame-to-3D builder becomes a separate,
stand-alone application ("Automated 3D Eyewear Reconstruction"); its output (GLB/glTF at real size)
is the input of try-on. His words verbatim, Claude's reading, how it relates to D10/D11, and what
r21/r22 already show are in `docs/12-FRAME-TO-3D-STANDALONE-GOAL.md`. Success = lowest measured
shape and size error against the REAL frame, with a realistic look; nothing paid, no proprietary
platform; full-rim first, then thin metal, transparent, rimless, sports. He gives the research task
in his next message: no research or agent started for it yet. Its own folder: not decided; stays
inside try-ON until he says.
Later the same evening (19:53:06): the owner gave his 8-point research plan and said to make a separate
folder inside try-ON for all of this R&D. Made: `eyewear-reconstruction/` (start with its README). The
goal moved there as `docs/00-GOAL.md`; r21, r21-parts, the r21 monitors, r22 and the r22 monitor moved to
`eyewear-reconstruction/research/earlier/` unchanged (SHA-256 checked), with a "Moved" note left at each
old path; code and results of r21/r22 and his photos stay where they are (README says why). His plan
was checked (`docs/01-REVIEW-OF-OWNER-PLAN.md` there: 7 of 8 cited points confirmed or partly right, 1
not verifiable, publisher page 403) and rewritten as `docs/02-RESEARCH-PLAN.md` there (items 1 to 9,
data inventory first, open source first, nothing waits on the owner). WAITING for his review and "go":
nothing started. His instruction: use open-source material, do not rely on him for data
(`memory/open-source-first-not-owner.md`).
The owner said "go" between the clock reads 19:53:08 and 19:57:12. By 21:37:51 all 9 items of `eyewear-reconstruction/docs/02-RESEARCH-PLAN.md` were done:
items 1, 2, 3, 4, 7, 8, 9 by the lead; item 6 (open data/code/models inventory) and item 5 (two routes run once)
by agents; checker 04 (`docs/04-CHECK.md`: 340 claims, 310 confirmed, 24 partly right, 5 wrong, 1 unsupported)
with every correction applied (`scripts/apply_check04.py`). Key results: no open real-frame data good to 0.1 mm
exists, so a project set of at least 15 physical frames + a caliper is needed to JUDGE (the gap, written plainly);
both routes ran on CPU on a real scan's computer-made renders and neither passed item 1's limits (hull Chamfer
1.40 mm, part model 1.24 mm); EfficientSAM works on real photos only with a box set by eye. All recommendations
wait for his word in `eyewear-reconstruction/docs/03-DECISIONS.md`. Mistakes 33 and 34 (stray Python in shell
commands) were made and recorded. Next: his review of 03-DECISIONS; nothing runs.
Shop frames collected (item 6b, owner's "yes" at 22:01; agent finished 22:37:46; checked by the lead at 22:38:53): 19 first-scope
frames (EyeBuyDirect 11, Zenni 8), black/solid, full-rim plastic; 108 product photos kept (no person in any);
all 19 have front, side and three-quarter views, EyeBuyDirect also an inside view, none a top view; listed sizes
(lens width, bridge, temple, lens height, front width, weight) in `eyewear-reconstruction/data/shop-frames/*/*/sizes.json`.
INTERNAL R&D USE ONLY (shop terms forbid commercial use); they judge errors down to about 1 mm. The owner said "go build the 3d models and measure error"; item 10 ran (agent finished 23:15:12): 0 of 13 test
frames within limits; best: lens height within 1 mm on 10 of 13 when scaled by lens width + bridge; the shops' listed
front widths contradict their other sizes on some frames (lead checked). Result in eyewear-reconstruction/docs/03 item 10. Item 11 (temple perspective + warning, fresh 10 frames) finished 01:19:31: temple not fixed; warning catches all failures only with shop cross-check and then flags everything; see docs/03 item 11.
2026-12-14 (06:43): the owner found the root cause: Claude expected millimetres from photos. Written in `eyewear-reconstruction/docs/05-ROOT-CAUSE-OF-FAILURE.md` (read it before any work there); mistakes 36 and 37. The owner has no more data; do not ask him for any. Nothing runs until his word.
2026-12-14 to 2026-12-15: lens done (`eyewear-reconstruction/research/12-lens.md`, results/12-lens/lens-29.json, re-locked 12:39 after the Romy repair) and front done (`research/13-front.md`, results/13-front/front-29.json, COMPLETE 12:39). Scale rules for 3M+ specs: `eyewear-reconstruction/docs/06-SCALE-LESSONS.md` (mistake 38). Hinge (part 3) BUILT 2026-12-15 16:29, corrected 16:46 after his second review (research/14-hinge.md sections 9-10; results/14-hinge/hinge-29.json; 34 of 34 tests): ACCEPTED by him as PROVISIONAL 16:52 (snapshot saved; 35 of 35 tests; read 14-hinge.md section 0 first), not a measured hinge; Temple (arm) BUILT 2026-12-15 17:57, corrected 18:18 after his second review (research/15-temple.md sections 9-11; results/15-temple/temple-29.json; 44 of 44 tests; scenarios A-E): ACCEPTED by him as a PROVISIONAL PROTOTYPE 22:52 (snapshot saved; 45 of 45 tests; 15-temple.md section 12). Temple tip BUILT v5 2026-12-16 after review 4 (eyewear-reconstruction/research/16-temple-tip.md sections 17-18; results/16-temple-tip/tip-29.json schema tip-v3; 53 of 53 tests): thickness 4.0 mm acetate prior on acetate only (12 others NOT MEASURABLE), tip height GUESS = borrowed body height, Zenni 4.6 mm candidate NOT APPLIED, projected outline NOT EXPORTED (no endpoint check passed a hold-out); ACCEPTED by him as PROVISIONAL 14:36 with pending items (16-temple-tip.md 19; snapshot saved, test S05; 54 of 54). Nose pads (part 6) BUILT v1 2026-12-16 15:20 (eyewear-reconstruction/research/18-nose-pads.md sections 6-7; results/18-nose-pads/nose-29.json; tests N01-N07, 61 of 61): pad type seller-led + by-eye look (28 moulded, 1 adjustable #4444921 with front-view pad positions); two automatic detectors failed (pending); his 4-point edge-case check done 16:26 (18-nose-pads.md section 8: schema nose-v2, manual_review tags, views per shop, pad_setback_z / pad_angles placeholders; 62 of 62 tests); ACCEPTED by him as PROVISIONAL, snapshot saved 16:53:58 (test S06; 63 of 63; 18-nose-pads.md 9). Evidence register written 17:04 at his "yes do all 5 fixes" (18-nose-pads.md 10; evidence in results/18-nose-pads/evidence/): one label corrected (#4444921 rear view seen); snapshot re-saved 17:16:25 at his "yes" (only that value changed; 63 of 63). His 3 corrections done after 17:33:21 (18-nose-pads.md 10c: 1.5 mm support removed; 21 EyeBuyDirect bridges looked at full size, all moulded; v2 cause relabelled hypothesis; no output changed, 63 of 63). Later checked at full size (17:44), all hold. Depth and curve (part 7) started at his word 17:53: PLAN + data check (19-depth-curve.md 1-5); his review 1 checked with an experiment 18:04 (section 6: angle line fits 3 of 8, fails; no mm depth; mistake 44 = 5 repeated mistakes); corrected output section 7: all five values NOT MEASURABLE for these 29, earlier guesses kept. At his "have everything test and build you have completed?": methods M1-M8 decided by tests/maths, build v1 depth-29.json (schema depth-v1), tests D01-D06, 69 of 69, 5 of 5 planted errors caught (19-depth-curve.md 8, written 18:24). At his word: dependency/repeat checks R1-R4 pass (check_deps.json; D03 fixed to follow --front), snapshot saved 21:33:59 (earlier parts EQUAL, depth NEW, test S07, 70 of 70), evidence register D-F1..D-F11 in 19-depth-curve.md 9. Part 7 SAVED. Look (part 8) started at his word 21:43: PLAN + data check + 2 small tests (eyewear-reconstruction/research/20-look.md: colour family 29 of 29 pass; finish from highlights fails, AUC 0.74). His review 1 checked 21:54 (20-look.md 7): colour counter test on 174 held-out frames FAILS (51 % non-black; two-tone frames: seller name = inner colour); corrected output section 8 (separate seller / by-eye / render fields, photo colour NOT MEASURED); mistake 45. At his "yes": BUILT v1 (20-look.md 9, written 22:02): 29 full-size looks in look-observed-29.json, look-29.json (schema look-v1), render-presets.json (render choices), tests K01-K07 + meta M03 (test-id clash found and fixed), 78 of 78, 6 of 6 planted errors caught, repeatable. SAVED 2026-12-17 at his word: snapshot 11:20:51 (earlier parts EQUAL,
look NEW, test S08, 79 of 79; 7 of 7 planted errors; check_deps R1-R4 pass), evidence register K-F1..K-F22 in 20-look.md 10
(known flaw K-F17: a "dark silver" hinge renders bright silver, waits for his word). Small details (part 9) started 2026-12-17 at his "yes go start details": PLAN + data check +
tests in eyewear-reconstruction/research/21-small-details.md (temple print read by eye on 21 of 21 EyeBuyDirect, matches
seller size 21 of 21; Zenni 0 of 8 readable; automatic reading T1 and T1b FAIL on 82 held-out, 34 % correct). His review 1 checked 12:08 (21-small-details.md 7-8:
all 8 points correct; CE split from logos; inspection state per view; OCR not used; render waits); next on his word: inspect
20 inside views + 29 front photos, then build the observation record. BUILT v1 at his "yes continue" (21-small-details.md 9,
written 12:19): details-29.json (schema details-v1), all views inspected full size (details-observed.json), tests G01-G07,
86 of 86, 6 of 6 planted errors, repeatable. SAVED at his word: evidence register SD-F1..SD-F24 written first (21-small-details.md
10, 12:28), check_deps R1-R4 pass, snapshot 12:29:56 (earlier 8 sections EQUAL, details NEW, test S09, 87 of 87, 7 of 7
planted). Render waits for his word. Final check (part 10) started at his "yes continue" (2026-12-17): PLAN + data check + test
in eyewear-reconstruction/research/22-final-check.md (12:43): weight test T1 PASS on 15 EyeBuyDirect acetate frames (MAE 2.17 g vs
3.40 g constant, Spearman 0.84; counter test: the per-frame front area carries it; Morla -27.6 %); Zenni / Plastic / Jasmine
not checkable; no GLB in this part. His review 1 checked 13:03 (22-final-check.md 7-8: all points correct; assumption sweep:
107 of 180 combinations also meet the criterion, so the weight validates no size, now a review-only diagnostic; Morla cause
undetermined; 4 parts PROVISIONAL; join by (shop, product_id); explicit label map; pending pointers for hinge / temple /
tip); corrected output = R&D evidence ledger. BUILT v1 at his "yes continue" (22-final-check.md 9, written 13:56):
final-29.json (schema final-v1), label-map.json (0 unmapped of 4150), part-status.json (quotes checked), tests Q01-Q09,
96 of 96, 8 of 8 planted, check_deps R1-R4 pass, repeatable. SAVED at his "yes": register FC-F1..FC-F20 written first
(22-final-check.md 10, 13:59), snapshot 14:00:27 (9 earlier sections EQUAL, final NEW, test S10, 97 of 97, 9 of 9 planted).
ALL 10 PARTS BUILT AND SAVED. Committed aeeda49 (pushed by him). GLB plan at his "yes make plan" (2026-12-17 14:21):
eyewear-reconstruction/research/23-glb.md: T1 PASS (Node + installed three.js 0.187 writes a GLB with a FileReader stand-in);
all 8 Zenni outlines photo-cut; app rescales GLB width (real size not used in the app); first frame proposed Bristol.
His rule (14:23, memory/code-design-patterns.md): system design, design patterns, producer-consumer where they fit: design
in 23-glb.md 8 (layers; adapter, builder, strategy, factory, pipeline; bounded queue + worker threads: T2 PASS).
BUILT Bristol at his go (23-glb.md 9, 14:37): results/23-glb/models/13603.glb (116 KB, 1412 triangles, all checks pass,
repeatable); viewer scripts/23-glb/viewer (free 360 rotation); its server (serve.py, 127.0.0.1:8796) RUNS in its own
window for him (Claude started it; close it when he is done). He checked: rotation works. Tests B01-B06 added (103 of 103,
5 of 5 planted); viewer lists models from index.json (no id in code). His comparison with the shop photos (15:00): front
OK; nose pads, arm dots, hinge, print missing. FIXED at his "yes fix ... save" (23-glb.md 10): part 9 re-inspected on the
whole frame (it had missed Bristol's arm dots), corrected, G08, re-saved 15:11:14; model now has hinge housings, arm marks,
nose pads, the print (right arm); 105 of 105. FOUND, waits for his word: the EBD "inside (from behind)" photo label is
wrong (front-top, arms folded): parts 6 and 9 claims rest on it (mistake 45; docs/06 B 13); CORRECTED at his word, saved 15:27:21. Colour check of
his circled parts (23-glb.md 11, 15:33): hinge, dots, pads now close to the photos (pad colour changed); arm body
render 70 vs photo 48 OPEN (waits for his word); viewer studio environment added; app has none (app-side). 105 of 105.
His second review (about 15:39): pads are black moulded plastic (the "pad colour" had sampled the LENS edge: withdrawn),
arm is curved. FIXED (23-glb.md 12, 15:55): pads = front material, joined; arm shape from the side photo
(arm_profile.py, ratios only, overlay eye-checked); automatic look check (look_check.py, all 6 parts pass); ONE build
command scripts/23-glb/build_frames.py (profile -> build -> embed -> look check -> all tests); tests B08-B10; 9 of 9
planted errors caught; 108 of 108. memory/build-only-through-pipeline.md.
His third review (about 16:02): arm OK, rest "exact matching"; pad top looks white = PENDING (needs a close pad photo).
Closed arms ADDED (23-glb.md 13, 16:12): fold_planner.mjs (inner-face hinge axis; right 87.5 deg, left 75 deg, nothing
passes through anything), viewer "Close arms" button, test B11; 10 of 10 planted caught; 109 of 109; build_frames ACCEPTED.
His closed-arm review (about 16:17): text did not match. ROOT CAUSES (23-glb.md 14, 16:23): fold order guessed without
zooming pl5143_3 (left arm folds first: seen) and brand words never drawn; FIXED (left first; logo panel from part 9
plain words; look check part "logo" with arms closed; B07 finds images by name); 109 of 109; 11 of 11 planted.
His next review (about 16:25): crossing arm still covers the print 5 mm too late. ROOT CAUSE TESTED (23-glb.md 15, 16:32):
the bend position is a part 4 POPULATION GUESS (88.76 mm); Bristol's own side photo gives 98.0 mm and predicts the folded
photo (7.8 vs 7.6 mm visible text; guess 15.9). Model NOT changed yet (his word: root cause first).
Review of section 15 tested (23-glb.md 16, 17:22): review right on 4 of 5 points; with matched camera, per-letter
measurement and 24 renders the bend is still the dominant cause, plus print start about 2.7 mm early. Model NOT changed.
FIX APPLIED at his "yes do it" (23-glb.md 17, 17:58): one arm skeleton source (photo drop, l1 FITTED 95.0 on the folded
photo), print start 25.85, housing 10, text colour from photo, brand word at frame lengths, look-check SHAPE step
(text start/cut 1 mm): print +0.41/+0.32, logo +0.31/-0.04 mm; 109 of 109; planted 12 of 12; build_frames ACCEPTED.
He CONFIRMED it works (about 22:08). New test B12 (23-glb.md 18): a new frame with a folded photo and a text panel must
list closed-arm shape checks (or a reason); 110 of 110; memory/build-only-through-pipeline.md updated.
Evidence register GLB-F1..F14 written at his word (23-glb.md 19, 22:12; crops results/23-glb/evidence/register/ by
evidence_crops.py; each B07-B12 record points to its line). Nothing committed.
Viewer server (pids 16716 / 22020, port 8796) still running for him. Order restored 2026-12-15 at his "yes" (old order: lens, front, hinge, temple (arm), ...); 5 blind order changes before that = mistake 39.
2026-12-16 (10:32 to 13:36, clock reads): study 17 on a large frame set, at his word ("collect 200 frames and run the study but not fix"): `eyewear-reconstruction/research/17-study.md` (design, rules fixed before the data, results 5c to 5f); code `scripts/17-study/`, data `data/study-200/` (outside the `shop-frames*` glob on purpose), results `results/17-study/`. 175 collected, 73 kept by R2 (EyeBuyDirect 45, Zenni 28). Existing results unchanged (410 of 410 SHA-256, tests 52 of 52). Key: lens height from photo ratio holds out at median 0.47 mm; three-quarter taper ratio rejected for tip height (shop-dependent, corr 0.23 with the side route); side-view direct tip height median 4.6 mm (photo-derived, 2 assumptions) vs current GUESS 6.24: a PROPOSAL for his decision, nothing applied. Nothing running at 13:36.


Next, when the owner says: whatever he asks; do not restart finished work. Agents do not
survive the laptop being turned off.

## The goal, in the owner's words (2026-12-10, late evening)

> i will tell you we are going to make better reliable, scalable and robus and speed and
> low latency product then fittingbox . warby parker is not good till now i see fittingbox
> is much better curttely accurate 3d live showing .
> in the screenshot you can see.
> don't focus we are building for lenskart and don't think about hackthon or anytype of we
> are making only prduct that is the goal

Claude's reading of it:

- The goal is a product: live 3D try-on for spectacles that is better than Fittingbox.
- He named five things it must be better in: reliable, scalable, robust, speed, low latency.
- Fittingbox is the one to beat. Warby Parker is not good.
- Do not work as if this is built for Lenskart. Do not think about the hackathon and do
  not bring it up. Lenskart and the hackathon are only the history of how this area was
  found; that history is in the section "How the area was found" below and in `docs/01`.

Before this he said: "now we need to do R&D this is the main thing".

More requirements for the product, the same night:

> one more thing our application should work in any user pc show that our applicationi
> slike flible not hardwar constraine that much good code and will train our model and also
> 1billion user can user that like scale

Claude's reading of it:

- It must run on any user's computer or phone, cheap ones included: flexible, not tied to
  strong hardware.
- Good, efficient code.
- We will train our own model.
- It must scale to a billion users.

Then he corrected Claude, who had named only Fittingbox as the one to study:

> again you are making mistake don't go for only fittingbox you need to do whole existing
> all compamny product like fittingbox because we are going to learn from there mistakes.
> check all website test by yourself try by yourself , everyhign is free availble to test.
> check advatnage and distanage , check why they are getting fund , read twitter, linkding ,
> qura  everyt where post understand the bussiness pain everything realted to that .

So the R&D covers every existing product of this kind, not one:

1. All companies and products like Fittingbox, worldwide.
2. Claude tests each one's free demo itself, hands on.
3. Advantages and disadvantages of each, so that we learn from their mistakes.
4. Why each is getting funded.
5. Posts on X (Twitter), LinkedIn, Quora and elsewhere, to understand the business pain.

The findings are kept in `docs/03-EXISTING-PRODUCTS.md`.

## Read before doing anything

1. `docs/02-TRY-ON-EVIDENCE.md`: everything known about try-on, each point with its
   evidence, the owner's hypothesis, and the open questions. Read it whole.
2. `docs/01-HOW-WE-GOT-HERE.md`: the whole discussion in order: every problem that was
   proposed, what the owner said, and why it was dropped. Read it before proposing
   anything, so that nothing rejected comes back.
3. `memory/mistakes-made-in-the-first-discussion.md`: the mistakes Claude already made
   with this owner. Do not repeat them.
4. `evidence/screenshots/2026-12-10/`: the owner's own test screenshots.
5. `memory/nexa-4-mistakes-not-to-repeat.md`: the mistakes Claude made in the owner's
   NEXA-4 project, as rules for building here. Read it at the start of every session and
   before every hand-over.
6. `memory/already-on-this-pc.md`: read it before any download or install.

## How the area was found (history, not the focus)

The owner wants to discover a valuable product hidden inside a real business problem.
On 2026-12-10 the search narrowed to one area: live 3D try-on for spectacles, which
means seeing a frame on your own face through the camera without wearing it.

Why this area: Lenskart's head of technology publicly listed it among the "real problems
we need solved" at Lenskart's 19 December 2026 hackathon:

> Try-on real enough to pass as a photo, fast enough to feel live

The owner works on Tango Eye, a retail camera-analytics product that Lenskart acquired
in October 2023.

On the evening of 2026-12-10 he said "we need to build the product", and before that gave
three rules for the whole of the building (rules 21 to 23 below). Later the same evening
he gave the goal at the top of this file. From 23:30 that night: research scripts in
`scripts/`, agents writing into `docs/research/`, and a test setup being built in
`scripts/rig/` with its downloads in `work/downloads/` (see its README). Nothing of the
product itself has been built.

## Where things stand on 2026-12-10

The owner tested three websites on his own laptop, in Chrome. Screenshots are in
`evidence/`.

| Product | What it does |
|---|---|
| Lenskart website | Takes ONE still photo, then draws each frame on that photo. Not live. Asks you to take your glasses off first |
| Warby Parker website (USA) | Live video. The frame follows the head left, right, up and down |
| Fittingbox demo (France) | Live video, clearly better than Warby Parker: the arm goes behind the ear and hair, and the frame stays on the eyes when looking up |

None of the three would pass as a real photo (Claude's judgement from the stills): no
proper lenses, no shadow of the frame on the face, and the frame does not take the
room's light.

The owner's working hypothesis:

1. Lenskart has not achieved live 3D try-on.
2. The foreign products that have it cost a lot.
3. In India nobody has properly built live 3D try-on for spectacles like Fittingbox or better.
4. That is why Lenskart is asking outside engineers to build it.

Where each part stands (details in `docs/02`, section 10):

1. Supported for the website, which is Lenskart's own script on Google's free MediaPipe
   face mesh, in photo mode (its page code, r2). Tested hands-on on 2026-12-11 (r5): one
   photo, not live; it asks you to take your glasses off. Owndays (majority owned by
   Lenskart) runs a live try-on from GlassOn. Not yet checked on Lenskart's phone app;
   Lenskart's own pages disagree (store listings: upload a photo; technology page: "in
   real time").
2. Plausible, not proven. Small-shop prices are public; the price for a company of
   Lenskart's size is by quote only.
3. Needs rewording (research agent r2, 2026-12-11). Live glasses try-on is already sold
   or run by Indian firms: Camweara (Bengaluru), KiXR (Bengaluru, claims 50 million+
   eyewear sessions, names no clients), GlamAR (Fynd) on Vision Express India's site. None
   has been shown to equal Fittingbox, and none of them makes only spectacles try-on. So
   what stands is: "no Indian firm shown to equal Fittingbox", not "nobody in India built it".
4. Not known. Only Lenskart can say.

## What the owner is looking for

His words:

> my objective is not to build a hackathon feature. It is to discover a potentially
> valuable product hidden inside a real business problem.

> We need to find a real, valuable problem where existing solutions are either inadequate,
> incomplete, too expensive, unreliable or haven't solved the problem at scale.

His tests for any problem:

1. Three separate questions, each needing its own evidence: is it genuinely painful? have
   existing products failed to solve it properly? is it commercially worth solving?
2. The reject test: "If Lenskart can solve it by changing its own software, adding
   automation, or improving an existing workflow, we should reject it. We are looking for
   a standalone, painful business problem, not a feature request."
3. "An existing product working poorly does not automatically mean there's a new product
   opportunity."
4. Not a hackathon-sized thing: "The objective is to discover a valuable business, not to
   find something we can finish in a hackathon."
5. No hardware products: "i don't want to go hardware side".
6. The company will talk only for "running working solution not just pitch the idea".

## How to work with the owner

These are his rules. Each was given after Claude broke it.

1. Simple English, short. He types fast and loosely; read for the meaning.
2. Verify before saying anything. Search first, broadly, then write. "no man it is there
   do google seach don't blindly say anything". Never state from memory as a fact, and
   never explain why something does not exist before checking that it does not exist.
3. Before suggesting any problem or idea: argue against it yourself, and check whether
   the market already has it. "check each thing if it available or not if not then why
   and if then till what". Report only what survives, and say so plainly when nothing does.
4. Look for the problem, not for improvements. "dont look for improvment man they can do ,
   look for actual problem, don't look for addon feature."
5. Before any solution, understand where the existing solutions fail: "where they fail and
   what cirumstance and case and scenario they fail".
6. Do not do what everyone does (take the screenshot, hand back a summary).
7. Do not narrow the question. Asked about retail, do not answer only about Lenskart.
8. Before naming a company as doing something, open its own product page and confirm it.
   Say whether it is a specialist, a general platform, or an agency that builds to order.
9. One search that finds nothing is not proof that nothing exists. Say "not found by me".
10. Do not ask for permission to do what he has already told you to do. Do it.
11. A question gets its answer first, yes or no, before anything else.
12. Never lie and never cheat on a result. "if not working then say clearly it is not
    working". Label a vendor's claim as a vendor's claim, and your own judgement as judgement.
13. When he corrects you with evidence, check it with a search, then say plainly what was wrong.
14. Say what the work did not answer.
15. Do not add warnings about employment or contracts to product advice, and do not steer
    his ideas toward an employer. He has said he does not want that.
25. Do not go round in circles. "don't stuck in cieclry loop , if it not working try other
    method" (2026-12-10). When a way fails, do not repeat it with small changes: try
    another method. (Same as the NEXA-4 rule: after three failures of one thing, stop
    tuning and change the approach.)
    And: "don't stuck if we are not getting info you can skip save why it is not working
    and move forward". What cannot be got is skipped, with the reason written in
    `docs/research/skipped-and-why.md`, and the work moves on.

Rules about files and the machine:

16. Everything stays on drive E:, inside this folder: downloads, code, tests, results,
    notes and memory. Save nothing about this project anywhere else, and not in the
    assistant tool's own memory folder on D:.
17. A job longer than about 3 minutes runs in a terminal window he can see, with its
    progress showing. Start one small background waiter on that window to wake Claude,
    tell him how long it should take, then stop and wait. Do not sit polling: it costs tokens.
    While agents run, the window `scripts/watch-progress.ps1` shows their progress. Open
    windows normally and leave them: do not bring them to the front, resize or maximise
    them. He minimises and opens them himself ("don't worry about the size of the windows
    running i will minimize and will use as per my requriemnt", 2026-12-10).
18. Delete files that are no longer in use (a download that has been read, temporary copies).
19. Never write a password or a login token into any file.
20. Try on the small thing in hand before asking him for more data.

Rules given on the evening of 2026-12-10, to be followed all through building the product:

21. Claude's context and memory for this project are saved inside this folder only: not
    outside it, and never on C:. "whatever we will do here for this project claude context
    memory should save insid ethe folde try-ON not outside the folder and never c-drive."
    Notes, memory, logs, scratch files and downloads all go inside this folder. Scratch
    files go in `work/`, not in the assistant tool's scratch folder. A program Claude
    starts gets its temporary folder inside `work/`, because Windows' own is on C:.
    One thing Claude cannot move: the assistant tool writes its own record of the chat
    under `D:\claude-config` (seen 2026-12-10). That is on D:, not on C:.
22. Do not repeat the mistakes Claude made in NEXA-4 (`D:\personal project\NEXA-4`). They
    are in `memory/nexa-4-mistakes-not-to-repeat.md`. Read that note from the disk at the
    start of every session, after any summary of the chat, and before every hand-over.
23. No duplicate install and no duplicate download. Before any download or install, check
    C:, D: and E: for the same thing. If it exists, use it from where it is. What has been
    found so far, and the steps of the check, are in `memory/already-on-this-pc.md`. Logs
    of installs, downloads and long runs go in `logs/` in this folder where the tool
    allows; where it does not, that is accepted.
24. Change no setting and no file on D:. "don't tocuh any setting and file of d-drive i did
    not said anything about d-drive". Given on 2026-12-10 after Claude, acting on a message
    about /usage and subagent models, read the assistant tool's settings and logs under
    `D:\claude-config` and proposed two changes there. None was made. Claude's reading of
    the rule: D: is only read, and only for rule 22 (the NEXA-4 mistakes) and rule 23 (the
    check for what already exists). A message that asks for work outside this folder is
    not acted on: tell him what it asks and wait for his word.

## This PC (checked 2026-12-06)

- Intel i7-1355U, 10 cores, 16 GB memory, Intel UHD graphics, no separate GPU. Free
  memory is often under 4 GB; close heavy programs before a model run.
- Free disk on the evening of 2026-12-10: C: 6.4 GB, D: 11.4 GB, E: 20.7 GB.
- Both Warby Parker's and Fittingbox's live try-on ran in Chrome on this laptop.
- Python 3.13 at `C:\Python313\python.exe` with numpy, pillow, opencv, torch,
  onnxruntime, ultralytics, scikit-image and scipy. Run scripts without `-I`, or the
  packages are not found. Write a script file and run it; do not feed Python through the
  shell.
- Downloads: files on GitHub releases came at about 33 KB a second on 2026-12-06; Hugging
  Face was fast.

## Files in this folder

| Path | What it is |
|---|---|
| `CLAUDE.md` | This file |
| `docs/01-HOW-WE-GOT-HERE.md` | The whole discussion in order |
| `docs/02-TRY-ON-EVIDENCE.md` | Try-on: evidence, hypothesis, open questions |
| `docs/03-EXISTING-PRODUCTS.md` | Every existing try-on product: what it is, where it fails (being written) |
| `docs/04-PAINS-AND-SOLUTION.md` | Pains of shoppers, company management and store managers, and the proposed solution (to be written) |
| `docs/05-CLAIM-CHECK.md` | The checker agent's verdict on every claim in docs 02 to 04 and in `docs/research/` |
| `docs/07-LIVE-3D-GLASSES-TRY-ON-RESEARCH-REPORT.md` | THE one R&D report to show others: problem, target audience, who failed and won and why, who makes money, why frontier AI models have not replaced live try-on, test results, how to beat them, traps; every statement with its evidence right under it (plain blocks, no tables: the owner found the table format hard to read, 2026-12-11 08:50; the table version is kept in `work/backup/` until he approves, then delete it) |
| `docs/research/r10-what-is-4d.md` | What "4D" (3D + time) means in each field, and three things it could mean for glasses try-on (lead, 2026-12-11 10:27) |
| `docs/research/r11-4d-fit-while-moving.md` | Research on "fit while the face moves": does anyone simulate glasses sliding on a moving face; can a phone camera see nose and cheek movement; can our test head be made to smile and talk (agent r11, started 2026-12-11 10:40) |
| `docs/research/r12a-builders-own-records.md` | What builders of try-on recorded about their own struggles: changelogs, help centres, engineering blogs, patents (agent r12a, started 2026-12-11 ~11:00) |
| `docs/research/r12b-developers-struggles.md` | What developers ran into: GitHub issues, Stack Overflow, platform limits, research surveys' challenges (agent r12b, started 2026-12-11 ~11:00) |
| `docs/research/r13a-...` to `r13d-...` | The owner's idea of putting on and taking off the virtual glasses with a hand gesture (2026-12-11 11:20), checked by four agents in parallel: does it exist (a), technical (b), user value and lessons from his NEXA hand-gesture project, read only (c), arguments against and where it fits (d) |
| `docs/research/r15-test-hand-over-eyes.md` | Rig test: a hand covers the eyes; do products keep the glasses and draw them behind the fingers (agent r15, started 11:46) |
| `docs/research/r17-prototype-hand-gesture-glasses.md` | Our own prototype of the owner's idea: take the virtual glasses off and put them back on with a pinch, in sync with the hand; code in `scripts/proto/gesture-tryon/` (agent r17, started 12:22) |
| `docs/research/r18-prototype-v3.md` | Prototype version 3: fixing the three limits version 2 failed (speed, head turned, false take-off) and the load size (agent r18, started 14:18) |
| `docs/10-ENGINEERING-OPEN-PROBLEMS.md` | The engineering problems still open, in simple points with their numbers (start-up size and time, speed, hand interaction, size, look), written for the owner to give solutions (2026-12-11 17:40) |
| `docs/research/r19-test-background-preload.md` | Test of the owner's background-preload idea: click-to-glasses time with everything loaded before the click, and its cost to the shop page (agent r19, started 17:28) |
| `docs/research/r20-test-warmup-without-freeze.md` | Test of three ways to warm up the AI before the click without freezing the shop page: a worker thread, starting on a sign of interest, smaller official model files (agent r20, started 22:44) |
| `eyewear-reconstruction/research/earlier/r21-frame-to-3d.md` (moved 2026-12-13 from `docs/research/`; a "Moved" note stays there) | Step 1 question 3 made its own deep R&D at the owner's word: turning a real eyeglass frame into an accurate, realistic 3D model (his six subtopics: input, shape, real dimensions, materials, 3D file, accuracy check), with experiments measuring geometry error, size error in mm, missing parts, time and look; code `scripts/frame3d/`, results `results/frame3d/` (agent r21, started 2026-12-12 about 16:30) |
| `eyewear-reconstruction/research/earlier/r21-monitor-a-evidence.md`, `r21-monitor-b-rules.md` (moved 2026-12-13) | Two read-only monitors watching r21 while it runs, at the owner's word ("what if he make mistake"): A checks numbers against result files, ground-truth leaks, protocol order, hidden failures, labels; B checks memory, C:/D: writes, downloads and licences, clean-up, goal drift. They report to the lead, who passes fixes to r21; a final checker checks r21 after it finishes (started 2026-12-12 about 19:10) |
| `scripts/capture/` | Frame-capture tool (2026-12-12, owner's request): live laptop camera on the left, saved photos (read back from disk) on the right, guided steps (background, front, sides, top, back, 360 auto, arm numbers, ruler); local Node server on 127.0.0.1:8795 writes only into `results/frame-capture/<YYYYMMDD-HHMMSS>/` with `manifest.jsonl`; start with `start-capture.ps1`; self-test `selftest.ps1` passed 11 of 11 at 23:58. Input for the real-frame test (D10). Photos may show the owner's face: keep on this machine, never in a report |
| `docs/11-STEP1-VERSION1-DECISIONS.md` | Step 1: what version 1 of the app will do: the owner's decisions (web/Chrome laptop first, CPU base, buy nothing, real look) and Claude's recommendations waiting for his word (2026-12-11 23:54) |
| `eyewear-reconstruction/` | The stand-alone frame-to-3D project (2026-12-13, owner's word): its GLB output feeds try-on. README first; `docs/00-GOAL.md` (his words verbatim), `docs/01-REVIEW-OF-OWNER-PLAN.md`, `docs/02-RESEARCH-PLAN.md` (waiting for his "go"); `research/earlier/` holds r21 and r22 |
| `docs/08-REPORT-CHECK.md` | Checker v3's row-by-row verdicts on docs/07 and r9, with corrected wording |
| `docs/research/r9-frontier-models-vs-live-tryon.md` | Why Claude, GPT and Gemini have not replaced live 3D try-on, with sources (merged into docs/07 section 7) |
| `docs/06-HANDS-ON-CHECK.md` | Checker v2's running verdicts on r5, r6 and r7 (started 2026-12-11, 02:46, at the owner's word "keep checking ... whether it is misleading the data") |
| `docs/research/r1-...`, `r2-...`, `r3-...` | The three research agents' files: eyewear specialists and open source; platforms, India and retailers; pains, funding and posts |
| `docs/research/r5-hands-on-every-product.md` | Hands-on test of every try-on demo with the rendered head (agent r5, started 2026-12-11, 01:51) |
| `docs/research/r6-measurements.md` | Measured start-up, frame rate, lag and placement error per product, checked first against control pages (agent r6) |
| `docs/research/r7-snapchat-and-big-platforms.md` | Snapchat hands-on (web link or Lens Studio with the rendered head), then Instagram/Meta, TikTok, Pinterest, Google, Apple, Amazon, YouCam (agent r7, started 2026-12-11, 02:27) |
| `docs/research/skipped-and-why.md` | Everything that could not be got, and why (rule 25) |
| `scripts/fetch_page.py` | Reads a web page, keeps a copy in `work/pages/`, logs it in `logs/fetch-log.csv`, respects robots.txt |
| `scripts/redact_page_keys.py` | Blanks public API keys in saved pages (`work/pages/`); run after saving new pages. Run on 2026-12-11: 235 keys in 84 files |
| `scripts/find-videos.ps1` | Searches C:, D:, E: for face videos already on the PC (rule 23) |
| `scripts/rig/` | The hands-on test setup (being built by an agent; its README says what works) |
| `memory/MEMORY.md` | Index of notes; one note per file beside it |
| `memory/nexa-4-mistakes-not-to-repeat.md` | Rules from Claude's mistakes in NEXA-4 (rule 22) |
| `memory/already-on-this-pc.md` | What is already installed or downloaded on C:, D:, E:, with paths (rule 23) |
| `evidence/sources/` | Source PDFs kept for the research: Google's Face Mesh V2 model card; Wang 2025 dissertation (Maryland) on try-on in eyewear. Moved here on 2026-12-11 from where the assistant tool had saved them on D: |
| `evidence/screenshots/2026-12-10/` | 33 screenshots of the owner's tests. They show his face: keep them on this machine |

When work starts, keep to the same layout as his other project: code in `scripts/`,
downloads and temporary files in `work/`, models in `models/`, outputs in `results/`,
and logs in `logs/`. These folders are made when the first file goes into them.

The earlier project, automatic zone drawing for Tango Eye, is in
`E:\hare krishna\stratup\tangoeye improvment` with its own `CLAUDE.md`.
