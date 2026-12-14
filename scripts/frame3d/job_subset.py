"""Keep only some jobs of a job file (by outDir ending), for a quick test.
Usage: python job_subset.py IN.json OUT.json SUFFIX [SUFFIX ...]"""
import json
import sys

jobs = json.load(open(sys.argv[1], encoding="utf-8"))
keep = [j for j in jobs if any(j["outDir"].endswith(s) for s in sys.argv[3:])]
json.dump(keep, open(sys.argv[2], "w", encoding="utf-8"))
print(len(keep), "jobs kept")
