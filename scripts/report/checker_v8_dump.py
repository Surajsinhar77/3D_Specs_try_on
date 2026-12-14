"""Checker v8: independent read-out of the r19 and r20 result files for section 8e of docs/07.

Prints every field of every case in the r20 judged+combo file (lists on one line, min/max added),
then per-run checks over the run folders: validity, camera requests and device lists before the
click, WebGL contexts lost, page errors, loop errors, try-on status at the end.
Output goes to stdout; run with  C:\\Python313\\python.exe scripts/report/checker_v8_dump.py > work/checker_v8_dump.txt
"""
import json
import os
import glob

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
R20 = os.path.join(ROOT, "results", "proto", "warmup", "judged-warmup-judged+warmup-combo.json")
R19 = os.path.join(ROOT, "results", "proto", "preload", "summary-preload-judged.json")
SF = os.path.join(ROOT, "results", "proto", "warmup", "checks", "summary-small-face.json")


def fmt(v):
    if isinstance(v, list):
        nums = [x for x in v if isinstance(x, (int, float)) and not isinstance(x, bool)]
        s = json.dumps(v, separators=(",", ":"))
        if len(nums) == len(v) and nums:
            s += f"   [min {min(nums)}, max {max(nums)}]"
        return s
    return json.dumps(v, separators=(",", ":"))


def dump_cases(path):
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    print("=== FILE", os.path.relpath(path, ROOT))
    for k, v in d.items():
        if k not in ("cases", "groups"):
            print(f"top {k}: {fmt(v)}")
    cases = d.get("cases") or d.get("groups")
    for name, c in cases.items():
        print(f"\n--- {name}")
        for k, v in c.items():
            if isinstance(v, dict):
                for k2, v2 in v.items():
                    print(f"  {k}.{k2}: {fmt(v2)}")
            else:
                print(f"  {k}: {fmt(v)}")


def run_checks(pattern):
    print(f"\n=== per-run checks: {pattern}")
    rows = []
    for p in sorted(glob.glob(os.path.join(ROOT, pattern))):
        sp = os.path.join(p, "summary.json")
        if not os.path.exists(sp):
            print("  NO summary:", p)
            continue
        with open(sp, encoding="utf-8") as f:
            s = json.load(f)
        rows.append(s)
        print("  {run}: mode={mode} extra={extra} click={clk} valid={val} cam_before={cb} cam_total={ct} "
              "devlists_before={dl} webgl_lost={wl} page_errors={pe} loop_errors={le} status={st} "
              "click_to_glasses={cg} handler={h} mem_ws={mw} priv={mp}".format(
                  run=s.get("run"), mode=s.get("mode"), extra=s.get("extra"), clk=s.get("clickAtMs"),
                  val=s.get("validity"), cb=s.get("camera_requests_before_click"),
                  ct=s.get("camera_requests_total"), dl=s.get("device_lists_before_click"),
                  wl=s.get("webgl_lost"), pe=len(s.get("page_errors") or []), le=s.get("loop_errors"),
                  st=s.get("tryon_status"), cg=s.get("click_to_first_glasses_ms"),
                  h=s.get("click_handler_delay_ms"),
                  mw=(s.get("chrome_mem_before_click") or {}).get("workingSetMB"),
                  mp=(s.get("chrome_mem_before_click") or {}).get("privateMB")))
    n = len(rows)
    print(f"  COUNT runs={n}; valid={sum(1 for s in rows if s.get('validity') == 'VALID')}; "
          f"cam_before==0: {sum(1 for s in rows if s.get('camera_requests_before_click') == 0)}; "
          f"devlists_before==0: {sum(1 for s in rows if s.get('device_lists_before_click') == 0)}; "
          f"cam_total==1: {sum(1 for s in rows if s.get('camera_requests_total') == 1)}; "
          f"webgl_lost==0: {sum(1 for s in rows if s.get('webgl_lost') == 0)}; "
          f"no page errors: {sum(1 for s in rows if not s.get('page_errors'))}; "
          f"loop_errors==0: {sum(1 for s in rows if s.get('loop_errors') == 0)}; "
          f"running: {sum(1 for s in rows if s.get('tryon_status') == 'running')}")
    return rows


def main():
    dump_cases(R20)
    print()
    dump_cases(R19)
    print("\n=== FILE", os.path.relpath(SF, ROOT))
    with open(SF, encoding="utf-8") as f:
        print(json.dumps(json.load(f), indent=1))
    run_checks("results/proto/preload/PJ-*")
    run_checks("results/proto/warmup/WJ-*")
    run_checks("results/proto/warmup/WK-*")


if __name__ == "__main__":
    main()
