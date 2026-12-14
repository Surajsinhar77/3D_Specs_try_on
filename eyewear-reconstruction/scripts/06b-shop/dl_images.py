"""Download product photos (binary) politely, for item 6b (internal R&D only).

Usage:
    C:\\Python313\\python.exe -I dl_images.py JOB.json

JOB.json is a list of {"url": ..., "dest": absolute path}. For each item, in order:
    1. Reads the host's robots.txt once (browser-like user agent). Rules of the "User-agent: *"
       group are applied with Google-style matching (* and $; longest match wins; Allow wins ties).
       If robots.txt answers 404 the host is treated as allowed (standard). Any other failure
       (403, timeout) STOPS that host: nothing is downloaded from it, and the reason is printed.
    2. Waits so that two requests to one host are at least 4 seconds apart.
    3. Downloads the raw bytes and writes them to dest (skips if dest already exists).
    4. Appends one line to try-ON/logs/fetch-log.csv: time,url,how,result,bytes.
Prints one line per item: result, bytes, SHA-256. Nothing is retried.
"""
import csv
import datetime
import hashlib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

TRYON = r"E:\hare krishna\stratup\try-ON"
FETCH_LOG = os.path.join(TRYON, "logs", "fetch-log.csv")
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/159.0 Safari/537.36 research-reader/1.0")
GAP = 4.0
_robots = {}
_last = {}


def log(url, how, result, nbytes):
    with open(FETCH_LOG, "a", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow([datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                                url, how, result, nbytes])


def pace(host):
    wait = GAP - (time.time() - _last.get(host, 0))
    if wait > 0:
        time.sleep(wait)
    _last[host] = time.time()


def parse_robots(text):
    groups, agents, rules, in_rules = [], [], [], False
    for raw in text.splitlines():
        line = raw.split("#", 1)[0].strip()
        if ":" not in line:
            continue
        key, val = [x.strip() for x in line.split(":", 1)]
        key = key.lower()
        if key == "user-agent":
            if in_rules:
                groups.append((agents, rules))
                agents, rules, in_rules = [], [], False
            agents.append(val.lower())
        elif key in ("allow", "disallow"):
            in_rules = True
            rules.append((key, val))
    if agents:
        groups.append((agents, rules))
    for ags, rls in groups:
        if "*" in ags:
            return rls
    return []


def rule_regex(path):
    anchored = path.endswith("$")
    if anchored:
        path = path[:-1]
    rx = "".join(".*" if ch == "*" else re.escape(ch) for ch in path)
    return re.compile("^" + rx + ("$" if anchored else ""))


def allowed(rules, path):
    best = None  # (length, is_allow)
    for kind, val in rules:
        if val == "":
            continue
        if rule_regex(val).match(path):
            cand = (len(val), kind == "allow")
            if best is None or cand[0] > best[0] or (cand[0] == best[0] and cand[1]):
                best = cand
    return True if best is None else best[1]


def robots_for(scheme, host):
    if host in _robots:
        return _robots[host]
    url = f"{scheme}://{host}/robots.txt"
    pace(host)
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=30) as r:
            text = r.read().decode("utf-8", "replace")
        state = ("rules", parse_robots(text))
        log(url, "robots-dl_images.py", "HTTP 200", len(text))
        print(f"robots {host}: read, {len(state[1])} rules for *")
    except urllib.error.HTTPError as e:
        log(url, "robots-dl_images.py", f"HTTP {e.code}", 0)
        if e.code == 404:
            state = ("rules", [])
            print(f"robots {host}: HTTP 404 -> no rules, allowed")
        else:
            state = ("stop", f"robots.txt HTTP {e.code}")
            print(f"robots {host}: HTTP {e.code} -> host STOPPED")
    except Exception as e:  # timeout, DNS
        log(url, "robots-dl_images.py", type(e).__name__, 0)
        state = ("stop", f"robots.txt {type(e).__name__}: {e}")
        print(f"robots {host}: {type(e).__name__} -> host STOPPED")
    _robots[host] = state
    return state


def main():
    with open(sys.argv[1], encoding="utf-8-sig") as f:
        job = json.load(f)
    total = 0
    for item in job:
        url, dest = item["url"], item["dest"]
        if os.path.exists(dest):
            print(f"EXISTS {dest}")
            continue
        p = urllib.parse.urlsplit(url)
        state = robots_for(p.scheme, p.netloc)
        if state[0] == "stop":
            print(f"SKIP {url}: {state[1]}")
            continue
        path = p.path + ("?" + p.query if p.query else "")
        if not allowed(state[1], path):
            log(url, "dl_images.py", "robots-disallowed", 0)
            print(f"DISALLOWED {url}")
            continue
        pace(p.netloc)
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA,
                                                       "Accept": "image/jpeg,image/png;q=0.9,*/*;q=0.5"})
            with urllib.request.urlopen(req, timeout=60) as r:
                data = r.read()
                ctype = r.headers.get("Content-Type", "")
        except urllib.error.HTTPError as e:
            log(url, "dl_images.py", f"HTTP {e.code}", 0)
            print(f"FAIL HTTP {e.code} {url}")
            continue
        except Exception as e:
            log(url, "dl_images.py", type(e).__name__, 0)
            print(f"FAIL {type(e).__name__} {url}")
            continue
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        with open(dest, "wb") as f:
            f.write(data)
        log(url, "dl_images.py", "HTTP 200", len(data))
        total += len(data)
        print(f"OK {len(data)} {hashlib.sha256(data).hexdigest()} {ctype} {dest}")
    print(f"TOTAL_BYTES {total}")


if __name__ == "__main__":
    main()
