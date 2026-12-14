# r20 (2026-12-11), way 3: numbers of the check-small-face runs (results/proto/warmup/checks/NAME.json
# and NAME-run.json), grouped by model and delegate (run names SF-<model>-<delegate>-<k>).
# Eye error = distance in px between an eye centre found and the true eye centre (both eyes of every
# frame where a face was found); the limit of section 2: median at most the current model's + 1 px,
# 90th percentile at most its + 2 px. Writes results/proto/warmup/checks/summary-small-face.json.
# Usage: C:\Python313\python.exe -I scripts\proto\analyze_small_face.py
import json
import os
import statistics

BASE = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'results', 'proto', 'warmup', 'checks')


def med(v):
    v = [x for x in v if x is not None]
    return round(statistics.median(v), 2) if v else None


def p90(v):
    v = sorted(x for x in v if x is not None)
    return round(v[min(len(v) - 1, int(round(0.9 * (len(v) - 1))))], 2) if v else None


groups = {}
for f in sorted(os.listdir(BASE)):
    if not f.startswith('SF-') or f.endswith('-run.json') or not f.endswith('.json'):
        continue
    run = f[:-5]
    d = json.load(open(os.path.join(BASE, f), encoding='utf-8'))
    rr = os.path.join(BASE, f'{run}-run.json')
    validity = json.load(open(rr, encoding='utf-8')).get('validity') if os.path.exists(rr) else 'no run.json'
    key = '-'.join(run.split('-')[1:3])
    groups.setdefault(key, []).append((run, validity, d))

out = {}
for key, items in groups.items():
    valid = [(r, d) for r, v, d in items if v == 'VALID' and not d.get('error')]
    o = {'runs': [r for r, _ in valid], 'not_valid': [(r, v, d.get('error')) for r, v, d in items if not (v == 'VALID' and not d.get('error'))]}
    if valid:
        d0 = valid[0][1]
        o['model_bytes'] = [b for b in d0.get('bytes', []) if b['name'].startswith('/models/')]
        o['setup_ms'] = [d['times']['setup_ms'] for _, d in valid]
        o['warm1_ms'] = [d['times']['warm1_ms'] for _, d in valid]
        o['warm2_ms'] = [d['times']['warm2_ms'] for _, d in valid]
        o['detect_median_ms'] = [d['times'].get('detect_median_ms') for _, d in valid]
        o['longest_task_ms'] = [max([x[1] for x in d.get('longtasks', [])], default=0) for _, d in valid]
        fr = d0['frames']   # the eye positions: from the first valid run (still pictures, same input every run)
        errs = [e for x in fr if x.get('err') for e in x['err']]
        o['frames'] = len(fr)
        o['found'] = sum(1 for x in fr if x.get('found'))
        o['eye_err_median_px'] = med(errs)
        o['eye_err_p90_px'] = p90(errs)
        o['eye_err_max_px'] = max(errs) if errs else None
        o['mid_err_median_px'] = med([x.get('midErr') for x in fr])
        o['eye_dist_ratio_median'] = med([x['eyeDist'] / x['eyeDistTrue'] for x in fr if x.get('eyeDist')])
        o['roll_err_median_abs_deg'] = med([abs(x['rollErrDeg']) for x in fr if x.get('rollErrDeg') is not None])
        o['per_video'] = {}
        for v in sorted(set(x['video'] for x in fr)):
            e = [q for x in fr if x['video'] == v and x.get('err') for q in x['err']]
            o['per_video'][v] = {'frames': sum(1 for x in fr if x['video'] == v), 'found': sum(1 for x in fr if x['video'] == v and x.get('found')),
                                 'eye_err_median_px': med(e), 'eye_err_p90_px': p90(e)}
        # the same frames in every run? (eye positions of run 1 against the others)
        o['runs_agree_px_max'] = max([abs(a - b) for _, d in valid[1:] for x, y in zip(d0['frames'], d['frames']) if x.get('eyes') and y.get('eyes')
                                      for pa, pb in zip(x['eyes'], y['eyes']) for a, b in zip(pa, pb)], default=0)
    out[key] = o
    print(f'== {key}')
    for k, v in o.items():
        print(f'   {k}: {v}')
with open(os.path.join(BASE, 'summary-small-face.json'), 'w', encoding='utf-8') as f:
    json.dump(out, f, indent=1)
print('wrote summary-small-face.json')
