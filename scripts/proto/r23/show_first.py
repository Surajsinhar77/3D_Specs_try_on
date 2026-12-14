# r23 (2026-12-13): the first three worked pictures of each run (face tracker time, drawing time,
# whole picture), to see which part makes the long task at the first live picture.
# Usage: C:\Python313\python.exe scripts\proto\r23\show_first.py RUN [RUN ...]
import json
import os
import sys

BASE = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))), 'results', 'proto', 'r23')
for run in sys.argv[1:]:
    log = json.load(open(os.path.join(BASE, run, 'shop-log.json'), encoding='utf-8'))
    fr = log['frames'][:3]
    print(run, [{k: f.get(k) for k in ('i', 'face_ms', 'hand_ms', 'total_ms', 'face')} for f in fr])
    # draw time is not in the saved frame list; whole minus face minus hand is the rest (snap, code, drawing)
    print('   rest (whole - face - hand) ms:', [round((f.get('total_ms') or 0) - (f.get('face_ms') or 0) - (f.get('hand_ms') or 0), 1) for f in fr])
