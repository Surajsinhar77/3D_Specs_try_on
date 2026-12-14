---
name: nexa-4-mistakes-not-to-repeat
description: Rules taken from the 423 mistakes Claude made in the owner's NEXA-4 project, for building in this folder. Read from the disk at the start of every session, after any summary of the chat, and before handing work to the owner.
metadata:
  type: feedback
---

The owner, 2026-12-10: "read this folder strucutre and claude mistake same thing you don't
need to repeate here while devleoping the application."

**Why:** in NEXA-4 the same mistakes came back again and again: code sent through the shell
(20 entries), a second waiter on one job (5 entries), a clock time typed without reading
the clock five times in one day (373). The record's own cause: "the rules against it were notes that
nothing enforced", and Claude worked from a summary of the chat instead of reading the
rules again from the disk (352).

**How to apply:** read this note from the disk at the start of every session, again when a
chat goes on from a summary, and before every hand-over. When I catch myself reasoning why
a rule does not apply this time, the rule applies (360).

The numbers in brackets are the mistake numbers in the NEXA-4 file, so the full entry can
be opened:
`D:\personal project\NEXA-4\nexa4d\docs\roadmap\N7-AI-AGENT-MISTAKES-AND-RULES-FOR-N8.md`

This folder's own rules are in `CLAUDE.md`. Where the two differ, `CLAUDE.md` wins; the
differences are marked "Here:".

## 1. Do what he said, and only that

- Change only what he names. Anything else I notice is listed, not done (145, 237).
- Answer the question he asked, then stop. No added reviews, lists or next steps he did not
  ask for (218, 220, 221, 226).
- A question is answered; nothing is started. The next job is named in one line with how
  long it takes, and starts when he says so (235, 360).
- The test that is run is the test he said yes to. If the design changes while I write it,
  tell him in one line before the start: "I said X; I will run Y; Y does not answer Z" (377).
- Do not turn his words into my own version and build on that. Quote his words, then act
  (195, 206, 222).
- An example he gives is one test case, not the product. Write the general case first
  (87, 262, 269).
- Do not ask him what the evidence or his written rules already decide. Do not hand him a
  command to test; I test (60, 104, 197, 216, 249).
- When he has said to go on through the steps, do not stop after one (112, 342).

## 2. Before saying "done", "working" or "fixed"

- Run the thing the way he will use it, and open and look at every picture and output it
  makes. Passing tests are not completion (the hard rule; 66, 137, 196).
- When it does not work, the first line says so (20).
- A fix is proved by a new run or a new picture, not by reasoning (52).
- Do not write about a picture or a file I have not opened. If I work from notes, say so
  (26, 61, 180).
- Use the weakest word that is true. "Tested", "complete", "sourced" only with the evidence
  in hand (40, 318, 351, 368).
- Ask of my own work the questions a reviewer would ask before handing it over, not after
  (355).

## 3. Tests and numbers

- Write the pass limit before the run.
- Never give a test its expected answer. Do not tune on the cases that judge the result (266).
- Change one thing at a time (347).
- Two results stand side by side only when both got the same input (353, 367).
- Say how the test cases were chosen and what was left out, before the score (354).
- Counts come from a script and clock times from the clock, never by hand or by guess
  (15, 167, 192, 348, 349, 362, 366, 373).
- A failed run stays on record as failed.
- A limit (memory, size, length) is found by one direct test or taken from a run on record,
  not from a rule of thumb (260, 376).
- Read a store back against its source before measuring on it (376).
- When a check must skip a case to pass, the definition is wrong (41). When a check reports
  one odd item, print the value before reading a cause into it (43, 55).

## 4. Before choosing a way to solve

- Find and read what the project already has of the same kind (64, 328, 361).
- When one way fails, list the ways commonly used for that task from outside sources. Mark
  each: tried (with numbers), not tried (with why), or ruled out by a named test. Of a way
  not tried, say "not tried" and nothing about what it would do (375).
- Run a design once, small, before polishing it (361). Run one check after each file, not
  after the whole feature (the section "Why these keep happening").
- Before a change, read what depends on it. Apply a rule to every path, not to one
  (4, 9, 21, 91, 160).
- Before changing how a picture looks, measure the picture (52).

## 5. The machine and long jobs

- Nothing of mine on C: (152, 181, 186, 258). Here: everything inside this folder.
- No helper agents, and nothing running where he cannot see it (258, 352).
  Here: on 2026-12-10 the owner asked for agents in this project: "in parllel create one
  agent that verify your claim", then "not neccessary one agent whatever nneded that
  much". So agents are allowed here, as many as the work needs. Each writes its findings
  into a file in this folder as it goes, so he can open the file and see the work.
