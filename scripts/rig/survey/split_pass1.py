"""Move the pictures of a burst that started before a given clock time into FOLDER/pass1-failed/.

Usage: C:\\Python313\\python.exe -I split_pass1.py HH:MM:SS FOLDER ...
Used for the light folders where the first scripted pass failed (03:31-03:54) and the second
pass (from 03:57) wrote into the same folder.
"""
import json
import os
import sys

limit = sys.argv[1]
for folder in sys.argv[2:]:
    moved = 0
    for name in os.listdir(folder):
        if not (name.startswith("burst-") and name.endswith(".json")):
            continue
        path = os.path.join(folder, name)
        with open(path, encoding="utf-8") as handle:
            record = json.load(handle)
        if record["started"] >= limit:
            continue
        target = os.path.join(folder, "pass1-failed")
        os.makedirs(target, exist_ok=True)
        for shot in record["shots"]:
            source = os.path.join(folder, shot["file"])
            if os.path.exists(source):
                os.replace(source, os.path.join(target, shot["file"]))
                moved += 1
        os.replace(path, os.path.join(target, name))
    print(f"{folder}: moved {moved} pictures")
