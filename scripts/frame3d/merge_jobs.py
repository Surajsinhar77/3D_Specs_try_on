"""Merge render job files into one. Usage: python merge_jobs.py OUT.json IN1.json [IN2.json ...]"""
import json
import sys

jobs = []
for f in sys.argv[2:]:
    jobs += json.load(open(f, encoding="utf-8"))
json.dump(jobs, open(sys.argv[1], "w", encoding="utf-8"))
print(len(jobs), "jobs")
