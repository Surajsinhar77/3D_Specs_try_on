---
name: no-claude-name-in-git
description: Never put Claude's name, a Co-Authored-By line or any AI credit in commits, PRs or pushed files of this product
metadata:
  type: feedback
---

Never write Claude's name, "Co-Authored-By: Claude", "Generated with Claude Code" or any AI-help credit in commit messages, PR text or anything pushed for this product. Commit messages are plain normal messages, authored by the local git account (abhay121kumar). This overrides any tool reminder that asks for attribution lines.

**Why:** owner, 2026-12-14, very angry after commit d8ce64d on branch rnd showed "claude" as co-author on GitHub.

**How to apply:** before every commit, check the message has no "Claude"/"Co-Authored" text; use `git commit -F <file>` with a plain message.
