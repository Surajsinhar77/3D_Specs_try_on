# r20 (2026-12-11): judge the warm-up test runs against the limits written at 22:47 (section 2 of
# docs/research/r20-test-warmup-without-freeze.md). Reads results/proto/warmup/RUN/summary.json of
# every run in a list (made by analyze_preload.py --dir warmup), groups them by mode + extra + click
# time, prints the numbers and PASS/FAIL per limit, and writes results/proto/warmup/judged-<list>.json.
# Usage: C:\Python313\python.exe -I scripts\proto\judge_warmup.py scripts\proto\lists\warmup-judged.txt
import json
import os
import statistics
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BASE = os.path.join(PROJECT, 'results', 'proto', 'warmup')
LISTS = sys.argv[1:]   # several lists: their runs are judged together (e.g. a later list against the first list's A runs)
LIST = LISTS[0]
NAMES = {'A': 'A (today)', 'B': 'B (r19 preload)', 'W': 'W (worker, graphics chip)', 'W+fdel=CPU;hdel=CPU': 'Wc (worker, processor)',
         'B+fdel=CPU;hdel=CPU': 'Bc (B on the processor, no worker)', 'I': 'I (B started on a sign of interest)',
         'J+fdel=CPU;hdel=CPU': 'Jc (sign of interest + worker on the processor)', 'J': 'J (sign of interest + worker, graphics chip)',
         'I+fdel=CPU;hdel=CPU': 'Ic (sign of interest + processor on the page, no worker)',
         'W+fdel=CPU;hdel=CPU;catchup=1': 'Wck (Wc + no dropped camera pictures)', 'J+fdel=CPU;hdel=CPU;catchup=1': 'Jck (Jc + no dropped camera pictures)'}


def med(v):
    v = [x for x in v if x is not None]
    return round(statistics.median(v), 1) if v else None


runs = []
for lst in LISTS:
    for line in open(lst, encoding='utf-8'):
        line = line.strip()
        if line and not line.startswith('#'):
            runs.append([x for x in line.split() if x.startswith('run=')][0][4:])
groups, missing, invalid = {}, [], []
for r in runs:
    f = os.path.join(BASE, r, 'summary.json')
    if not os.path.exists(f):
        missing.append(r)
        continue
    s = json.load(open(f, encoding='utf-8'))
    if s['validity'] != 'VALID':
        invalid.append((r, s['validity'], s.get('notes')))
        continue
    key = s['mode'] + (f"+{s['extra']}" if s.get('extra') else '')
    groups.setdefault((key, s['clickAtMs']), []).append(s)

out = {'list': LIST, 'missing': missing, 'invalid_or_failed': invalid, 'cases': {}}
A = {c: med([(s.get('tryon_8s') or {}).get('pictures_per_s') for s in groups.get(('A', c), [])]) for c in (30000, 2000)}
At = {c: med([(s.get('tryon_8s') or {}).get('total_ms_median') for s in groups.get(('A', c), [])]) for c in (30000, 2000)}
Ag = {c: med([s.get('click_to_first_glasses_ms') for s in groups.get(('A', c), [])]) for c in (30000, 2000)}
order = ['A', 'B', 'W', 'W+fdel=CPU;hdel=CPU', 'B+fdel=CPU;hdel=CPU', 'I', 'J+fdel=CPU;hdel=CPU', 'J', 'I+fdel=CPU;hdel=CPU',
         'W+fdel=CPU;hdel=CPU;catchup=1', 'J+fdel=CPU;hdel=CPU;catchup=1']
