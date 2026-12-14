# r20 (2026-12-11): print the numbers that the r20 limits judge, one block per run, from
# results/proto/warmup/RUN/summary.json (made by analyze_preload.py --dir warmup).
# Usage: C:\Python313\python.exe -I scripts\proto\show_warmup.py RUN [RUN ...]
import json
import os
import sys

BASE = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'results', 'proto', 'warmup')


def g(d, *keys):
    for k in keys:
        if not isinstance(d, dict):
            return None
        d = d.get(k)
    return d


for run in sys.argv[1:]:
    f = os.path.join(BASE, run, 'summary.json')
    if not os.path.exists(f):
        print(run, 'no summary.json')
        continue
    s = json.load(open(f, encoding='utf-8'))
    print(f"== {run} mode {s['mode']} click {s.get('click_after_load_ms')} ms after load; {s['validity']}; notes {s.get('notes')}")
    print(f"  click->glasses {s.get('click_to_first_glasses_ms')} ms; click handled {s.get('click_handler_delay_ms')} ms after sent; preload at click: {s.get('preload_state_at_click')}")
    print(f"  split: {s.get('split')}")
    print(f"  preload: start {s.get('preload_start_after_load_ms')} ms after load, took {s.get('preload_duration_ms')} ms; worker ms {s.get('worker_ms')}; prep {s.get('prepare_times_page_ms')}")
    for w in ('shop_window', 'shop_during_preload', 'shop_until_click', 'shop_interest_to_click', 'shop_click_to_glasses'):
        x = s.get(w)
        if x:
            print(f"  {w}: longest task {x['longest_task_ms']} ms ({x['longtasks']} long tasks, blocking {x['blocking_ms']}); strip longest gap {x['anim_longest_gap_ms']} ms, worst second {x['anim_fps_worst_second']} frames; "
                  f"probes {x['probes']}, sent->frame median {x['probe_sent_to_frame_median_ms']} max {x['probe_sent_to_frame_max_ms']}")
    print(f"  interest: {s.get('interest')}; approach started {s.get('approach_start_before_click_ms')} ms before the click")
    print(f"  try-on 8 s: {s.get('tryon_8s')}")
    print(f"  camera before click {s.get('camera_requests_before_click')}, total {s.get('camera_requests_total')}, device lists before {s.get('device_lists_before_click')}; "
          f"webgl before click {s.get('webgl_contexts_before_click')}, total {s.get('webgl_contexts_total')}, lost {s.get('webgl_lost')}; page errors {len(s.get('page_errors') or [])}; "
          f"loop errors {s.get('loop_errors')}; status {s.get('tryon_status')}; tracks {s.get('camera_tracks_at_end')}")
    print(f"  bytes before click {s.get('bytes_before_click')}, try-on bytes before click {s.get('tryon_bytes_before_click')}; chrome mem {s.get('chrome_mem_before_click')}; "
          f"machine busy before {s.get('machine_busy_before_pct')}%, median {s.get('machine_busy_median_pct')}%, max {s.get('machine_busy_max_pct')}%")
