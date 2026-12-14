"""Item 10: build + judge every frame of one set (tuning or test) for one variant, one after another.
A frame whose build fails is recorded as a FAIL with its error message (never dropped).

Usage: python run_set.py tuning|test F|C OUT_DIR
Writes OUT_DIR/set_<set>_<variant>.json (one entry per frame).
"""
import json
import os
import sys
import time
import traceback

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build  # noqa: E402
import judge  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(HERE))


def main(which, variant, out_dir):
    split = json.load(open(os.path.join(ROOT, "results", "10-shop-build", "split.json"), encoding="utf-8"))
    os.makedirs(out_dir, exist_ok=True)
    out = {"set": which, "variant": variant, "started": time.strftime("%H:%M:%S"), "frames": []}
    for fid in split[which]:
        t0 = time.time()
        e = {"id": fid}
        try:
            build.run(fid, variant, out_dir)
            r = judge.main(fid, variant, out_dir)
            e.update({"status": "built", "error_mm": r["error_mm"], "model": r["model"], "listed": r["listed"],
                      "temple_status": r["temple_status"], "seconds_build": r["seconds_build"],
                      "glb_bytes": r["glb_bytes"], "triangles": r["triangles"], "parts": r["parts"]})
        except Exception as ex:   # noqa: BLE001  (a failed frame is a result, recorded)
            e.update({"status": "FAIL", "reason": f"{type(ex).__name__}: {ex}", "trace": traceback.format_exc()[-1500:]})
            print(fid, variant, "FAIL", ex)
        e["seconds_total"] = time.time() - t0
        out["frames"].append(e)
    out["finished"] = time.strftime("%H:%M:%S")
    with open(os.path.join(out_dir, f"set_{which}_{variant}.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1, default=float)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3])
