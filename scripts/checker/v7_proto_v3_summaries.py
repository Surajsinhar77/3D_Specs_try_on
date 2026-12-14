# checker v7: read every V3-* and V31-* summary.json and run.json, print the numbers 14.15b uses.
import json, glob, os, statistics

BASE = os.path.join(os.path.dirname(__file__), '..', '..', 'results', 'proto', 'gesture-tryon')
runs = sorted(glob.glob(os.path.join(BASE, 'V3-*'))) + sorted(glob.glob(os.path.join(BASE, 'V31-*')))
print('runs found:', len(runs))
for r in runs:
    name = os.path.basename(r)
    p = os.path.join(r, 'summary.json')
    if not os.path.exists(p):
        print(name, 'NO summary.json')
        continue
    d = json.load(open(p))
    sp = d.get('speed', {})
    sy = d.get('sync') or {}
    g = sy.get('grab_point_to_true_pinch_px') or {}
    lag = (sy.get('lag_fit') or {}).get('k')
    pdl = (d.get('picture_delay_frames') or {}).get('median')
    ld = d.get('load') or {}
    m = d.get('machine') or {}
    ev = d.get('events') or []
    gd = [e.get('grab_delay_frames') for e in ev]
    gok = [e.get('grab_ok') for e in ev]
    pok = [e.get('put_back_ok') for e in ev]
    free = [e.get('went_free') for e in ev]
    o = d.get('options') or {}
    print('----', name, '| video', d.get('video'), '| validity', d.get('validity'), '| shots', d.get('screenshots'))
    print('  grabs_ok', d.get('grabs_ok'), 'put_back_ok', d.get('put_back_ok'), 'false_grabs', d.get('false_grabs'),
          '| per event grab_ok', gok, 'put_back', pok, 'went_free', free, 'grab_delay_frames', gd)
    print('  pics/s', sp.get('pictures_per_s'), 'total_ms_med', sp.get('total_ms_median'), 'face', sp.get('face_ms_median'),
          'hand', sp.get('hand_ms_median'), '| busy before', m.get('busy_before_pct'), 'during', m.get('busy_median_pct'))
    print('  sync held', sy.get('held_pictures'), 'med', g.get('median'), 'p90', g.get('p90'), '| lag k', lag, '| pic delay med', pdl)
    print('  load firstGlassesAt', ld.get('firstGlassesAt'), 'bytesToFirst', ld.get('bytesToFirstGlasses'), '| opts V3', o.get('V3'),
          'GATE', o.get('GATE'), 'FOLLOWGRIP', o.get('FOLLOWGRIP'), 'DEPTH', o.get('DEPTH'))
    print('  verdicts', d.get('verdicts'))
    rj = os.path.join(r, 'run.json')
    if os.path.exists(rj):
        j = json.load(open(rj))
        keys = {k: j[k] for k in j if isinstance(j[k], (str, int, float, bool)) and k in ('start', 'started', 'startedAt', 'end', 'ended', 'url', 'validity', 'hidden', 'minimized', 'page_url', 'video')}
        print('  run.json', keys if keys else list(j.keys())[:25])
