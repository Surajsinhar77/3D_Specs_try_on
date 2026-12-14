"""Checker v10: each old text of the corrections list must occur exactly once in its file."""
import sys

R22 = sys.argv[1]
R23 = sys.argv[2]
olds = [
    (R22, "0.24 MB, 9,544 triangles, built in\n  22 s on this laptop)"),
    (R22, "U95 0.9). All inside the card's own uncertainty."),
    (R22, "real photos with a card to about +-2% (a few tenths of a mm of shape error where checked), but this"),
    (R22, "on held-out card #12 the copy's outline lies within 0.31 mm (median) of the rims at its own size."),
    (R22, "503 of 782 rim points within 1 mm, median 0.23 mm,\n  RMS 0.33 mm;"),
    (R22, "583 points within 1 mm, median 0.31 mm, RMS 0.47 mm;"),
    (R22, "then 667 points within 1 mm, median 0.32 mm."),
    (R22, "- Frame masks on plain paper: rims, bridge and arms found (SEEN on all 31)."),
    (R22, "rims, bridge and arms are found wherever they lie on the paper or a plain\nwall;"),
    (R22, "the right edge is under the hand (SEEN)."),
    (R23, "on the worker path about half of the pictures' time doubled in 4 of 12 runs;"),
    (R23, "as a page with no try-on (stalls of 17.0 to 19.2 ms, about one screen frame)"),
    (R23, "(strip stalls 17 to 19 ms)"),
    (R23, "and the picture time came within 2.5 ms of\n  the 33.3 ms budget (once over it at the 90th percentile)"),
    (R23, "in EVERY way there are two stops AFTER the click,"),
    (R23, "New: after the click every way has\ntwo stops while the try-on layer opens"),
    (R23, "The price of the worker: in 4 of 12 runs its face tracker took about 29.5 ms a picture instead of\nabout 15 ms, right at the 33.3 ms budget (cause not proven)."),
    (R23, "**The true size: 6.46 MB on the wire (brotli), 20.3 MB unpacked** (8.05 MB if the host only used\ngzip), with the face part only and the real frame (the frame file itself only 0.05 MB)."),
    (R23, "**5.1 The true download size (the same"),
    (R23, "- The shop page's own HTML and four photos: 805,240 bytes (not counted in the try-on's bytes)"),
    (R23, "load event at 5.7 s, leaves room for about 1.7 MB"),
    (R23, "against 0.41 to 0.45 s in test 1: the\n  first drawing of the real frame (5.4)"),
    (R23, "(both c1 and A1 use the worker; the same split as in test 1, 3.4)"),
    (R23, "**Test 2: does the download finish before the click?** On Fast 4G yes,"),
    (R23, "On Slow 4G NO:"),
    (R23, "**Also new:** the real frame's first drawing stops the page for 0.35 to 0.40 s after the click (the\ncode-made frame: 0.13 to 0.15 s), over the 200 ms limit in every test 2 run."),
    (R23, "- The real frame's placement and look were not judged (its lenses looked milky white, 4.2)"),
    (R23, "two lines in `logs/fetch-log.csv`"),
]
texts = {}
bad = 0
for i, (f, o) in enumerate(olds, 1):
    if f not in texts:
        texts[f] = open(f, encoding="utf-8").read()
    n = texts[f].count(o)
    if n != 1:
        bad += 1
    print(i, n, o[:60].replace("\n", " | "))
print("not exactly once:", bad)
