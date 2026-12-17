---
name: check-all-then-report-no-overengineering
description: Owner 2026-12-16 evening - check everything myself before stopping (never end with "should I check X?"); change no code/file/.md until the problem is fully understood; no over-engineering - working solution first, 3M+ hardening later one part at a time.
metadata:
  type: feedback
---

Owner, 2026-12-16 (about 17:40), after I ended a turn asking "should I check these 3 too?":
"you need to check everything then only stop here that i check everything and after check if correct required then
don't blindly make changes in the code or any file folder .md first understand everything ... don't do over
engineering else it will keep in infinite loop first i want working solution after then will once everything got then
will go each once again one by one fixed for 3M+ data ... if it is not required not done unnecessary changes"

**Why:** I kept stopping to ask about checks I could do myself, and made changes before understanding them (mistakes
39, 41, 42, 43 in [[mistakes-made-in-the-first-discussion]]); a bug left inside "finished" research means the job was
not done well.

**How to apply:**
- Run every check the work needs myself, then report once: "I checked everything; this is what I found".
- When a check finds something, first understand it fully (evidence, cause); change a file only if it is really
  required, and say exactly what and why.
- No extra machinery: get a working solution for all parts first; 3M+ scale hardening comes later, part by part, on
  his word. This narrows [[scale-first-rules]] for the current stage: no new frameworks or guards unless needed now.
