# r19 (2026-12-11): numbers of the shop page test runs (run-preload-test.js).
# Usage: C:\Python313\python.exe scripts\proto\analyze_preload.py RUN [RUN ...]
#        C:\Python313\python.exe scripts\proto\analyze_preload.py --list scripts\proto\lists\preload-judged.txt
# Writes results/proto/preload/RUN/summary.json for each run and prints one block per run; with
# --list also writes results/proto/preload/summary-<list>.json with the medians per mode and click time.
import json
import os
import statistics
import sys

#        r20: --dir warmup FIRST reads and writes results/proto/warmup instead (the warm-up test)
PROJECT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BASE = os.path.join(PROJECT, 'results', 'proto', 'preload')
if len(sys.argv) > 2 and sys.argv[1] == '--dir':
    BASE = os.path.join(PROJECT, 'results', 'proto', sys.argv[2])
    del sys.argv[1:3]


def med(v):
    v = [x for x in v if x is not None]
    return round(statistics.median(v), 1) if v else None


def pct(v, q):
    v = sorted(x for x in v if x is not None)
    if not v:
        return None
    k = min(len(v) - 1, int(round(q * (len(v) - 1))))
    return round(v[k], 1)


def window_stats(log, t0, t1):
    """The shop page's own responsiveness between page times t0 and t1 (ms)."""
    rec = log['rec']
    lt = [(s, d) for s, d in rec['longtasks'] if s >= t0 and s < t1]
    loaf = [x for x in rec['loafs'] if x[0] >= t0 and x[0] < t1]
    raf = [t for t in log['raf'] if t >= t0 and t <= t1]
    gaps = [b - a for a, b in zip(raf, raf[1:])]
    bins = {}
    for t in raf:
        bins[int((t - t0) // 1000)] = bins.get(int((t - t0) // 1000), 0) + 1
    nbins = int((t1 - t0) // 1000)
    per_s = [bins.get(k, 0) for k in range(nbins)]
    probes = [p for p in log['shop']['probes'] if p.get('sent', p['ts']) >= t0 and p.get('sent', p['ts']) < t1]
    return {
        'from_ms': round(t0, 1), 'to_ms': round(t1, 1),
        'longtasks': len(lt), 'longest_task_ms': max([d for _, d in lt], default=0),
        'blocking_ms': round(sum(max(0, d - 50) for _, d in lt), 1),
        'loaf_longest_ms': max([x[1] for x in loaf], default=0), 'loaf_blocking_ms': round(sum(x[2] for x in loaf), 1),
        'anim_frames': len(raf), 'anim_longest_gap_ms': round(max(gaps), 1) if gaps else None,
        'anim_gaps_over_100ms': sum(1 for g in gaps if g > 100),
        'anim_fps_median': med(per_s) if per_s else None, 'anim_fps_worst_second': min(per_s) if per_s else None,
        # frameNow: clock reading inside the next frame's callback minus the click's event time
        # (the frame's own start time can lie before the handler ran: smk2-B gave negative values)
        'probes': len(probes), 'probe_click_to_frame_median_ms': med([p['frameNow'] for p in probes]),
        'probe_click_to_frame_p90_ms': pct([p['frameNow'] for p in probes], 0.9),
        'probe_click_to_frame_max_ms': max([p['frameNow'] for p in probes], default=None),
        # from the moment the test SENT the click (Node clock moved onto the page clock) to the next frame
        'probe_sent_to_frame_median_ms': med([p.get('sentToFrame') for p in probes]),
        'probe_sent_to_frame_max_ms': max([p['sentToFrame'] for p in probes if p.get('sentToFrame') is not None], default=None),
    }


def one(run):
    folder = os.path.join(BASE, run)
    rj = json.load(open(os.path.join(folder, 'run.json'), encoding='utf-8'))
    sl_path = os.path.join(folder, 'shop-log.json')
    out = {'run': run, 'mode': rj['mode'], 'extra': rj.get('extra'), 'clickAtMs': rj['clickAtMs'], 'validity': rj['validity'], 'notes': list(rj.get('notes', [])),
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
    # probes: pair the k-th click sent with the k-th click the page answered (same count only)
    sent = rj.get('probesSent') or []
    pp = shop.get('probes') or []
    out['probes_sent'], out['probes_answered'] = len(sent), len(pp)
    if sent and len(sent) == len(pp):
        for s, p_ in zip(sent, pp):
            p_['sent'] = s['pageMs']
            p_['sentToFrame'] = round(p_['ts'] + p_['frameNow'] - s['pageMs'], 1)
    # the click moment: when the test sent the mouse press (page clock); the page's own event
    # time is kept beside it (a busy page can stamp the click late)
    c_event = click['at']
    c_sent = (rj.get('tryClick') or {}).get('pageMs')
    c = min(c_event, c_sent) if c_sent is not None else c_event
    out['click_event_minus_sent_ms'] = round(c_event - c_sent, 1) if c_sent is not None else None
    rel = lambda t: round(t - c, 1) if t is not None else None
    cam = p.get('cam') or {}
    prep = p.get('prep') or {}
    pre = shop.get('preload') or {}
    out.update({
        'click_after_load_ms': round(c - load, 1),
        'click_handler_delay_ms': round(click['handlerAt'] - c, 1),
        'preload_state_at_click': click['preloadState'],
        'click_to_first_glasses_ms': rel(p.get('firstGlassesAt')),
        'split': {
            'handler_ms': rel(click['handlerAt']), 'import_done_ms': rel(click.get('importAt')),
            'models_ready_ms': rel(click.get('preparedAt')), 'camera_asked_ms': rel(cam.get('startAt')),
            'camera_stream_ms': rel(cam.get('streamAt')), 'camera_playing_ms': rel(cam.get('playingAt')),
            'drawing_ready_ms': rel(cam.get('drawingReadyAt')), 'first_picture_ms': rel(p.get('firstFrameAt')),
            'first_face_ms': rel(p.get('firstFaceAt')), 'first_glasses_ms': rel(p.get('firstGlassesAt')),
            'hand_ready_ms': rel(p.get('handReadyAt')),
        },
        'prepare_times_page_ms': {k: round(v, 1) for k, v in prep.items() if isinstance(v, (int, float))},
        'preload': {k: pre.get(k) for k in ('startAt', 'filesAt', 'importAt', 'doneAt', 'clickedBeforeDone', 'error')} if pre else None,
        'preload_start_after_load_ms': round(pre['startAt'] - load, 1) if pre.get('startAt') else None,
        'preload_duration_ms': round(pre['doneAt'] - pre['startAt'], 1) if pre.get('doneAt') else None,
        'camera_requests_before_click': sum(1 for g in rec['gum'] if g['at'] < c),
        'camera_requests_total': len(rec['gum']),
        'device_lists_before_click': sum(1 for g in rec['enumerate'] if g['at'] < c),
        'webgl_contexts_before_click': sum(1 for g in rec['gl'] if g['at'] < c), 'webgl_contexts_total': len(rec['gl']),
        'webgl_lost': len(rec['glLost']), 'page_errors': rec['errors'], 'loop_errors': p.get('loopErrors'),
        'tryon_status': p.get('status'), 'tryon_error': p.get('error'), 'hand_error': p.get('handError'),
        'camera_tracks_at_end': rj.get('mediaTracksAtEnd'),
        'bytes_before_click': click['before']['bytes'], 'tryon_bytes_before_click': click['before']['tryonBytes'],
        'first_tryon_request_after_load_ms': round(click['before']['firstTryonStart'] - load, 1) if click['before'].get('firstTryonStart') is not None else None,
        'bytes_total': (log['nav'].get('transferSize') or 0) + sum(r['transferSize'] or 0 for r in log['resources']),
        'mem_js': shop.get('mem'), 'chrome_mem_before_click': ({k: rj['mem'].get(k) for k in ('count', 'workingSetMB', 'privateMB')} if rj.get('mem') else None),
    })
    # files fetched more than once with bytes over the network both times (downloaded twice)
    seen = {}
    for r in log['resources']:
        if (r['transferSize'] or 0) > 1000:
            seen.setdefault(r['name'], []).append(r['transferSize'])
    out['downloaded_twice'] = {k: v for k, v in seen.items() if len(v) > 1}
    # the shop page's responsiveness: from the load event to 5 s before the click (probe runs);
    # and, for B and C, only while the background load ran
    if rj.get('probe'):
        out['shop_window'] = window_stats(log, load, c - 5000)
        if pre.get('startAt') and pre.get('doneAt'):
            out['shop_during_preload'] = window_stats(log, pre['startAt'], pre['doneAt'])
    # r20: the whole time from the load event to the click (every run), the time from the click to
    # the first glasses (the try-on layer is open then), and for modes I and J the time from the
    # sign of interest to the click
    out['shop_until_click'] = window_stats(log, load, c)
    if p.get('firstGlassesAt') is not None:
        out['shop_click_to_glasses'] = window_stats(log, c, p['firstGlassesAt'])
    it = shop.get('interest')
    if it:
        out['interest'] = {'why': it.get('why'), 'at_after_load_ms': round(it['at'] - load, 1), 'lead_before_click_ms': round(c - it['at'], 1)}
        out['shop_interest_to_click'] = window_stats(log, it['at'], c)
    elif rj['mode'] in ('I', 'J'):
        out['interest'] = None
        out['notes'].append('no sign of interest recorded before the end')
    if rj.get('approach'):
        out['approach_start_before_click_ms'] = round(c - rj['approach']['startPageMs'], 1)
    w = (prep or {}).get('worker')
    if w:
        out['worker_ms'] = w.get('ms')
    # the try-on itself, 8 s after the first glasses
    fg = p.get('firstGlassesAt')
    if fg is not None:
        fr = [f for f in log['frames'] if f['done_at'] is not None and fg <= f['done_at'] <= fg + 8000]
        done = [f['done_at'] for f in fr]
        gaps = [b - a for a, b in zip(done, done[1:])]
        out['tryon_8s'] = {'pictures': len(fr), 'pictures_per_s': round(len(fr) / 8, 2),
                           'total_ms_median': med([f['total_ms'] for f in fr]), 'face_ms_median': med([f['face_ms'] for f in fr]),
                           'hand_ms_median': med([f['hand_ms'] for f in fr if f.get('hrun')]),
                           'longest_gap_ms': round(max(gaps), 1) if gaps else None,
                           'face_found_share': round(sum(1 for f in fr if f['face'] == 'found') / len(fr), 3) if fr else None}
    with open(os.path.join(folder, 'summary.json'), 'w', encoding='utf-8') as f:
        json.dump(out, f, indent=1)
    return out


def main():
    a = sys.argv[1:]
    runs, list_name = [], None
    if a and a[0] == '--list':
        list_name = os.path.splitext(os.path.basename(a[1]))[0]
        for line in open(a[1], encoding='utf-8'):
            line = line.strip()
            if line and not line.startswith('#'):
                runs.append([x for x in line.split() if x.startswith('run=')][0][4:])
    else:
        runs = a
    outs = []
    for r in runs:
        if not os.path.exists(os.path.join(BASE, r, 'run.json')):
            print(f'{r}: no run.json')
            continue
        o = one(r)
        outs.append(o)
        print(json.dumps({k: o.get(k) for k in ('run', 'mode', 'clickAtMs', 'validity', 'click_after_load_ms', 'preload_state_at_click',
                                                 'click_to_first_glasses_ms', 'camera_requests_before_click', 'webgl_lost', 'loop_errors',
                                                 'machine_busy_median_pct')}))
    if list_name:
        groups = {}
        for o in outs:
            if o['validity'] != 'VALID':
                continue
            ex = f"+{o['extra']}" if o.get('extra') else ''   # r20: e.g. W+fdel=CPU;hdel=CPU
            groups.setdefault(f"{o['mode']}{ex}@{o['clickAtMs']}", []).append(o)
        summary = {}
        for g, os_ in sorted(groups.items()):
            s = {'runs': [o['run'] for o in os_], 'click_to_first_glasses_ms': [o.get('click_to_first_glasses_ms') for o in os_],
                 'median_click_to_first_glasses_ms': med([o.get('click_to_first_glasses_ms') for o in os_])}
            for k in ('handler_ms', 'models_ready_ms', 'camera_asked_ms', 'camera_playing_ms', 'drawing_ready_ms', 'first_picture_ms', 'first_face_ms', 'first_glasses_ms', 'hand_ready_ms'):
                s['median_' + k] = med([o['split'].get(k) for o in os_])
            for k in ('pictures_per_s', 'total_ms_median', 'longest_gap_ms'):
                s['tryon_8s_median_' + k] = med([(o.get('tryon_8s') or {}).get(k) for o in os_])
            # r20: every run, load event to click; click handling; sign of interest
            s['click_handler_delay_ms'] = [o.get('click_handler_delay_ms') for o in os_]
            for k in ('longest_task_ms', 'anim_longest_gap_ms'):
                s['shop_until_click_' + k] = [(o.get('shop_until_click') or {}).get(k) for o in os_]
                s['shop_click_to_glasses_' + k] = [(o.get('shop_click_to_glasses') or {}).get(k) for o in os_]
            if any(o.get('interest') for o in os_):
                s['interest_lead_before_click_ms'] = [(o.get('interest') or {}).get('lead_before_click_ms') for o in os_]
                for k in ('longest_task_ms', 'anim_longest_gap_ms'):
                    s['shop_interest_to_click_' + k] = [(o.get('shop_interest_to_click') or {}).get(k) for o in os_]
            s['tryon_8s_longest_gap_ms'] = [(o.get('tryon_8s') or {}).get('longest_gap_ms') for o in os_]
            s['webgl_lost'] = [o.get('webgl_lost') for o in os_]
            s['loop_errors'] = [o.get('loop_errors') for o in os_]
            s['page_errors'] = [len(o.get('page_errors') or []) for o in os_]
            if any('shop_window' in o for o in os_):
                for k in ('longest_task_ms', 'blocking_ms', 'anim_longest_gap_ms', 'anim_fps_worst_second', 'probe_click_to_frame_max_ms', 'probe_click_to_frame_median_ms', 'probe_sent_to_frame_max_ms', 'probe_sent_to_frame_median_ms', 'anim_fps_median'):
                    s['shop_window_' + k] = [o['shop_window'].get(k) for o in os_ if 'shop_window' in o]
            s['bytes_before_click'] = [o.get('bytes_before_click') for o in os_]
            s['chrome_mem_ws_MB'] = [(o.get('chrome_mem_before_click') or {}).get('workingSetMB') for o in os_]
            s['js_heap_at_click_MB'] = [next((round(m['used'] / 1048576, 1) for m in (o.get('mem_js') or []) if m['label'] == 'click' and m['used']), None) for o in os_]
            s['camera_requests_before_click'] = [o.get('camera_requests_before_click') for o in os_]
            s['machine_busy_median_pct'] = [o.get('machine_busy_median_pct') for o in os_]
            summary[g] = s
        path = os.path.join(BASE, f'summary-{list_name}.json')
        with open(path, 'w', encoding='utf-8') as f:
            json.dump({'list': list_name, 'invalid_or_failed': [o['run'] for o in outs if o['validity'] != 'VALID'], 'groups': summary}, f, indent=1)
        print('wrote', path)


main()
