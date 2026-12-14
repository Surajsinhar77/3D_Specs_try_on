# r23 (2026-12-13): judge the r23 runs against the limits written at 01:58 (section 1.5 of
# docs/research/r23-page-stop-and-slow-network.md). Reads results/proto/r23/RUN/summary.json (made
# by analyze_r23.py) of every run in the lists, groups them by case (the run name without its round
# number), and checks EVERY run against every limit (a case passes a limit only if all its runs do).
# Usage: C:\Python313\python.exe scripts\proto\r23\judge_r23.py --test 1 LIST [LIST ...]
#        C:\Python313\python.exe scripts\proto\r23\judge_r23.py --test 2 LIST [LIST ...]
# Writes results/proto/r23/judged-t<N>-<lists>.json and prints the numbers and PASS/FAIL per case.
import json
import os
import statistics
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
BASE = os.path.join(PROJECT, 'results', 'proto', 'r23')


def med(v):
    v = [x for x in v if x is not None]
    return round(statistics.median(v), 1) if v else None


def g(d, *keys):
    for k in keys:
        if not isinstance(d, dict):
            return None
        d = d.get(k)
    return d


def le(v, lim):
    return v is not None and v <= lim


def judge_t1(s):
    """One test-1 run: every limit of 1.5."""
    probe = 'probe_window' in s
    r = {
        'click_to_glasses_ms': s.get('click_to_first_glasses_ms'),
        'longtasks_before_click_ms': [d for _, d in g(s, 'before_click', 'longtasks') or []],
        'longtasks_click_to_glasses_ms': [d for _, d in g(s, 'click_to_glasses', 'longtasks') or []],
        'longtasks_after_glasses_8s_ms': [d for _, d in g(s, 'after_glasses_8s', 'longtasks') or []],
        'longest_task_whole_run_ms': s.get('longest_task_whole_run_ms'),
        'strip_gap_before_click_ms': g(s, 'before_click', 'anim_longest_gap_ms'),
        'strip_gap_click_to_glasses_ms': g(s, 'click_to_glasses', 'anim_longest_gap_ms'),
        'strip_gap_after_glasses_ms': g(s, 'after_glasses_8s', 'anim_longest_gap_ms'),
        'wishlist_max_ms': g(s, 'probe_window', 'probe_sent_to_frame_max_ms') if probe else None,
        'wishlist_median_ms': g(s, 'probe_window', 'probe_sent_to_frame_median_ms') if probe else None,
        'click_handled_ms': s.get('click_handler_delay_ms'),
        'pictures_8s': g(s, 'tryon_8s', 'pictures'), 'pictures_per_s': g(s, 'tryon_8s', 'pictures_per_s'),
        'whole_picture_median_ms': g(s, 'tryon_8s', 'total_ms_median'), 'whole_picture_p90_ms': g(s, 'tryon_8s', 'total_ms_p90'),
        'face_ms_median': g(s, 'tryon_8s', 'face_ms_median'), 'picture_gap_max_ms': g(s, 'tryon_8s', 'longest_gap_ms'),
        'camera_requests_before_click': s.get('camera_requests_before_click'), 'device_lists_before_click': s.get('device_lists_before_click'),
        'camera_requests_total': s.get('camera_requests_total'),
        'split': s.get('split'), 'worker_ms': s.get('worker_ms'), 'preload_state_at_click': s.get('preload_state_at_click'),
        'chrome_mem_ws_MB': g(s, 'chrome_mem_before_click', 'workingSetMB'), 'chrome_mem_private_MB': g(s, 'chrome_mem_before_click', 'privateMB'),
        'machine_busy': [s.get('machine_busy_before_pct'), s.get('machine_busy_median_pct'), s.get('machine_busy_max_pct')],
    }
    r['L1'] = r['camera_requests_before_click'] == 0 and r['device_lists_before_click'] == 0 and r['camera_requests_total'] == 1
    r['L2'] = (le(r['longest_task_whole_run_ms'], 200) and le(r['strip_gap_before_click_ms'], 200) and le(r['strip_gap_click_to_glasses_ms'], 200)
               and le(r['strip_gap_after_glasses_ms'], 200) and (not probe or le(r['wishlist_max_ms'], 200)) and le(r['click_handled_ms'], 200)
               and le(r['picture_gap_max_ms'], 200))
    # reported only (the limit L2 above is unchanged): which part of L2 fails, before or after the click
    r['L2_part_before_click'] = (max(r['longtasks_before_click_ms'], default=0) <= 200 and le(r['strip_gap_before_click_ms'], 200)
                                 and (not probe or le(r['wishlist_max_ms'], 200)) and le(r['click_handled_ms'], 200))
    r['L2_part_after_click'] = (max(r['longtasks_click_to_glasses_ms'] + r['longtasks_after_glasses_8s_ms'], default=0) <= 200
                                and le(r['strip_gap_click_to_glasses_ms'], 200) and le(r['strip_gap_after_glasses_ms'], 200) and le(r['picture_gap_max_ms'], 200))
    r['L3'] = le(r['click_to_glasses_ms'], 1500)
    r['L4'] = (r['pictures_8s'] or 0) >= 238 and le(r['whole_picture_median_ms'], 33.3)
    r['L6'] = len(s.get('page_errors') or []) == 0 and s.get('webgl_lost') == 0 and (s.get('loop_errors') or 0) == 0 and s.get('tryon_status') == 'running'
    r['G1'] = len(r['longtasks_before_click_ms']) == 0 and le(r['strip_gap_before_click_ms'], 50)
    return r


