"""Write render job files for r21.

Usage: python make_jobs.py capture  ID GLB_URL     -> work/frame3d-tmp/jobs/capture_ID.json
                                                     (product + ring + heldout: photo and mask;
                                                      plate for product + ring)
       python make_jobs.py eval     NAME GLB_URL   -> work/frame3d-tmp/jobs/eval_NAME.json
                                                     (heldout views: photo and mask)
Output images go to results/frame3d/renders/<ID or NAME>/<set>/<view>_<kind>.png
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cameras import view_sets  # noqa: E402

PROJECT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
JOBS = os.path.join(PROJECT, "work", "frame3d-tmp", "jobs")


def main():
    mode, name, glb = sys.argv[1], sys.argv[2], sys.argv[3]
    vs = view_sets()
    jobs = []
    if mode == "capture":
        jobs.append({"glb": glb, "outDir": f"renders/{name}/product", "views": vs["product"], "kinds": ["photo", "mask", "plate"]})
        jobs.append({"glb": glb, "outDir": f"renders/{name}/ring", "views": vs["ring"], "kinds": ["photo", "mask", "plate"]})
        jobs.append({"glb": glb, "outDir": f"renders/{name}/heldout", "views": vs["heldout"], "kinds": ["photo", "mask"]})
    elif mode == "backlit":
        jobs.append({"glb": glb, "outDir": f"renders/{name}/ring_backlit", "views": vs["ring"], "kinds": ["photo", "plate"],
                     "light": "backlit", "bg": [1.0, 1.0, 1.0]})
    elif mode == "eval":
        jobs.append({"glb": glb, "outDir": f"renders/{name}/heldout", "views": vs["heldout"], "kinds": ["photo", "mask"]})
    else:
        raise SystemExit("mode must be capture or eval")
    os.makedirs(JOBS, exist_ok=True)
    out = os.path.join(JOBS, f"{mode}_{name.replace('/', '_')}.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(jobs, f)
    print(out)


if __name__ == "__main__":
    main()