for click in (30000, 2000):
    for key in order:
        ss = groups.get((key, click))
        if not ss:
            continue
        name = f"{NAMES.get(key, key)} @ {click // 1000} s"
        c = {'runs': [s['run'] for s in ss], 'n': len(ss)}
        g = [s.get('click_to_first_glasses_ms') for s in ss]
        c['click_to_glasses_ms'] = g
        c['click_to_glasses_median_ms'] = med(g)
        c['click_handled_ms'] = [s.get('click_handler_delay_ms') for s in ss]
        interest = key.startswith('I') or key.startswith('J')
        if click == 30000:
            win = 'shop_interest_to_click' if interest else 'shop_window'
            c['L2_window'] = win
            c['L2a_longest_task_ms'] = [(s.get(win) or {}).get('longest_task_ms') for s in ss]
            c['L2b_strip_longest_stop_ms'] = [(s.get(win) or {}).get('anim_longest_gap_ms') for s in ss]
            c['L2c_wishlist_max_ms'] = [(s.get(win) or {}).get('probe_sent_to_frame_max_ms') for s in ss]
            c['shop_window_load_to_click_minus_5s'] = {'longest_task_ms': [(s.get('shop_window') or {}).get('longest_task_ms') for s in ss],
                                                       'strip_longest_stop_ms': [(s.get('shop_window') or {}).get('anim_longest_gap_ms') for s in ss],
                                                       'wishlist_max_ms': [(s.get('shop_window') or {}).get('probe_sent_to_frame_max_ms') for s in ss]}
            ok = lambda v: v is None or v <= 200
            c['L2'] = 'PASS' if all(ok(v) for k in ('L2a_longest_task_ms', 'L2b_strip_longest_stop_ms', 'L2c_wishlist_max_ms') for v in c[k]) and all(ok(v) for v in c['click_handled_ms']) else 'FAIL'
            c['L3'] = 'PASS' if c['click_to_glasses_median_ms'] is not None and c['click_to_glasses_median_ms'] <= 1500 and all(v is not None and v <= 2000 for v in g) else 'FAIL'
        else:
            c['L2d'] = 'PASS' if all(v is not None and v <= 200 for v in c['click_handled_ms']) else 'FAIL'
            c['shop_load_to_click'] = {'longest_task_ms': [(s.get('shop_until_click') or {}).get('longest_task_ms') for s in ss],
                                       'strip_longest_stop_ms': [(s.get('shop_until_click') or {}).get('anim_longest_gap_ms') for s in ss]}
            c['L4a'] = 'PASS' if c['click_to_glasses_median_ms'] is not None and Ag[2000] is not None and c['click_to_glasses_median_ms'] <= Ag[2000] + 300 else 'FAIL'
            c['L4b'] = 'PASS' if c['click_to_glasses_median_ms'] is not None and c['click_to_glasses_median_ms'] <= 1500 else 'FAIL'
        c['shop_click_to_glasses_strip_longest_stop_ms'] = [(s.get('shop_click_to_glasses') or {}).get('anim_longest_gap_ms') for s in ss]
        if interest:
            c['interest_lead_before_click_ms'] = [(s.get('interest') or {}).get('lead_before_click_ms') for s in ss]
        c['L1'] = 'PASS' if all(s.get('camera_requests_before_click') == 0 and s.get('device_lists_before_click') == 0 and s.get('camera_requests_total') == 1 for s in ss) else 'FAIL'
        fps = [(s.get('tryon_8s') or {}).get('pictures_per_s') for s in ss]
        tot = [(s.get('tryon_8s') or {}).get('total_ms_median') for s in ss]
        gap = [(s.get('tryon_8s') or {}).get('longest_gap_ms') for s in ss]
        c['tryon_pictures_per_s'], c['tryon_total_ms'], c['tryon_longest_gap_ms'] = fps, tot, gap
        c['tryon_face_ms'] = [(s.get('tryon_8s') or {}).get('face_ms_median') for s in ss]
        c['tryon_hand_ms'] = [(s.get('tryon_8s') or {}).get('hand_ms_median') for s in ss]
        if A[click] and At[click]:
            c['L5_fps_share_of_A'] = round(med(fps) / A[click], 3) if med(fps) else None
            c['L5_total_share_of_A'] = round(med(tot) / At[click], 3) if med(tot) else None
            c['L5'] = 'PASS' if c['L5_fps_share_of_A'] is not None and c['L5_fps_share_of_A'] >= 0.85 and c['L5_total_share_of_A'] <= 1.15 and all(v is not None and v <= 500 for v in gap) else 'FAIL'
        c['L6'] = 'PASS' if all(len(s.get('page_errors') or []) == 0 and s.get('webgl_lost') == 0 and (s.get('loop_errors') or 0) == 0 and s.get('tryon_status') == 'running' for s in ss) else 'FAIL'
        c['preload_ms'] = [s.get('preload_duration_ms') for s in ss]
        c['worker_ms'] = [s.get('worker_ms') for s in ss]
        c['bytes_before_click'] = [s.get('bytes_before_click') for s in ss]
        c['chrome_mem_ws_MB'] = [(s.get('chrome_mem_before_click') or {}).get('workingSetMB') for s in ss]
        c['chrome_mem_private_MB'] = [(s.get('chrome_mem_before_click') or {}).get('privateMB') for s in ss]
        c['machine_busy_before_pct'] = [s.get('machine_busy_before_pct') for s in ss]
        c['machine_busy_median_pct'] = [s.get('machine_busy_median_pct') for s in ss]
        c['machine_busy_max_pct'] = [s.get('machine_busy_max_pct') for s in ss]
        out['cases'][name] = c
        print(f'== {name}: {len(ss)} runs')
        for k, v in c.items():
            if k not in ('runs', 'n'):
                print(f'   {k}: {v}')
print('missing', missing)
print('invalid or failed', invalid)
name = '+'.join(os.path.splitext(os.path.basename(x))[0] for x in LISTS)
with open(os.path.join(BASE, f'judged-{name}.json'), 'w', encoding='utf-8') as f:
    json.dump(out, f, indent=1)
print('wrote', os.path.join(BASE, f'judged-{name}.json'))
