"""Study 17, S7 close: keep the sandbox RESULT files, delete the sandbox data copies and scratch (rule 18).

Copies every *.json under work/17-study/mirror/<SET>/results/ and the sandbox logs to
results/17-study/mirror-results/<SET>/ (same relative paths), then deletes work/17-study/mirror, work/17-study/sets,
work/17-study/look, work/17-study/tmp and the scratch probes work/17-study/probe_*.py. Prints MB freed.
Paths are built from this file's location; only folders inside work/17-study are deleted.
"""
import glob
import os
import shutil

ER = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
W = os.path.join(ER, "work", "17-study")


def size(p):
    if os.path.isfile(p):
        return os.path.getsize(p)
    return sum(os.path.getsize(os.path.join(d, f)) for d, _, fs in os.walk(p) for f in fs)


kept = 0
for setdir in glob.glob(os.path.join(W, "mirror", "*")):
    name = os.path.basename(setdir)
    for f in glob.glob(os.path.join(setdir, "results", "**", "*.json"), recursive=True) + \
            glob.glob(os.path.join(setdir, "logs", "*.txt")):
        dst = os.path.join(ER, "results", "17-study", "mirror-results", name, os.path.relpath(f, setdir))
        os.makedirs(os.path.dirname(dst), exist_ok=True); shutil.copyfile(f, dst); kept += 1
print("result files kept:", kept)
freed = 0
for p in [os.path.join(W, d) for d in ("mirror", "sets", "look", "tmp")] + glob.glob(os.path.join(W, "probe_*.py")):
    if os.path.exists(p) and os.path.commonpath([os.path.abspath(p), W]) == W:
        freed += size(p)
        shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
print(f"freed {freed / 1e6:.1f} MB")
