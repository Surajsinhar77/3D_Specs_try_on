# r12b: What developers ran into while building try-on and face tracking

Researcher r12b. Started 2026-12-11 10:57 (read from the clock). Deadline 12:00.

The owner's request (2026-12-11, 10:53): "i just want to identify the real pain while the
development of this because till now in this world very few people make this then definitely
there are some challenges where people making time to fix, so this thing i need to beforehand
understand when i am going to design the system".

What this file covers: what developers wrote in public places while building glasses try-on
and face tracking: GitHub issues of open-source projects, Stack Overflow and developer forums,
the official browser and platform documents that set hard limits, and the "challenges" or
"limitations" sections of research papers. The vendors' own changelogs, help pages, blogs and
patents are covered by researcher r12a, not here.

Labels:
- POST: a developer's post or issue (one person's report; not checked by us)
- COMPANY: an official document of the maker of the browser, phone system or library
- PAPER: a research paper or survey
- JUDGEMENT: my own reading of the evidence

Words used:
- face mesh / face landmarks: the points (468 or 478) that a face-tracking model puts on the face
  in each camera picture
- jitter: small shaking of the drawn glasses when the head is still, because the points move a
  little from picture to picture
- occluder: an invisible 3D head drawn only into the depth buffer, so that the parts of the
  glasses arms behind the head and ears are hidden
- WebGL / WebGPU: the two ways a web page draws 3D with the graphics chip (WebGPU is the newer)
- getUserMedia: the browser call a web page uses to open the camera
- in-app browser: the web window inside an app such as Instagram or Facebook

How it was done: three readers worked at once (r12b and two helpers it started). Each page was
opened with `scripts/fetch_page.py` (it obeys each site's robots.txt and keeps a copy under
`work/pages/<site>/`); the PDF model card with `scripts/fetch_pdf_text.py`. The blocks are
sorted by kind of struggle; inside each kind, developer posts come first, then official
documents, then papers. Read on 2026-12-11 between 10:59 and the finish time at the end.

The project's own earlier findings that this adds to are in
`docs/07-LIVE-3D-GLASSES-TRY-ON-RESEARCH-REPORT.md` (statements 4.10, 4.17, 8.x, 11.5 to 11.7)
and `docs/research/r4-how-to-build-technical-options.md`. Where a block repeats one of them,
it says so.

## In short: the struggles that keep coming back (JUDGEMENT, from the blocks named)

1. Google's free face tracker, which most web try-ons can use, broke on particular phones and
   browsers, sometimes for months: on the newest Snapdragon phones on the graphics path (5.f5,
   open since March 2025), in iPhone browsers for about two months in 2023 (5.f4), 10 to 30 times
   slower to start in Firefox (5.f6).
2. Shaking against lag: each developer writes their own smoothing (1.f1, 1.f2); Google's iPhone
   library does none (1.f3); moving only the eyes moves the head position (1.f6); papers say the
   same (1.p6).
3. True size: the tracker gives every face the same size (2.f4), and developers ask how to scale
   the glasses without getting an answer (2.f1, 2.f3).
4. Arms behind the ears: the face points stop at the front of the face, so arms show in side view,
   and Google had no example (3.f2); the invisible head hides other things (3.f1).
5. Lenses and see-through frames draw wrongly with the standard settings (4.f1, 4.f2); thin
   parts flicker unless more pixels are drawn (4.f3); a heavy lighting picture crashed iPhones
   (5.f10).
6. The iPhone camera in web pages: "playsinline" and "muted" (5.f2), inside other apps (5.f11),
   in home-screen web apps (5.f7), inside a shop's frame (5.d8): black or refused, often with no
   error.
7. Download and warm-up: about 15.5 MB before the first face is tracked (5.f1), downloaded again
   for every shop (5.d15), deleted by Safari after 7 days (5.d16), slow first run (6.d2).
8. Heat and battery: the graphics chip at 100% (6.f2), phones slowing when hot (6.d4, 6.p4),
   iPhone Low Power Mode at 30 pictures a second (6.d1).
9. Testing: there is no shared test (7.f1, 2.p3); bugs on phones the makers do not have stay open
   or are closed unfixed (7.f2).
10. In the free glasses projects the most frequent issues are adding frames and fitting the code
    into a website, more than tracking (7.f3).

The design consequences are at the end, in "What this means for our design".
