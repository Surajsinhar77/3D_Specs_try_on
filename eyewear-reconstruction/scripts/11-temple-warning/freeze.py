"""Item 11: write the SHA-256 of every script the frozen run uses (item 11's own, item 10's and r21's
imported ones) with the clock time. Usage: python freeze.py OUT.txt
"""
import datetime
import glob
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
TRYON = os.path.dirname(ROOT)
files = sorted(glob.glob(os.path.join(HERE, "*.py")) + glob.glob(os.path.join(HERE, "*.ps1")) +
               glob.glob(os.path.join(HERE, "*.mjs")))
files += [os.path.join(ROOT, "scripts", "10-shop-build", n) for n in ("build.py", "judge.py", "shopio.py")]
files += [os.path.join(TRYON, "scripts", "frame3d", n) for n in ("measure.py", "meshkit.py", "glb_io.py")]
with open(sys.argv[1], "w", encoding="utf-8") as f:
    f.write("frozen " + datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S") + "\n")
    for p in files:
        f.write(hashlib.sha256(open(p, "rb").read()).hexdigest() + "  " + os.path.relpath(p, TRYON) + "\n")
print(open(sys.argv[1], encoding="utf-8").read())
