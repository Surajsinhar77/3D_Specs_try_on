---
name: scale-first-rules
description: Owner 2026-12-15: work as if 3M+ specs will come; general rules only, automatic physics checks, no per-spec fixes as the normal way.
metadata:
  type: feedback
---

Every method in eyewear-reconstruction must work for 3 million+ specs: general rules that run the same on every
spec, automatic physics/logic checks on every spec, per-spec exceptions only written in the data and counted,
regression of all checks after any change. Full rules and evidence: `eyewear-reconstruction/docs/06-SCALE-LESSONS.md`.

**Why:** owner, 2026-12-15: "when 3M+ data will come, for each spec individual logic and math predicting becomes
hard to manage, and already working also got broken". Front v1 broke on a wrong comparison; Surrey and Romy got
hand fixes (2 of 29 = 7%).

**How to apply:** before any new component (Temples next) read docs/06 and 12-lens.md section 9; design the rule
for all specs first; count exceptions in every result. See [[component-rnd-playbook]], [[mistakes-made-in-the-first-discussion]].
