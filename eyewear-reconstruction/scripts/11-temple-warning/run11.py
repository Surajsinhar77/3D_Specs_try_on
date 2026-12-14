"""Item 11: build + judge + warning + side overlay for every frame of a set, both scale variants, one after
another (never two at once). A frame whose build fails is a result (status FAIL, NOT RELIABLE by rule iv /
ii), never dropped. One log line per finished frame and variant.

Usage: python run11.py fresh|dev OUT_DIR LOG [FRAME,FRAME (dev only, for a code check)]
  fresh = the 10 folders in data/shop-frames-fresh/eyebuydirect (recorded in fresh_test_set.json)
  dev   = the old 19 (item 10's split.json, tuning + test): development set, seen, optimistic
Writes OUT_DIR/set_<set>.json.
"""
import datetime
import json
import os
import sys
import time
import traceback

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build11  # noqa: E402
import judge11  # noqa: E402
import side_overlay  # noqa: E402

ROOT = build11.shopio.ROOT


def frames(which):
    if which == "fresh":
        rec = json.load(open(os.path.join(ROOT, "results", "11-temple-warning", "fresh_test_set.json"), encoding="utf-8"))
        return sorted(rec["frames"])
    sp = json.load(open(os.path.join(ROOT, "results", "10-shop-build", "split.json"), encoding="utf-8"))
    return sp["tuning"] + sp["test"]


def log(path, msg):
    with open(path, "a", encoding="utf-8") as f:
        f.write(datetime.datetime.now().strftime("%H:%M:%S") + " " + msg + "\n")
    print(msg, flush=True)


def main(which, out_dir, logp, only=None):
    os.makedirs(out_dir, exist_ok=True)
    out = {"set": which, "started": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "entries": []}
    log(logp, f"START set {which} -> {out_dir}")
    for fid in (only if only else frames(which)):
        if only and which != "dev":
            sys.exit("--only is for development frames only")
        for var in ("F", "C"):
            t0 = time.time()
            e = {"id": fid, "variant": var}
            try:
                build11.run(fid, var, out_dir)
                w = judge11.main(fid, var, out_dir)
                side_overlay.main(fid, var, out_dir)
                e.update({"status": "built", "warn": w})
            except Exception as ex:  # noqa: BLE001
                e.update({"status": "FAIL", "reason": f"{type(ex).__name__}: {ex}", "trace": traceback.format_exc()[-1200:]})
            e["seconds_total"] = time.time() - t0
            out["entries"].append(e)
            cls = e["warn"]["warning"]["frame_class"] if e["status"] == "built" else "NOT RELIABLE (build failed)"
            log(logp, f"{fid} {var} {e['status']} {cls} {e['seconds_total']:.1f} s")
    out["finished"] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(os.path.join(out_dir, f"set_{which}.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1, default=float)
    log(logp, f"END set {which}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4].split(",") if len(sys.argv) > 4 else None)
