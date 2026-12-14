"""One-off corrections to docs/research/r6-measurements.md asked by the checker (v2, final
round). Each old text must be found exactly once; otherwise nothing is written. No -I needed."""
import os
import sys

DOC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "docs", "research", "r6-measurements.md")
FIXES = [
    # (4) the 6.5 s gap before the 6x first-glasses screen (section 6)
    ("- Chrome's CPU slowdown: 4x -> 12.9 s, 6x -> 32.4 s from the click (and my click came 17 s and\n"
     "  34 s after the page opened, the button being found that late). One run each.",
     "- Chrome's CPU slowdown: 4x -> 12.9 s, 6x -> 32.4 s from the click (and my click came 17 s and\n"
     "  34 s after the page opened, the button being found that late). One run each. At 6x the screen\n"
     "  recorded before the first glasses screen was 6.5 s earlier (the page hardly redrew): the\n"
     "  glasses appeared somewhere in those 6.5 s, most likely at the end."),
    # (5) Slow 4G includes the demo page's own colour-swatch pictures
    ("  So on Slow 4G a shopper who clicks \"I agree\" as soon as it shows waits about 1.5 minutes\n"
     "  in all; on 3G about 5 minutes. One run each.",
     "  So on Slow 4G a shopper who clicks \"I agree\" as soon as it shows waits about 1.5 minutes\n"
     "  in all; on 3G about 5 minutes. One run each. These totals include about 4 MB of the demo\n"
     "  page's own colour-swatch pictures (two SVG files of about 2 MB each), which a shop page\n"
     "  using Fittingbox would not necessarily carry."),
    # frame size changes between sessions (checker's finding + mine)
    ("  (13.0, 11.0, 9.2 px in the three front runs): its first fit of the face differs per session.",
     "  (13.0, 11.0, 9.2 px in the three front runs): its first fit of the face differs per session.\n"
     "  What changes is the frame's SIZE: the checker measured the lens spacing in the three runs as\n"
     "  92.8, 88.1 and 83.6 px against the head's 70 px eye distance; my head-fixed fit gives 91.0,\n"
     "  86.4 and 81.5 px (1.300, 1.234, 1.164 eye distances; the two differ in method, the pattern\n"
     "  is the same): the same head got glasses about 10% wider in one session than in another."),
    # (1) the WRONG sentence in section 10
    ("of the lag fit, mapping fallbacks, start-up needs a pair of lenses); every control was judged\n"
     "again after them.",
     "of the lag fit, mapping fallbacks, start-up needs a pair of lenses). The controls were judged\n"
     "again after the first four (last full re-analysis 04:16 to 04:20, verdict 04:22); the later\n"
     "edits (mapping fallbacks 05:00 and 05:43, start-up pair rule 05:01, fit from the first glasses\n"
     "on 05:45, no-glasses branch 05:49) were applied to every run only at 06:08 to 06:11, from the\n"
     "saved per-frame results, because the screen pictures had been deleted (section 11); the\n"
     "verdict after that is the same, 17 of 18 (`check_controls-0611.txt`)."),
    # (2) TryLive caveat in the summary
    ("the fast shake, Fittingbox does not; Fittingbox, Warby Parker and TryLive have the smallest\n"
     "turn/nod errors (1.3 to 2.2 px turn),",
     "the fast shake, Fittingbox does not; Fittingbox, Warby Parker and TryLive have the smallest\n"
     "turn/nod errors (1.3 to 2.2 px turn; TryLive's rest on only about 10 s of tracking, turn and\n"
     "nod only, after its 34.6 s loading circle),"),
    # (3) Jeeliz is not "less delay"
    ("   back about 2 frames so the glasses always match it. Others show all 30 frames with less\n"
     "   delay.",
     "   back about 2 frames so the glasses always match it. Auglio, ShopAR, Warby Parker and TryLive\n"
     "   show all 30 frames with less delay (0.7 to 1.7 frames); Jeeliz shows 30 frames with about the\n"
     "   same delay as Fittingbox (2.19 frames)."),
]


def main():
    with open(DOC, encoding="utf-8") as f:
        doc = f.read().replace("\r\n", "\n")
    for old, new in FIXES:
        n = doc.count(old)
        if n != 1:
            print(f"NOT FOUND exactly once ({n}): {old[:70]!r}")
            return 1
        doc = doc.replace(old, new)
    with open(DOC, "w", encoding="utf-8", newline="\n") as f:
        f.write(doc)
    print(f"{len(FIXES)} corrections written")
    return 0


if __name__ == "__main__":
    sys.exit(main())
