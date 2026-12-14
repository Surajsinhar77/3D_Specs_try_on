# r23 (2026-12-13): print, for each run, every main-thread long task with its page time and the
# preparation or start-up step it falls in (as scripts/report/lead_stop_parts.py did for r20), the
# page's step times, and the try-on's numbers. Reads results/proto/r23/RUN/shop-log.json and summary.json.
# Usage: C:\Python313\python.exe scripts\proto\r23\show_r23.py RUN [RUN ...]
import json
import os
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
BASE = os.path.join(PROJECT, 'results', 'proto', 'r23')


def steps(log):
    """All step times on the page clock, sorted."""
    p = log['proto']
    prep = p.get('prep') or {}
    cam = p.get('cam') or {}
    shop = log['shop']
    pre = shop.get('preload') or {}
    out = []
    for k, v in prep.items():
        if isinstance(v, (int, float)):
            out.append((v, 'prep.' + k))
    w = prep.get('worker') or {}
    for k, v in w.items():
        if isinstance(v, (int, float)):
            out.append((v, 'worker.' + k))
    fr = prep.get('frame') or {}
    for k, v in fr.items():
        if k.endswith('At') and isinstance(v, (int, float)):
            out.append((v, 'frame.' + k))
    for k, v in cam.items():
        if isinstance(v, (int, float)):
            out.append((v, 'cam.' + k))
    for k in ('startAt', 'filesAt', 'importAt', 'doneAt'):
        if pre.get(k) is not None:
            out.append((pre[k], 'preload.' + k))
    c = shop.get('click') or {}
    for k in ('at', 'handlerAt', 'importAt', 'preparedAt', 'startedAt'):
        if c.get(k) is not None:
            out.append((c[k], 'click.' + k))
    for k in ('firstFrameAt', 'firstFaceAt', 'firstGlassesAt'):
        if p.get(k) is not None:
            out.append((p[k], k))
    out.append((log['nav']['loadEventEnd'], 'loadEvent'))
    return sorted(out)


def main():
    for run in sys.argv[1:]:
        log = json.load(open(os.path.join(BASE, run, 'shop-log.json'), encoding='utf-8'))
        s = json.load(open(os.path.join(BASE, run, 'summary.json'), encoding='utf-8'))
        st = steps(log)
        print(f'=== {run} ({s["validity"]}): click at {s.get("click_page_ms")} ms page time; click to glasses {s.get("click_to_first_glasses_ms")} ms')
        print('   steps: ' + '; '.join(f'{n} {t:.0f}' for t, n in st))
        for start, dur in log['rec']['longtasks']:
            before = [n for t, n in st if t <= start]
            after = [n for t, n in st if t > start]
            print(f'   long task {start:.0f} ms, {dur} ms: after {before[-1] if before else "-"}, before {after[0] if after else "-"}')
        t8 = s.get('tryon_8s') or {}
        print(f'   try-on 8 s: {t8.get("pictures")} pictures, whole picture median {t8.get("total_ms_median")} ms (p90 {t8.get("total_ms_p90")}), face {t8.get("face_ms_median")} ms, longest gap {t8.get("longest_gap_ms")} ms')
        for wname in ('before_click', 'click_to_glasses', 'after_glasses_8s', 'probe_window'):
            w = s.get(wname)
            if w:
                print(f'   {wname}: strip longest gap {w.get("anim_longest_gap_ms")} ms; wishlist max {w.get("probe_sent_to_frame_max_ms")} ms')
        print(f'   frame: {s.get("frame_load")}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
