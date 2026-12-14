# r23 (2026-12-13): numbers of one r23 run. A COPY of scripts/proto/analyze_preload.py (r19, r20)
# with these additions: every main-thread long task in three windows (page open to the click, the
# click to the first glasses, the 8 s after the first glasses), each listed with the largest; the
# offer strip's stalls in the same windows; bytes before the click and by the first glasses (page
# and worker Resource Timing, on the wire and unpacked; the shop page's own files apart); the
# server's count of bytes sent; the network throttling check; page open to first glasses.
# Usage: C:\Python313\python.exe scripts\proto\r23\analyze_r23.py RUN [RUN ...]
# Writes results/proto/r23/RUN/summary.json and prints one line per run.
import json
import os
import re
import statistics
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
BASE = os.path.join(PROJECT, 'results', 'proto', 'r23')
SHOP_FILES = re.compile(r'^/(app|r23)/(shop\.html|shop\.js|shop-img/)')


def med(v):
    v = [x for x in v if x is not None]
    return round(statistics.median(v), 1) if v else None


def window_stats(log, t0, t1):
    """The shop page's own responsiveness between page times t0 and t1 (ms) (r19/r20's measure)."""
    rec = log['rec']
    lt = [(s, d) for s, d in rec['longtasks'] if s >= t0 and s < t1]
    raf = [t for t in log['raf'] if t >= t0 and t <= t1]
    gaps = [b - a for a, b in zip(raf, raf[1:])]
    probes = [p for p in log['shop']['probes'] if p.get('sent', p['ts']) >= t0 and p.get('sent', p['ts']) < t1]
    return {
        'from_ms': round(t0, 1), 'to_ms': round(t1, 1),
        'longtasks': [[round(s, 1), d] for s, d in lt], 'longtask_count': len(lt), 'longest_task_ms': max([d for _, d in lt], default=0),
        'anim_frames': len(raf), 'anim_longest_gap_ms': round(max(gaps), 1) if gaps else None,
        'probes': len(probes),
        'probe_sent_to_frame_median_ms': med([p.get('sentToFrame') for p in probes]),
        'probe_sent_to_frame_max_ms': max([p['sentToFrame'] for p in probes if p.get('sentToFrame') is not None], default=None),
    }


def bytes_until(resources, t):
    """Try-on and shop bytes whose download ended by page time t. Network bytes only (a file served
    from the browser's cache has transferSize 0 and is not counted again)."""
    out = {'tryon_wire': 0, 'tryon_body_wire': 0, 'tryon_unpacked': 0, 'shop_wire': 0, 'shop_unpacked': 0, 'files': 0}
    for r in resources:
        if r.get('responseEnd') is None or r['responseEnd'] > t or not (r.get('transferSize') or 0):
            continue
        if r['name'].startswith('/save') or r['name'].startswith('/favicon'):
            continue   # the page's own save, and the browser's favicon request (not try-on bytes; lead, 02:09)
        out['files'] += 1
        if SHOP_FILES.match(r['name']):
            out['shop_wire'] += r['transferSize']; out['shop_unpacked'] += r.get('decodedBodySize') or 0
        else:
            out['tryon_wire'] += r['transferSize']; out['tryon_body_wire'] += r.get('encodedBodySize') or 0
            out['tryon_unpacked'] += r.get('decodedBodySize') or 0
    return out


