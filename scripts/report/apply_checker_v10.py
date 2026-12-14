"""Apply checker v10's 25 corrections (docs/09 round 7, "Corrections to make") to r22's and r23's
research files. Every old text must be found exactly once in its file (whitespace between words may
differ), or nothing is written. A dated note is added under each file's Status line.
Usage: python apply_checker_v10.py PROJECT_DIR HH:MM"""
import re
import sys

proj, now = sys.argv[1], sys.argv[2]
R22 = proj + r'\docs\research\r22-real-frame-test.md'
R23 = proj + r'\docs\research\r23-page-stop-and-slow-network.md'


def pat(old):
    return re.compile(r'\s+'.join(re.escape(p) for p in re.split(r'\s+', old.strip())))


def apply(text, pairs, name):
    for old, new in pairs:
        hits = list(pat(old).finditer(text))
        if len(hits) != 1:
            raise SystemExit(f'{name}: FOUND {len(hits)}x, nothing written: {old[:70]}')
        m = hits[0]
        text = text[:m.start()] + new + text[m.end():]
    return text


r22_pairs = [
    ('0.24 MB, 9,544 triangles, built in 22 s on this laptop)',
     '0.24 MB, 9,544 triangles, built in 22 s of computing on this laptop after the inputs set by eye,\n  which took minutes of work and were not timed)'),
    ("U95 0.9). All inside the card's own uncertainty.",
     "U95 0.9). All inside the card's own uncertainty. Lens width and bridge are one check, not two: both\n  come from the one stretch fitted along the lens line (1.0221)."),
    ('real photos with a card to about +-2% (a few tenths of a mm of shape error where checked), but this',
     "real photos with a card: its sizes agree with a second card photo (#12) within that check's own 95%\n  uncertainty (about 2% small, U95 3.6%), and at the copy's own size 583 of 845 rim points (69%) on\n  card #12 lie within 1 mm of the copy's outline (median 0.31 mm among those 583); but this"),
    ("on held-out card #12 the copy's outline lies within 0.31 mm (median) of the rims at its own size.",
     "on held-out card #12, at the copy's own size, 583 of 845 rim points (69%) lie within 1 mm of the\n  copy's outline, median 0.31 mm among those 583 (card size assumed)."),
    ('503 of 782 rim points within 1 mm, median 0.23 mm, RMS 0.33 mm;',
     '503 of 782 rim points within 1 mm, median 0.23 mm and RMS 0.33 mm among those 503;'),
    ('583 points within 1 mm, median 0.31 mm, RMS 0.47 mm;',
     '583 of 845 points within 1 mm, median 0.31 mm and RMS 0.47 mm among those 583;'),
    ('then 667 points within 1 mm, median 0.32 mm.',
     'then 667 of 845 points within 1 mm, median 0.32 mm among those 667.'),
    ('- Frame masks on plain paper: rims, bridge and arms found (SEEN on all 31).',
     '- Frame masks on plain paper: rims, bridge and arms found in most photos (SEEN on all 31); in\n  some, most of a rim lying on the paper is not in the mask (checker v10: #4 at full size; #17, #25,\n  #30 at thumbnail size).'),
    ('rims, bridge and arms are found wherever they lie on the paper or a plain wall;',
     'rims, bridge and arms are found on the paper or a plain wall in most photos (checker v10: most of a\n  rim on the paper is missing in #4, and at thumbnail size in #17, #25, #30);'),
    ('the right edge is under the hand (SEEN).',
     "the right edge is under the hand (SEEN), except about 20 rows above the right lens (found by checker\n  v10, not used here; with this file's scale they give a card width of 86.2 mm against the assumed\n  85.60, +0.7%)."),
]

