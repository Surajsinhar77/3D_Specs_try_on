# tests: every change must pass every test of every part

Run before accepting ANY build, change, new assumption or new data:
  C:\Python313\python.exe "E:\hare krishna\stratup\try-ON\eyewear-reconstruction\tests\run_all.py"
Verdict ACCEPTED only if every test passes (exit code 0). One failure = REJECTED. Report in results/tests/.

Files:
- framework.py: registry; every test has id, part, kind, date added, why, evidence.
- test_lens.py, test_front.py, test_cross.py: one file per part; new parts add test_<part>.py and one import line
  in run_all.py. Every run checks ALL parts (a lens change can break the front).
- exceptions.json: warnings and per-spec repairs allowed ONLY if listed (with reason and evidence). An unlisted one fails.
- snapshots/accepted.json: last ACCEPTED results; later runs must stay within 0.5 mm (front) and unchanged (seller numbers).
  Update it ONLY after the owner accepts a result: run_all.py --accept.
- run_all.py --list: every test with why it exists; --front FILE / --hinge FILE: test a candidate front or hinge file.
- test_hinge.py (2026-12-15): H01 to H10; S03 in test_cross.py keeps the accepted hinge from changing silently.

Kinds: PHYSICS (must hold on every spec), KNOWN (fixed case, fixed answer), SNAPSHOT (close to last accepted),
EXCEPTION (only listed warnings), CROSS (between parts), FORMAT (data present).

How it grows: every new failure found (by a run, by looking, or by the owner's review) becomes a new test with
date, reason and evidence; every accepted result updates the snapshot; every new exception is listed with a
reason and removed when a general rule fixes it. It cannot find a new KIND of problem by itself: looking at
samples and the owner's reviews still find those, then they become tests.

State 2026-12-15 (last run before 13:02:38): 22 tests (lens 8, front 9, cross 3, snapshot 2); current results 22/22 ACCEPTED;
proof: the old wrong front v1 is REJECTED (16/22).

## Every test is documented and protected (owner, 2026-12-15)

`cases.json` holds, for every test: input, expected output, reason (why this input and this output),
evidence (numbers and files), challenge (what evidence would justify changing it, or "cannot be loosened"),
and history (every change with date, what, evidence, who decided).
Rule: an old test is never replaced or removed quietly. To change or retire one, add a history entry with
the new evidence and the owner's decision; a retired test keeps status "retired". Tests M01 and M02 enforce
this: a test without a full entry, or an active case that no test runs, REJECTS the run.
Proof (2026-12-15): renaming F03 to F03X made the run REJECTED (M01: F03X has no entry; M02: F03 no longer runs).
Now 24 tests (lens 8, front 9, cross 3, snapshot 2, meta 2): 24/24 ACCEPTED.
