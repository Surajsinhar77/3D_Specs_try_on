"""Lead check of r20's written numbers against its judged JSON (2026-12-12).

Prints, per case: click-to-glasses, the freeze-window numbers, try-on speed,
and each limit's verdict, so they can be compared with r20 sections 4 and 6.
Also reads r19's judged summary for the click-to-glasses medians.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
W = ROOT / "results" / "proto" / "warmup"

KEYS = [
    "click_to_glasses_ms", "click_to_glasses_median_ms", "click_handled_ms",
    "L2a_longest_task_ms", "L2b_strip_longest_stop_ms", "L2c_wishlist_max_ms",
    "tryon_pictures_per_s", "tryon_total_ms", "tryon_hand_ms", "tryon_face_ms",
    "L5_fps_share_of_A", "L5_total_share_of_A", "preload_ms", "sign_before_click_ms",
    "bytes_before_click", "chrome_mem_ws_MB",
]


def show(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    print("=" * 70)
    print(path.name, "| missing:", data.get("missing"), "| invalid/failed:",
          data.get("invalid_or_failed"))
    for name, c in data["cases"].items():
        print("-" * 70)
        print(name, "runs:", c.get("runs"))
        for k in KEYS:
            if k in c:
                print(f"  {k}: {c[k]}")
        extra = [k for k in c if k.startswith("sign") or k.startswith("interest")]
        for k in extra:
            if k not in KEYS:
                print(f"  {k}: {c[k]}")
        verdicts = {k: v for k, v in c.items()
                    if k.startswith("L") and isinstance(v, str) and v in ("PASS", "FAIL")}
        print("  verdicts:", verdicts)


def main():
    show(W / "judged-warmup-judged+warmup-combo.json")
    small = W / "checks" / "summary-small-face.json"
    if small.exists():
        print("=" * 70)
        print(small.name)
        print(json.dumps(json.loads(small.read_text(encoding="utf-8")), indent=1)[:4000])
    pre = ROOT / "results" / "proto" / "preload" / "summary-preload-judged.json"
    if pre.exists():
        print("=" * 70)
        print(pre.name)
        print(json.dumps(json.loads(pre.read_text(encoding="utf-8")), indent=1)[:3000])
    return 0


if __name__ == "__main__":
    sys.exit(main())
