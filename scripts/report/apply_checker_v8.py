"""Apply checker v8's corrections (docs/09 round 5) to the report, 2026-12-12.

Replaces section 8e (from its heading to "## 9.") with the corrected text in
work/section-8e-corrected.md, and the S.3 bullet, the S.4 bullet and the 8.54
sentence with checker v8's corrected wording. Each old text must occur exactly once.
Usage: C:\\Python313\\python.exe apply_checker_v8.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REPORT = ROOT / "docs" / "07-LIVE-3D-GLASSES-TRY-ON-RESEARCH-REPORT.md"
NEW_8E = ROOT / "work" / "section-8e-corrected.md"

S3_OLD = """- First glasses in under 1.5 s and under 5 MB (target, 10.1). With the AI prepared on the processor
  before the click, our prototype's first glasses came 0.43 to 0.54 s after "Try on" on this laptop
  without freezing the shop page (8.59); the 5 MB target is not met (about 13.7 MB compressed, 8.58).
"""
S3_NEW = """- First glasses in under 1.5 s and under 5 MB (target, 10.1). On this laptop, with the files from
  its own disk and the AI prepared on the processor when the page opened (Bc on the page, Wck in a
  worker), our prototype's first glasses came 0.43 to 0.54 s after "Try on", with no stop of the shop
  page over the 200 ms limit (8.59); the price is a slower picture (8.62). The 5 MB target is not met
  (about 13.7 MB compressed, 8.58).
"""

S4_OLD = """- Our start time (this laptop, files from its own disk, section 8e): nothing prepared before the
  click, first glasses 4.2 to 4.8 s after "Try on" (8.56). The owner's idea, the AI prepared in the
  background before the click: 0.42 to 0.48 s, but on the graphics chip the shop page froze about
  2 s (8.57, 8.58). Prepared on the processor: 0.43 to 0.54 s and no freeze; the cost is the hand
  tracker at 23 to 32 ms instead of 16 to 19 ms, each picture 27 to 44 ms instead of 22 to 30 ms,
  still about 25 to 30 pictures a second (8.59, 8.62).
"""
S4_NEW = """- Our start time (this laptop, files from its own disk, section 8e): nothing prepared before the
  click, first glasses 4.2 to 4.8 s after "Try on" (8.56). The owner's idea, the AI prepared in the
  background before the click: 0.42 to 0.48 s when the click came after the preparation had finished
  (2.5 to 3.0 s for a click 2 s after the page opened), but on the graphics chip the shop page froze
  twice for about 2 s (8.57, 8.58). Prepared on the processor when the page opened (Bc, Wck): 0.43 to
  0.54 s and no stop of the shop page over 200 ms; the cost is the hand tracker at 23 to 32 ms
  instead of 16 to 19 ms and each picture's work 27 to 44 ms instead of 22 to 30 ms (over r20's own
  limit of at most 15% slower), still about 24 to 30 pictures a second (8.59, 8.62).
"""

S854_OLD = """  DeepAR ShopAR 6.6 MB. Our prototype: about 27 MB; its start time was measured later, in section 8e
  (4.2 to 4.8 s with nothing prepared; 0.43 to 0.54 s with the AI prepared on the processor before
  the click). Our target: first glasses under 1.5 s, under 5 MB
"""
S854_NEW = """  DeepAR ShopAR 6.6 MB. Our prototype: about 27 MB; its start time was measured later, in section 8e,
  with the files from this laptop's own disk, not over the internet as Fittingbox's (4.2 to 4.8 s
  with nothing prepared; 0.43 to 0.54 s with the AI prepared on the processor when the page opened,
  modes Bc and Wck). Our target: first glasses under 1.5 s, under 5 MB
"""


def main():
    text = REPORT.read_text(encoding="utf-8")
    for old, new, name in ((S3_OLD, S3_NEW, "S.3"), (S4_OLD, S4_NEW, "S.4"),
                           (S854_OLD, S854_NEW, "8.54")):
        n = text.count(old)
        if n != 1:
            print(f"{name}: found {n} times, nothing written")
            return 1
        text = text.replace(old, new)
    start = text.find("### 8e. Preparing the AI before the click")
    end = text.find("## 9. Who to target first")
    if start < 0 or end < 0 or end < start or text.count("### 8e. ") != 1:
        print("section 8e markers not found once, nothing written")
        return 1
    new8e = NEW_8E.read_text(encoding="utf-8").rstrip("\n") + "\n\n"
    text = text[:start] + new8e + text[end:]
    REPORT.write_text(text, encoding="utf-8", newline="\n")
    print("applied S.3, S.4, 8.54 and section 8e;", f"{REPORT.stat().st_size:,} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
