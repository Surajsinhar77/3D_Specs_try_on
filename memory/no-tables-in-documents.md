---
name: no-tables-in-documents
description: The owner does not want Markdown tables (|---|) in documents he reads or shows to others; use plain blocks that read well in the raw .md file.
metadata:
  type: feedback
---

On 2026-12-11 (08:47) the owner opened `docs/07-LIVE-3D-GLASSES-TRY-ON-RESEARCH-REPORT.md` in VS Code and said: "what this
line of format |---|---|---|---|---| i don't like because in .md format is it not structure,
write like anyone can easy read and understand".

**Why:** he reads the raw .md file in the editor, not a rendered preview. Tables with long cells
become unreadable lines there, and the people he shows documents to read them the same way.

**How to apply:** in documents for him or for others, write each item as a short block: a bold
number and statement, then lines such as "- **Evidence:** ...", "- **Source:** ...",
"- **Checked:** ...", wrapped at about 100 characters. Short lists instead of tables. The
converter `scripts/report/tables_to_blocks.py` (with `verify_blocks.py`) turns an existing
table document into this form without changing any words. Related: [[mistakes-made-in-the-first-discussion]].