def one(run):
    folder = os.path.join(BASE, run)
    rj = json.load(open(os.path.join(folder, 'run.json'), encoding='utf-8'))
    sl_path = os.path.join(folder, 'shop-log.json')
    out = {'run': run, 'page': rj.get('page'), 'mode': rj['mode'], 'extra': rj.get('extra'), 'clickAtMs': rj['clickAtMs'], 'clickFrom': rj.get('clickFrom'),
           'net': rj.get('net'), 'validity': rj['validity'], 'notes': list(rj.get('notes', [])),
           'machine_busy_before_pct': rj.get('machineBusyBeforePct'), 'machine_busy_median_pct': rj.get('machineBusyMedianPct'),
           'machine_busy_max_pct': rj.get('machineBusyMaxPct'), 'page_status': rj.get('pageStatus')}
    if not os.path.exists(sl_path):
        out['validity'] = 'FAILED'
        out['notes'].append('no shop-log.json')
        return out
    log = json.load(open(sl_path, encoding='utf-8'))
    rec, shop, p = log['rec'], log['shop'], log['proto']
    if any(v[1] != 'visible' for v in rec['vis']):
        out['validity'] = 'INVALID'
        out['notes'].append(f"page not visible: {rec['vis']}")
    load = log['nav']['loadEventEnd']
    click = shop.get('click')
    if not click:
        out['validity'] = 'FAILED'
        out['notes'].append('no click recorded')
        return out
    sent = rj.get('probesSent') or []
    pp = shop.get('probes') or []
    out['probes_sent'], out['probes_answered'] = len(sent), len(pp)
    if sent and len(sent) == len(pp):
        for s, p_ in zip(sent, pp):
            p_['sent'] = s['pageMs']
            p_['sentToFrame'] = round(p_['ts'] + p_['frameNow'] - s['pageMs'], 1)
    c_event = click['at']
    c_sent = (rj.get('tryClick') or {}).get('pageMs')
    c = min(c_event, c_sent) if c_sent is not None else c_event
    rel = lambda t: round(t - c, 1) if t is not None else None
    cam = p.get('cam') or {}
    prep = p.get('prep') or {}
    pre = shop.get('preload') or {}
    fg = p.get('firstGlassesAt')
    out.update({
        'load_event_ms': round(load, 1),
        'click_page_ms': round(c, 1),
        'click_after_load_ms': round(c - load, 1),
        'click_handler_delay_ms': round(click['handlerAt'] - c, 1),
        'preload_state_at_click': click['preloadState'],
        'click_to_first_glasses_ms': rel(fg),
        'page_open_to_first_glasses_ms': round(fg, 1) if fg is not None else None,
        'split': {
            'handler_ms': rel(click['handlerAt']), 'import_done_ms': rel(click.get('importAt')),
            'models_ready_ms': rel(click.get('preparedAt')), 'camera_asked_ms': rel(cam.get('startAt')),
            'late_warm_start_ms': rel(cam.get('lateWarmStartAt')), 'late_warm_done_ms': rel(cam.get('lateWarmAt')),
            'camera_stream_ms': rel(cam.get('streamAt')), 'camera_playing_ms': rel(cam.get('playingAt')),
            'drawing_ready_ms': rel(cam.get('drawingReadyAt')), 'first_picture_ms': rel(p.get('firstFrameAt')),
            'first_face_ms': rel(p.get('firstFaceAt')), 'first_glasses_ms': rel(fg),
        },
        'prepare_times_page_ms': {k: round(v, 1) for k, v in prep.items() if isinstance(v, (int, float))},
        'frame_load': prep.get('frame'),
        'preload': {k: pre.get(k) for k in ('startAt', 'filesAt', 'importAt', 'doneAt', 'clickedBeforeDone', 'error')} if pre else None,
        'preload_done_before_click': (pre.get('doneAt') is not None and pre['doneAt'] <= c) if pre else False,
        'preload_done_page_ms': pre.get('doneAt'),
        'camera_requests_before_click': sum(1 for g in rec['gum'] if g['at'] < c),
        'camera_requests_total': len(rec['gum']),
        'device_lists_before_click': sum(1 for g in rec['enumerate'] if g['at'] < c),
        'webgl_contexts_before_click': sum(1 for g in rec['gl'] if g['at'] < c), 'webgl_contexts_total': len(rec['gl']),
        'webgl_lost': len(rec['glLost']), 'page_errors': rec['errors'], 'loop_errors': p.get('loopErrors'),
        'tryon_status': p.get('status'), 'tryon_error': p.get('error'),
        'camera_tracks_at_end': rj.get('mediaTracksAtEnd'),
        'chrome_mem_before_click': ({k: rj['mem'].get(k) for k in ('count', 'workingSetMB', 'privateMB')} if rj.get('mem') else None),
    })
    w = prep.get('worker')
    if w:
        out['worker_ms'] = w.get('ms')
    # the three windows of test 1 (and test 2)
    out['before_click'] = window_stats(log, 0, c)
    if rj.get('probe'):
        out['probe_window'] = window_stats(log, load, c - 5000)   # r20's window of the wishlist clicks
    if fg is not None:
        out['click_to_glasses'] = window_stats(log, c, fg)
        out['after_glasses_8s'] = window_stats(log, fg, fg + 8000)
        fr = [f for f in log['frames'] if f['done_at'] is not None and fg <= f['done_at'] <= fg + 8000]
        done = [f['done_at'] for f in fr]
        gaps = [b - a for a, b in zip(done, done[1:])]
        out['tryon_8s'] = {'pictures': len(fr), 'pictures_per_s': round(len(fr) / 8, 2),
                           'total_ms_median': med([f['total_ms'] for f in fr]), 'face_ms_median': med([f['face_ms'] for f in fr]),
                           'total_ms_p90': (sorted(f['total_ms'] for f in fr)[int(0.9 * (len(fr) - 1))] if fr else None),
                           'longest_gap_ms': round(max(gaps), 1) if gaps else None,
                           'face_found_share': round(sum(1 for f in fr if f['face'] == 'found') / len(fr), 3) if fr else None}
    all_lt = rec['longtasks']
    out['longtasks_all'] = [[round(s, 1), d] for s, d in all_lt]
    out['longest_task_whole_run_ms'] = max([d for s, d in all_lt if fg is None or s <= fg + 8000], default=0)
    # bytes (page + worker Resource Timing; the navigation itself is the shop page's HTML)
    resources = list(log.get('resources') or []) + list(log.get('workerResources') or [])
    nav = log.get('navTiming') or {}
    nav_wire = log['nav'].get('transferSize') or 0
    navres = {'name': '/r23/shop.html' if rj.get('page') != 'app' else '/app/shop.html', 'transferSize': nav_wire,
              'encodedBodySize': nav.get('encodedBodySize'), 'decodedBodySize': nav.get('decodedBodySize'),
              'responseEnd': nav.get('responseEnd', 0)}
    resources_n = resources + [navres]
    out['bytes_before_click'] = bytes_until(resources_n, c)
    out['bytes_by_first_glasses'] = bytes_until(resources_n, fg) if fg is not None else None
    out['bytes_whole_run'] = bytes_until(resources_n, 1e12)
    out['worker_resources_seen'] = len(log.get('workerResources') or [])
    tr = [r for r in resources if (r.get('transferSize') or 0) > 0 and not SHOP_FILES.match(r['name']) and not r['name'].startswith('/save') and not r['name'].startswith('/favicon')]
    out['tryon_files'] = sorted(({'name': r['name'], 'wire': r['transferSize'], 'body': r.get('encodedBodySize'), 'unpacked': r.get('decodedBodySize'),
                                  'start': r.get('startTime'), 'end': r.get('responseEnd'), 'where': r.get('where', 'page')} for r in tr), key=lambda x: x['start'] or 0)
    # the server's own count (whole run, every file it sent)
    ss = (rj.get('serverSent') or {}).get('sent') or []
    ss = [x for x in ss if not x['path'].startswith('/favicon')]
    out['server'] = {'compress': (rj.get('serverSent') or {}).get('compress'), 'files': len(ss),
                     'tryon_sent': sum(x['sent'] for x in ss if not SHOP_FILES.match(x['path'])),
                     'tryon_unpacked': sum(x['raw'] for x in ss if not SHOP_FILES.match(x['path'])),
                     'shop_sent': sum(x['sent'] for x in ss if SHOP_FILES.match(x['path'])),
                     'encodings': sorted(set(str(x['enc']) for x in ss)), 'accept_encoding': sorted(set(x['ae'] for x in ss))[:3]}
    # network throttling check: the largest try-on file's download time against latency + body / throughput
    netc = rj.get('netConditions')
    if netc and tr:
        big = max(tr, key=lambda r: r.get('encodedBodySize') or 0)
        meas = big['responseEnd'] - big['startTime']
        exp = netc['latency'] + 1000.0 * (big.get('encodedBodySize') or 0) / netc['downloadThroughput']
        overl = [r['name'] for r in tr if r is not big and r['startTime'] < big['responseEnd'] and r['responseEnd'] > big['startTime']]
        out['throttle_check'] = {'file': big['name'], 'body_bytes': big.get('encodedBodySize'), 'measured_ms': round(meas, 1), 'expected_ms': round(exp, 1),
                                 'ratio': round(meas / exp, 3) if exp else None, 'overlapping_downloads': overl,
                                 'valid': bool(exp and meas >= 0.8 * exp)}
        if not out['throttle_check']['valid']:
            out['validity'] = 'INVALID'
            out['notes'].append('network throttling check failed: the largest file came faster than the preset allows')
    with open(os.path.join(folder, 'summary.json'), 'w', encoding='utf-8') as f:
        json.dump(out, f, indent=1)
    return out


def main():
    for r in sys.argv[1:]:
        if not os.path.exists(os.path.join(BASE, r, 'run.json')):
            print(f'{r}: no run.json')
            continue
        o = one(r)
        bc = (o.get('before_click') or {})
        print(json.dumps({'run': o['run'], 'validity': o['validity'], 'click_to_first_glasses_ms': o.get('click_to_first_glasses_ms'),
                          'longtasks_before_click': [d for _, d in bc.get('longtasks', [])], 'strip_gap_before_click': bc.get('anim_longest_gap_ms'),
                          'longest_task_whole_run_ms': o.get('longest_task_whole_run_ms'), 'pictures_8s': (o.get('tryon_8s') or {}).get('pictures'),
                          'camera_requests_before_click': o.get('camera_requests_before_click'),
                          'tryon_wire_by_glasses': (o.get('bytes_by_first_glasses') or {}).get('tryon_wire'),
                          'throttle_ratio': (o.get('throttle_check') or {}).get('ratio')}))
    return 0


if __name__ == '__main__':
    sys.exit(main())
