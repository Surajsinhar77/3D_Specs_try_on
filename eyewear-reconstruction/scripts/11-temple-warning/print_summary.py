"""Item 11: print summary_<set>.json compactly (reads only; written after the freeze).
Usage: python print_summary.py SUMMARY.json
"""
import json
import sys

s = json.load(open(sys.argv[1], encoding="utf-8"))
for var, v in s["variants"].items():
    print(f"== {var}: n {v['n']}, built {v['built']}, failed {v['failed']}")
    for d, st in v["dims"].items():
        print(f"  {d}: measured {st['n_measured']}/{st['n_set']}, median {st.get('median_abs', float('nan')):.2f}, "
              f"worst {st.get('worst_abs', float('nan')):.2f}, within 0.5/1/2/4: {st['within_0.5']}/{st['within_1.0']}/"
              f"{st['within_2.0']}/{st['within_4.0']}")
    for k in ("seconds_total", "glb_bytes", "triangles"):
        print(f"  {k}: {v.get(k)}")
    print("  classes:", v["classes"])
for k in ("honesty_dimensions_all_rules", "honesty_dimensions_photo_only"):
    for mode, h in s[k].items():
        print(f"{k} {mode}: units {h['units']}, fail {h['fail']}, flagged {h['fail_flagged']}, "
              f"share {h['share_fail_flagged']}, RELIABLE {h['called_reliable']}, RELIABLE-but-fail {h['reliable_but_fail']}, "
              f"pass {h['pass']}, false alarms {h['pass_flagged_false_alarm']}")
        if h["silent_failures"]:
            print("   silent:", h["silent_failures"])
for k, h in s["honesty_frames"].items():
    print("frames", k, h)