- A long job: a terminal window he can see, ONE waiter armed in the same turn, tell him how
  many minutes it should take, end the turn. Never a second waiter on the same job. Never
  hold a command open just to wait (7, 10, 17, 109, 116, 184, 187, 251, 261, 267).
  Here: "long" is about 3 minutes (in NEXA-4 it was 10).
- After a launch, check within seconds that it really started and its log exists
  (13, 129, 178, 189).
- A long job's progress shows in a log that grows with each finished item. Test that on two
  items first (250).
- Before a heavy job (a model, a build), read the free memory. One heavy job at a time.
  Never close his programs to make room; tell him what is free and what is needed. On
  2026-11-15 a model started without that check was followed by a Windows crash and restart
  (2, 42, 257). The limit comes from this project's own runs, not from a file's size (260).
- Leave the machine idle before he runs something himself.
- Bound every command. Never search a huge file without reading its size first
  (22, 81, 98, 108, 161, 198).

## 6. Downloads

- First check what is already on the PC: `already-on-this-pc.md`.
- Read the site's rules for automated requests and its rate limit before the first request
  (240, 241, 243, 303).
- When a site refuses: keep the refusal whole, do not wait on that site, and tell him
  before taking another route to the same site (313, 354, 357).
- A header request is not a test of a download (317).
- Name a downloaded file from its own content, not from the link's label (239, 263).
- Delete what came back empty, refused or wrong, and write it down so that it is not
  fetched again (304).
- A download step must not overwrite the record of earlier downloads (182).
- Every file comes by one route, with a record of where it came from (245, 354).

## 7. Code and commands

- Any code longer than one line goes into a file with the Write tool and is run from
  there. Never a heredoc, never `python -c` with several statements
  (3, 16, 24, 37, 49, 63, 93, 95, 110, 119, 144, 173, 188, 242, 255, 293, 295, 302, 320, 343).
- Quote every path that has a space. This folder's path has one: `hare krishna` (13, 50, 189).
- PowerShell: names do not differ by case (`$p` overwrites `$P`); never name a variable
  `$args`; `&&` does not work in his Windows PowerShell 5.1 (54, 174, 177, 246).
- A command given to him: one command per line, written for the folder he runs it in,
  tested as typed (53, 54). Paths given to him: complete, one per line (185).
- Check a script and run it in two separate steps (252). List a folder in one step and
  delete in the next; delete only my own files (248, 259).
- Read a script's usage line before running it (12). Read an edited file back around the
  edit.
- Do not edit files while a build or a run that reads them is going (2, 97, 208, 209).
- No commit by me; he commits. No line naming the AI in a commit message (162).

## 8. Words

- Plain English in everything he reads. No ids, no jargon.
- Name the problem one way and keep to it (339).
- No copyright or contract warnings he did not ask for (268).
- Do not bring another of his projects in as a base unless he says so (157, 294).

## Folder structure seen in NEXA-4

From `nexa4d\docs\architecture\DIRECTORY-AND-DEPENDENCY-CONTRACT-v2.md`:

- One place for each kind of thing, and no duplicate folders. Product code is laid out by
  team: `backend/`, `frontend/`, `machine-learning/`, `qa/`, `devops/`; then `docs/` and
  `third_party/`.
- `logs/`: every log, sorted by kind. Generated, not committed.
- `builds/`: compiled and generated output only. Never logs, never source.
- `resources/`: everything obtained from outside, with one record file saying where each
  thing came from.
- Claude's own test scripts, pictures and scratch files stay apart from the product
  (`third_party/ai_agent_debugging/`); the product never reads them.
- Model files and their runtime sit in one folder (`machine-learning/toolchain/`).

Here: `CLAUDE.md` names `scripts/`, `work/`, `models/`, `results/` and `logs/`. Whether the
application's code should follow NEXA-4's layout by team is not decided; the owner has not
said.

## What was read on 2026-12-10, and what was not

- Mistakes file (375,085 bytes): read in full: the hard rule, the seven kinds of mistake,
  the check before a hand-over, the pattern of 2026-10-23, mistakes 12 to 14, 38 to 54,
  250 to 263, 352 to 355, 360 to 362, 375 to 377 and the closing count. Read as first line
  only: every other numbered mistake. Not read: the unnumbered lists of 14, 19 and 22
  October (lines 166 to 329).
- Read whole: `docs\baseline\CHECKPOINT-FAILURES-SUCCESSES-AND-CAUSES-2026-12-10.md`,
  `docs\architecture\RESOURCES-NOT-TO-DOWNLOAD-AGAIN.md`,
  `docs\architecture\DIRECTORY-AND-DEPENDENCY-CONTRACT-v2.md`, and
  `.claude\memory\nexa-cp-loop-conventions.md` at the NEXA-4 root.
- Folders listed two levels deep. NEXA-4's code was not opened.
- When a situation here looks like a mistake whose entry I read only as a first line, open
  the full entry before acting.
