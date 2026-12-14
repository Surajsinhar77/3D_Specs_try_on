# r20 (2026-12-11): when did the shop page's offer strip stop? Lists every gap between two
# animation frames longer than LIMIT ms (default 50), with its time after the load event, beside
# the set-up phases (page clock) and the long tasks, so a stop can be matched to a set-up step.
# Usage: C:\Python313\python.exe -I scripts\proto\show_gaps.py RUN [LIMIT] [DIR]
import json
import os
import sys

run = sys.argv[1]
limit = float(sys.argv[2]) if len(sys.argv) > 2 else 50
d = sys.argv[3] if len(sys.argv) > 3 else 'warmup'
base = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'results', 'proto', d, run)
log = json.load(open(os.path.join(base, 'shop-log.json'), encoding='utf-8'))
load = log['nav']['loadEventEnd']
prep = (log['proto'] or {}).get('prep') or {}
pre = log['shop'].get('preload') or {}
print('load event', load)
print('preload', {k: (round(v - load) if isinstance(v, (int, float)) else v) for k, v in pre.items() if k in ('startAt', 'filesAt', 'importAt', 'doneAt')})
print('prep (after load)', {k: round(v - load) for k, v in prep.items() if isinstance(v, (int, float))})
w = prep.get('worker')
if w:
    print('worker (after load)', {k: round(v - load) for k, v in w.items() if isinstance(v, (int, float))}, w.get('ms'))
for f in pre.get('files', []):
    print('  file', f)
click = log['shop'].get('click') or {}
print('click at', round(click.get('at', 0) - load) if click else None)
raf = log['raf']
for a, b in zip(raf, raf[1:]):
    if b - a > limit:
        print(f'  strip gap {b - a:.1f} ms from {a - load:.0f} to {b - load:.0f} ms after load')
for s, dur in log['rec']['longtasks']:
    print(f'  long task {dur} ms at {s - load:.0f} ms after load')
for x in log['rec']['loafs']:
    if x[1] > 100:
        print(f'  long animation frame {x[1]} ms (blocking {x[2]}) at {x[0] - load:.0f} ms after load')
print('gl', [(round(g['at'] - load), g.get('kind'), g.get('what')) for g in log['rec']['gl']])
