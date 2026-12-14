# checker v7: in V31-J10z, per event: frame of truth close, first "away" (pull) frame, first HELD frame.
import csv, os
BASE = os.path.join(os.path.dirname(__file__), '..', '..', 'results', 'proto', 'gesture-tryon', 'V31-J10z', 'frames.csv')
rows = list(csv.DictReader(open(BASE)))
ev = {}
for r in rows:
    e = r['truth_event']
    if not e or e in ('0', '-1', ''):
        continue
    ev.setdefault(e, []).append(r)
phases_seen = sorted({r['truth_phase'] for r in rows})
print('phases:', phases_seen)
for e, rs in sorted(ev.items(), key=lambda x: int(float(x[0]))):
    first = {}
    for r in rs:
        ph = r['truth_phase']
        if ph not in first:
            first[ph] = int(r['code']) if r['code'] not in ('', None) else int(r['i'])
    held = [int(r['code']) for r in rs if r['state'] == 'HELD' and r['code'] not in ('', None)]
    print('event', e, 'phase starts (frame code):', first, '| first HELD frame:', held[0] if held else None)