r23_pairs = [
    ("on the worker path about half of the pictures' time doubled in 4 of 12 runs;",
     'on the worker path the median picture time about doubled (16.8 to 17.7 ms to 30.6 to 31.2 ms) in 4\n  of 12 runs;'),
    ('as a page with no try-on (stalls of 17.0 to 19.2 ms, about one screen frame)',
     "as r20's page with no try-on (stalls of 17.0 to 19.2 ms here, about one screen frame; r20's A: 17.8\n  to 18.5 ms, not re-run in r23)"),
    ('(strip stalls 17 to 19 ms)',
     "(strip stalls 17 to 19 ms; r20's page with no try-on 17.8 to 18.5 ms, not re-run here)"),
    ('and the picture time came within 2.5 ms of the 33.3 ms budget (once over it at the 90th percentile)',
     'and the median picture time came within 2.1 to 2.7 ms of the 33.3 ms budget (90th percentile 33.3\n  ms in T1-c1-2-2 and 35.8 ms, over it, in T1-c2-2-2)'),
    ('in EVERY way there are two stops AFTER the click,',
     'in EVERY way there are at least two stops AFTER the click (three in (a): its warm-up of 89 to 130\n  ms comes first),'),
    ('New: after the click every way has two stops while the try-on layer opens',
     'New: after the click every way has at least two stops while the try-on layer opens ((a) has three)'),
    ('The price of the worker: in 4 of 12 runs its face tracker took about 29.5 ms a picture instead of about 15 ms, right at the 33.3 ms budget (cause not proven).',
     'The price of the worker: in 4 of 12 runs its face tracker took about 29.5 ms a picture instead of\nabout 15 ms, and the whole picture 30.6 to 31.2 ms (median), 2.1 to 2.7 ms under the 33.3 ms budget.\nIn test 2, with the real frame drawn, this slow path came in 22 of 36 runs: whole picture median 31.7\nto 33.0 ms (0.3 to 1.6 ms under the budget) and 90th percentile over it in all 22 (34.6 to 36.1 ms).\nCause not proven.'),
    ('**The true size: 6.46 MB on the wire (brotli), 20.3 MB unpacked** (8.05 MB if the host only used gzip), with the face part only and the real frame (the frame file itself only 0.05 MB).',
     "**The measured size of version 1's try-on files: 6.46 MB on the wire (brotli), 20.3 MB unpacked**\n(about 8.0 MB if the host only used gzip), with the face part only and r22's one small frame (its file\n0.05 MB on the wire, 0.24 MB unpacked; D10 allows a frame file of up to 3 MB, which was not tested)."),
    ('**5.1 The true download size (the same', '**5.1 The measured download size (the same'),
    ("- The shop page's own HTML and four photos: 805,240 bytes (not counted in the try-on's bytes)",
     "- The shop page's own HTML, its script shop.js (4,150 bytes; it holds the background-download code)\n  and four photos: 805,240 bytes on the wire (not counted in the try-on's bytes)"),
    ('load event at 5.7 s, leaves room for about 1.7 MB',
     'load event at 5.7 s, leaves room for at most about 1.7 MB (transfer alone; the 562.5 ms per request\n  and the set-up after the download leave less)'),
    ('against 0.41 to 0.45 s in test 1: the first drawing of the real frame (5.4)',
     "against 0.41 to 0.45 s in test 1, mostly from the longer first drawing (351 to 381 ms in these runs\n  against 127 to 147 ms; that the real frame causes it is JUDGEMENT, 4.2: no run drew the code-made\n  frame under test 2's settings) (5.4)"),
    ('(both c1 and A1 use the worker; the same split as in test 1, 3.4)',
     '(both c1 and A1 use the worker; the same two groups as in test 1, 3.4, but the slow group came more\n  often, 22 of 36 runs against 4 of 12 worker runs in test 1, and its 90th percentile was over 33.3 ms\n  in all 22: 34.6 to 36.1 ms)'),
    ('**Test 2: does the download finish before the click?** On Fast 4G yes,',
     "**Test 2: does the download finish before the click?** On Chrome's simulated Fast 4G yes,"),
    ('On Slow 4G NO:', 'On the simulated Slow 4G NO:'),
    ('**Also new:** the real frame\'s first drawing stops the page for 0.35 to 0.40 s after the click (the code-made frame: 0.13 to 0.15 s), over the 200 ms limit in every test 2 run.',
     "**Also new:** with the real frame, the first drawing stops the page for 0.35 to 0.40 s after the\nclick (with the code-made frame in test 1, way c1: 0.13 to 0.15 s), over the 200 ms limit in every\ntest 2 run; that the frame's see-through lenses cause the difference is JUDGEMENT (4.2), not isolated\nby a test."),
    ("- The real frame's placement and look were not judged (its lenses looked milky white, 4.2)",
     "- The real frame's placement and look were not judged (its lenses looked milky white, 4.2)\n- Only one real frame file was tested, and it is small (50,055 bytes on the wire, 240,900 unpacked).\n  D10 allows a frame file of up to 3 MB; a catalogue frame near that size would add up to about 3 MB\n  to the 6.46 MB (less after packing): not measured"),
    ('two lines in `logs/fetch-log.csv`',
     'three lines in `logs/fetch-log.csv` (one for the moved-page stub, deleted)'),
]

note = (f"\n\nChecked by checker v10 (docs/09 round 7). Its corrections for this file were applied by the lead at\n"
        f"{now} with `scripts/report/apply_checker_v10.py`.")
for path, pairs, name in ((R22, r22_pairs, 'r22'), (R23, r23_pairs, 'r23')):
    text = open(path, encoding='utf-8').read()
    text = apply(text, pairs, name)
    m = re.search(r'(?m)^Status:.*$', text)
    end = text.find('\n\n', m.end())
    text = text[:end] + note + text[end:]
    open(path, 'w', encoding='utf-8').write(text)
    print(f'{name}: applied {len(pairs)} replacements')
