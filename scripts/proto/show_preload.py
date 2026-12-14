# r19 (2026-12-11): print the breaks and side numbers of shop page test runs, one line each.
# Usage: C:\Python313\python.exe scripts\proto\show_preload.py RUN [RUN ...]
import json
import os
import sys

BASE = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'results', 'proto', 'preload')
for run in sys.argv[1:]:
    s = json.load(open(os.path.join(BASE, run, 'summary.json'), encoding='utf-8'))
    log = json.load(open(os.path.join(BASE, run, 'shop-log.json'), encoding='utf-8'))
    prep = log['proto'].get('prep') or {}
    warm_face = round(prep['faceWarmAt'] - prep['faceModelAt']) if prep.get('faceWarmAt') else None
    warm_hand = round(prep['endAt'] - prep['handModelAt']) if prep.get('handModelAt') and prep.get('endAt') else None
    cm = s.get('chrome_mem_before_click') or {}
    t8 = s.get('tryon_8s') or {}
    print(f"{run}: {s['validity']} glasses {s.get('click_to_first_glasses_ms')} | event-sent {s.get('click_event_minus_sent_ms')} handler {s.get('click_handler_delay_ms')}"
          f" | warm face {warm_face} hand {warm_hand} | preload start+{s.get('preload_start_after_load_ms')} took {s.get('preload_duration_ms')}"
          f" | gum before {s.get('camera_requests_before_click')} total {s.get('camera_requests_total')} enum {s.get('device_lists_before_click')}"
          f" | gl before {s.get('webgl_contexts_before_click')} total {s.get('webgl_contexts_total')} lost {s.get('webgl_lost')}"
          f" | errors {len(s.get('page_errors') or [])} loop {s.get('loop_errors')} status {s.get('tryon_status')} hand_err {bool(s.get('hand_error'))} tracks {s.get('camera_tracks_at_end')}"
          f" | twice {s.get('downloaded_twice')} first-tryon-req +{s.get('first_tryon_request_after_load_ms')} bytes {s.get('bytes_before_click')} tryon {s.get('tryon_bytes_before_click')} total {s.get('bytes_total')}"
          f" | mem ws {cm.get('workingSetMB')} priv {cm.get('privateMB')} n {cm.get('count')}"
          f" | 8s {t8.get('pictures_per_s')}/s total {t8.get('total_ms_median')} gap {t8.get('longest_gap_ms')} face {t8.get('face_found_share')}"
          f" | probes {s.get('probes_sent')}/{s.get('probes_answered')} | cpu {s.get('machine_busy_before_pct')}/{s.get('machine_busy_median_pct')}/{s.get('machine_busy_max_pct')}")
    for e in (s.get('page_errors') or [])[:3]:
        print('   error:', e)
    if s.get('shop_during_preload'):
        d = s['shop_during_preload']
        print(f"   during preload: tasks {d['longtasks']} longest {d['longest_task_ms']} blocking {d['blocking_ms']} anim gap {d['anim_longest_gap_ms']} probes {d['probes']} sent-to-frame max {d['probe_sent_to_frame_max_ms']} median {d['probe_sent_to_frame_median_ms']}")
