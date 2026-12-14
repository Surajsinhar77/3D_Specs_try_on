"""Sort the owner's capture photos of 2026-12-12/13 by what each photo REALLY shows (the step names
in the file names were often wrong). The view of each photo was judged by the lead by eye, from
overview sheets of every photo and larger views of the doubtful ones (JUDGEMENT, not measured).
Copies (never moves) each photo into results/frame-capture/sorted/<view>/<session>_<file> and writes
results/frame-capture/sorted/index.csv. Usage: python sort_photos.py"""
import csv
import os
import shutil

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'results', 'frame-capture')
ROOT = os.path.normpath(ROOT)
OUT = os.path.join(ROOT, 'sorted')


def r(a, b):
    return list(range(a, b + 1))


# view -> (what it is good for, {session: [photo numbers]}, note)
PLAN = {
    '1-background-paper-only': ('compare against: the paper with no glasses',
                                {'20261213-001931': [1], '20261213-001028': [1, 11], '20261213-001551': [1]},
                                'white paper only'),
    '2-front': ('3D build: rim and lens shape, front width',
                {'20261213-001931': [2, 3, 4]},
                'lenses facing the camera, white paper behind'),
    '2b-front-hand-behind': ('3D build, second choice: fingers are behind part of the frame',
                             {'20261213-001931': [7, 8]},
                             'front view, an open hand on the paper behind the frame'),
    '3-back-inside': ('3D build: nose pads and the inside of the front',
                      {'20261213-001931': [11, 12]},
                      'inside of the frame toward the camera, arms coming toward the camera'),
    '4-edge-top-or-bottom': ('3D build: the front seen edge-on (its curve and depth), arm spread',
                             {'20261213-001931': [6, 9, 10]},
                             'lenses seen edge-on; whether from above or below is not certain'),
    '5-three-quarter': ('3D build and checking: in-between angles',
                        {'20261213-001931': [5, 14, 15]},
                        'front turned part way, one arm toward the camera'),
    '6-side-approx': ('3D build: arm length and bend (only roughly side-on; no exact side view)',
                      {'20261213-001931': [21, 23]},
                      'nearest to side views; the arm is not fully left-right'),
    '7-other-angles': ('checking the 3D copy from views it was not built from',
                       {'20261213-001931': r(13, 13) + r(16, 20) + [22] + r(24, 32)},
                       'turned during the all-round step, white paper behind'),
    '8-small-on-paper': ('extra, low detail: glasses small and partly off the paper',
                         {'20261213-001028': r(2, 10)},
                         'first try with the paper, far from the camera'),
    '9-held-no-paper': ('not for the 3D build (face and room behind the thin frame); extra angles only',
                        {'20261212-235835': r(1, 41)},
                        'glasses held in front of the face'),
    '10-worn-on-face': ('later: the real glasses on the real face, to compare the virtual copy with',
                        {'20261212-235835': r(42, 71)},
                        'wearing the glasses, head turning'),
    '11-hand-with-real-glasses': ('later: real hand interaction with real glasses (touch, take off, push up)',
                                  {'20261212-235835': r(72, 80)},
                                  'hand touching, taking off and pushing up the worn glasses'),
    '12-arm-numbers-not-readable': ('NOT usable: the printed size numbers cannot be read',
                                    {'20261213-001931': [33, 34, 35]},
                                    'arm inside not toward the camera and too far; the owner must read and type the numbers'),
    '13-no-glasses-in-view': ('NOT usable: no glasses in the picture',
                              {'20261213-001551': r(2, 12)},
                              'face only'),
    '14-size-card-front-on': ('real size: bank card (ISO ID-1, 85.60 x 53.98 mm, assumed, not measured) held flat right behind the front of the glasses, whole card visible',
                              {'20261213-003555': [9, 10, 12]},
                              'best 009; in 010 and 012 fingers cover part of the card edge; face and room behind, no paper'),
    '15-size-card-other': ('size, second choice: card visible but the glasses folded, tilted or not front-on',
                           {'20261213-003555': [2, 3, 4, 5, 6, 7, 8, 11] + r(13, 21)},
                           'card and glasses together in one hand'),
}
PLAN['1-background-paper-only'][1]['20261213-003555'] = [1]

os.makedirs(OUT, exist_ok=True)
rows, copied, missing = [], 0, []
for view, (use, sessions, note) in PLAN.items():
    vdir = os.path.join(OUT, view)
    os.makedirs(vdir, exist_ok=True)
    for session, numbers in sessions.items():
        sdir = os.path.join(ROOT, session)
        names = {int(f[:3]): f for f in os.listdir(sdir) if f.endswith('.jpg') and f[:3].isdigit()}
        for n in numbers:
            if n not in names:
                missing.append(f'{session} #{n}')
                continue
            src = os.path.join(sdir, names[n])
            dst = os.path.join(vdir, f'{session}_{names[n]}')
            shutil.copy2(src, dst)
            copied += 1
            rows.append({'view': view, 'session': session, 'file': names[n], 'copy': os.path.relpath(dst, ROOT),
                         'good_for': use, 'note': note, 'judged_by': 'lead, by eye (judgement)'})

with open(os.path.join(OUT, 'index.csv'), 'w', newline='', encoding='utf-8') as fh:
    w = csv.DictWriter(fh, fieldnames=['view', 'session', 'file', 'copy', 'good_for', 'note', 'judged_by'])
    w.writeheader()
    w.writerows(rows)

total = sum(1 for s in os.listdir(ROOT) if s[:8].isdigit()
            for f in os.listdir(os.path.join(ROOT, s)) if f.endswith('.jpg') and f[:3].isdigit())
print(f'copied {copied} photos into {OUT}; photos in all sessions: {total}; missing: {missing or "none"}')
for view, (use, sessions, note) in PLAN.items():
    print(f'  {view}: {sum(len(v) for v in sessions.values())}')