def judge_t2(s):
    """One test-2 run: the limits N1 to N4 of 1.5."""
    click = s.get('click_page_ms')
    fg = s.get('page_open_to_first_glasses_ms')
    r = {
        'net': s.get('net'), 'click_page_ms': click, 'load_event_ms': s.get('load_event_ms'),
        'preload_done_before_click': s.get('preload_done_before_click'), 'preload_done_page_ms': s.get('preload_done_page_ms'),
        'click_to_glasses_ms': s.get('click_to_first_glasses_ms'), 'page_open_to_glasses_ms': fg,
        'bytes_before_click': s.get('bytes_before_click'), 'bytes_by_first_glasses': s.get('bytes_by_first_glasses'),
        'bytes_whole_run': s.get('bytes_whole_run'), 'server': s.get('server'),
        'longtasks_all_ms': [d for _, d in s.get('longtasks_all') or []], 'longest_task_whole_run_ms': s.get('longest_task_whole_run_ms'),
        'camera_requests_before_click': s.get('camera_requests_before_click'), 'throttle_check': s.get('throttle_check'),
        'frame_load': s.get('frame_load'), 'split': s.get('split'), 'worker_resources_seen': s.get('worker_resources_seen'),
        'pictures_8s': g(s, 'tryon_8s', 'pictures'), 'whole_picture_median_ms': g(s, 'tryon_8s', 'total_ms_median'),
        'machine_busy': [s.get('machine_busy_before_pct'), s.get('machine_busy_median_pct'), s.get('machine_busy_max_pct')],
    }
    r['N1'] = g(r, 'bytes_by_first_glasses', 'tryon_wire') is not None and r['bytes_by_first_glasses']['tryon_wire'] < 5_000_000
    r['N2'] = le(r['click_to_glasses_ms'], 1500)
    r['N3'] = (le(fg, max(15000, (click or 0) + 1500)) if r['net'] == 'slow4g' else None)
    r['N4'] = le(r['longest_task_whole_run_ms'], 200) and r['camera_requests_before_click'] == 0
    return r


def main():
    a = sys.argv[1:]
    if len(a) < 3 or a[0] != '--test' or a[1] not in ('1', '2'):
        print(__doc__ if __doc__ else 'usage: judge_r23.py --test 1|2 LIST [LIST ...]')
        return 2
    test, lists = a[1], a[2:]
    runs = []
    for lst in lists:
        for line in open(lst, encoding='utf-8-sig'):
            line = line.strip()
            if line and not line.startswith('#'):
                runs.append([x for x in line.split() if x.startswith('run=')][0][4:])
    groups, missing, invalid = {}, [], []
    for run in runs:
        f = os.path.join(BASE, run, 'summary.json')
        if not os.path.exists(f):
            missing.append(run)
            continue
        s = json.load(open(f, encoding='utf-8'))
        case = run.rsplit('-', 1)[0]
        if s['validity'] != 'VALID':
            invalid.append([run, s['validity'], s.get('notes')])
            if s['validity'] == 'FAILED':   # a failed run stays a failure of its case (INVALID runs are repeated instead)
                out_fail = {L: False for L in (['L1', 'L2', 'L3', 'L4', 'L6', 'G1'] if test == '1' else ['N1', 'N2', 'N3', 'N4'])}
                groups.setdefault(case + ' (FAILED runs)', []).append((run, out_fail))
            continue
        groups.setdefault(case, []).append((run, judge_t1(s) if test == '1' else judge_t2(s)))
    limits = ['L1', 'L2', 'L2_part_before_click', 'L2_part_after_click', 'L3', 'L4', 'L6', 'G1'] if test == '1' else ['N1', 'N2', 'N3', 'N4']
    out = {'test': test, 'lists': lists, 'missing': missing, 'invalid_or_failed': invalid, 'cases': {}}
    for case, rs in groups.items():
        c = {'runs': [r for r, _ in rs], 'n': len(rs)}
        keys = [k for k in rs[0][1].keys()]
        for k in keys:
            c[k] = [x.get(k) for _, x in rs]
        for L in limits:
            vals = [x.get(L) for _, x in rs]
            c[L + '_case'] = None if all(v is None for v in vals) else ('PASS' if all(v for v in vals if v is not None) else 'FAIL')
        c['click_to_glasses_median_ms'] = med(c.get('click_to_glasses_ms') or [])
        out['cases'][case] = c
        print(f'== {case}: {len(rs)} runs')
        for k in [k for k in ['click_to_glasses_ms'] if k in c] + [k for k in keys if k not in ('split', 'bytes_before_click', 'bytes_by_first_glasses', 'bytes_whole_run', 'server', 'frame_load', 'throttle_check', 'click_to_glasses_ms')]:
            print(f'   {k}: {c[k]}')
        if test == '2':
            for k in ('bytes_before_click', 'bytes_by_first_glasses'):
                print(f"   {k} tryon_wire/unpacked: {[(g(x, 'tryon_wire'), g(x, 'tryon_unpacked')) for x in c[k]]}")
            print(f"   throttle ratio: {[g(x, 'ratio') for x in c['throttle_check']]}")
        print('   ' + ', '.join(f"{L} {c[L + '_case']}" for L in limits))
    print('missing', missing)
    print('invalid or failed', invalid)
    name = '+'.join(os.path.splitext(os.path.basename(x))[0] for x in lists)
    path = os.path.join(BASE, f'judged-t{test}-{name}.json')
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(out, f, indent=1)
    print('wrote', path)
    return 0


if __name__ == '__main__':
    sys.exit(main())
