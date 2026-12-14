---
name: agents-clean-up-disk
description: Owner 2026-12-12 18:55: every research or test agent deletes its unneeded downloads, installs, logs and temp files, as it goes and at the end, and reports the MB freed.
metadata:
  type: feedback
---

The owner, 2026-12-12 at about 18:55, while agent r21 was running: "make sure while research whatever
he download or install or log file created which is not necessary that thing only it will delete and
free up the memory so that waste thing no present in my disk".

**Why:** the disk is small (E: had 8.8 GB free at 18:51 after r21 downloaded a 1.6 GB model), and
CLAUDE.md rule 18 (delete files no longer in use) was not written into the agent briefs.

**How to apply:** put the clean-up in every agent brief from the start:
- keep only what the evidence needs (cited result files, sheets, scripts, kept models with their
  licences);
- delete the rest of the agent's own files: temp folders, pip cache, intermediate outputs that a
  script can make again, uncited or empty logs, unused downloads, and big model files once the
  measured run is done (record the URL so it can be fetched again);
- list in one step, delete in the next, and never delete files it did not make;
- stop its own programs at the end;
- report what was deleted, the MB freed, and E:'s free space before and after.

Related: [[nexa-4-mistakes-not-to-repeat]] section 7 (list, then delete only my own files).
