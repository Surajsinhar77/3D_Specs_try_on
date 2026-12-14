"""Read one web page for the try-on research, and keep a copy inside this project folder.

Usage (run from anywhere; Python's standard library only, so it runs with -I):
    C:\\Python313\\python.exe -I fetch_page.py URL NAME [--render] [--grep WORD ...] [--chars N]

    URL      the page to read
    NAME     a short file name for the copy, e.g. fittingbox-technology
    --render load the page in headless Chrome first (for pages built by script)
    --grep   print only the lines holding one of these words (case ignored), with one line
             of context; without it the first --chars letters of the text are printed
    --chars  how much text to print without --grep (default 6000)
    --max-lines  the most matching lines to print with --grep (default 60)

What it does, in order:
    1. Reads the site's robots.txt (once per site, kept for the run) and stops if the page
       is disallowed for this reader.
    2. Waits so that two requests to one site are at least 4 seconds apart.
    3. Fetches the page (or renders it in Chrome with --render).
    4. Saves the page as work/pages/<site>/<NAME>.html and its text as <NAME>.txt.
    5. Adds one line to logs/fetch-log.csv: time, URL, how fetched, result, bytes.
    6. Prints the title, the description and the text (or the matching lines).

A refusal or an error is saved and logged too, whole, and printed; nothing is retried.
"""

import csv
import datetime
import html
import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import urllib.robotparser
from html.parser import HTMLParser

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES_DIR = os.path.join(PROJECT, "work", "pages")
# Several readers may run at once (the owner allowed several agents), so each Chrome run gets
# its own profile and temporary folder, removed when the run ends, and each site its own
# small timing file.
CHROME_RUNS_DIR = os.path.join(PROJECT, "work", "chrome-runs")
PACE_DIR = os.path.join(PAGES_DIR, "_pace")
LOG_DIR = os.path.join(PROJECT, "logs")
FETCH_LOG = os.path.join(LOG_DIR, "fetch-log.csv")
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
USER_AGENT = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
              "(KHTML, like Gecko) Chrome/159.0 Safari/537.36 research-reader/1.0")
SECONDS_BETWEEN_REQUESTS = 4.0
BLOCK_TAGS = {"p", "div", "br", "li", "ul", "ol", "h1", "h2", "h3", "h4", "h5", "h6",
              "tr", "td", "th", "section", "article", "header", "footer", "table", "dt", "dd"}
SKIP_TAGS = {"script", "style", "noscript", "svg", "template"}


class TextOnly(HTMLParser):
    """Collects the visible text of a page, one block per line, and its title and description."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []
        self.skip_depth = 0
        self.in_title = False
        self.title = ""
        self.description = ""

    def handle_starttag(self, tag, attrs):
        if tag in SKIP_TAGS:
            self.skip_depth += 1
        if tag == "title":
            self.in_title = True
        if tag == "meta":
            found = dict(attrs)
            key = (found.get("name") or found.get("property") or "").lower()
            if key in ("description", "og:description") and not self.description:
                self.description = found.get("content") or ""
        if tag in BLOCK_TAGS:
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in SKIP_TAGS and self.skip_depth > 0:
            self.skip_depth -= 1
        if tag == "title":
            self.in_title = False
        if tag in BLOCK_TAGS:
            self.parts.append("\n")

    def handle_data(self, data):
        if self.in_title:
            self.title += data
            return
        if self.skip_depth == 0:
            self.parts.append(data)

    def text(self):
        joined = "".join(self.parts)
        lines = [re.sub(r"\s+", " ", line).strip() for line in joined.split("\n")]
        kept = []
        for line in lines:
            if line and (not kept or kept[-1] != line):
                kept.append(line)
        return "\n".join(kept)


def now_text():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def log_line(url, how, result, size):
    os.makedirs(LOG_DIR, exist_ok=True)
    is_new = not os.path.exists(FETCH_LOG)
    with open(FETCH_LOG, "a", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        if is_new:
            writer.writerow(["time", "url", "how", "result", "bytes"])
        writer.writerow([now_text(), url, how, result, size])


def robots_allows(url):
    parts = urllib.parse.urlsplit(url)
    robots_url = f"{parts.scheme}://{parts.netloc}/robots.txt"
    reader = urllib.robotparser.RobotFileParser()
    try:
        request = urllib.request.Request(robots_url, headers={"User-Agent": USER_AGENT})
        with urllib.request.urlopen(request, timeout=20) as answer:
            body = answer.read().decode("utf-8", errors="replace")
        reader.parse(body.splitlines())
        allowed = reader.can_fetch(USER_AGENT, url)
        return allowed, f"robots.txt read ({len(body)} letters)"
    except urllib.error.HTTPError as error:
        if error.code in (404, 410):
            return True, f"no robots.txt (HTTP {error.code})"
        return True, f"robots.txt not readable (HTTP {error.code}); page tried once"
    except Exception as error:  # a site without a readable robots.txt is read once, and the line says so
        return True, f"robots.txt not readable ({type(error).__name__}); page tried once"


def wait_for_pace(site):
    os.makedirs(PACE_DIR, exist_ok=True)
    pace_file = os.path.join(PACE_DIR, re.sub(r"[^a-z0-9.-]", "_", site) + ".txt")
    last = 0.0
    try:
        with open(pace_file, encoding="utf-8") as handle:
            last = float(handle.read().strip() or 0)
    except (OSError, ValueError):
        last = 0.0
    gap = time.time() - last
    if gap < SECONDS_BETWEEN_REQUESTS:
        time.sleep(SECONDS_BETWEEN_REQUESTS - gap)
    with open(pace_file, "w", encoding="utf-8") as handle:
        handle.write(str(time.time()))


def fetch_plain(url):
    request = urllib.request.Request(url, headers={
        "User-Agent": USER_AGENT,
        "Accept": "text/html,application/xhtml+xml",
        "Accept-Language": "en",
    })
    try:
        with urllib.request.urlopen(request, timeout=40) as answer:
            body = answer.read()
            charset = answer.headers.get_content_charset() or "utf-8"
            return answer.status, body.decode(charset, errors="replace")
    except urllib.error.HTTPError as error:
        body = error.read().decode("utf-8", errors="replace")
        return error.code, body


def fetch_rendered(url):
    run_dir = os.path.join(CHROME_RUNS_DIR, f"run-{os.getpid()}-{int(time.time() * 1000)}")
    profile_dir = os.path.join(run_dir, "profile")
    tmp_dir = os.path.join(run_dir, "tmp")
    os.makedirs(profile_dir, exist_ok=True)
    os.makedirs(tmp_dir, exist_ok=True)
    environment = dict(os.environ)
    environment["TEMP"] = tmp_dir
    environment["TMP"] = tmp_dir
    command = [CHROME, "--headless=new", "--disable-gpu", "--no-first-run",
               "--no-default-browser-check", f"--user-data-dir={profile_dir}",
               f"--user-agent={USER_AGENT}", "--virtual-time-budget=15000",
               "--dump-dom", url]
    try:
        finished = subprocess.run(command, capture_output=True, timeout=120, env=environment)
    finally:
        shutil.rmtree(run_dir, ignore_errors=True)
    body = finished.stdout.decode("utf-8", errors="replace")
    status = 200 if body.strip() else 0
    return status, body


def main():
    # The Windows console cannot show every character; show a "?" instead of stopping.
    sys.stdout.reconfigure(errors="replace")
    arguments = sys.argv[1:]
    if len(arguments) < 2:
        print(__doc__)
        return 2
    url, name = arguments[0], arguments[1]
    render = "--render" in arguments
    grep_words = []
    chars = 6000
    if "--grep" in arguments:
        index = arguments.index("--grep") + 1
        while index < len(arguments) and not arguments[index].startswith("--"):
            grep_words.append(arguments[index].lower())
            index += 1
    if "--chars" in arguments:
        chars = int(arguments[arguments.index("--chars") + 1])
    max_lines = 60
    if "--max-lines" in arguments:
        max_lines = int(arguments[arguments.index("--max-lines") + 1])

    site = urllib.parse.urlsplit(url).netloc.lower()
    allowed, robots_note = robots_allows(url)
    print(f"[{now_text()}] {url}")
    print(f"robots: {robots_note}; allowed: {allowed}")
    how = "chrome-render" if render else "plain"
    if not allowed:
        log_line(url, how, "skipped: robots.txt disallows", 0)
        print("NOT FETCHED: the site's robots.txt disallows this page.")
        return 1

    wait_for_pace(site)
    try:
        status, body = fetch_rendered(url) if render else fetch_plain(url)
    except Exception as error:
        log_line(url, how, f"error: {type(error).__name__}: {error}", 0)
        print(f"ERROR: {type(error).__name__}: {error}")
        return 1

    folder = os.path.join(PAGES_DIR, re.sub(r"[^a-z0-9.-]", "_", site))
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, name + ".html"), "w", encoding="utf-8") as handle:
        handle.write(body)
    reader = TextOnly()
    reader.feed(body)
    text = reader.text()
    with open(os.path.join(folder, name + ".txt"), "w", encoding="utf-8") as handle:
        handle.write(text)
    log_line(url, how, f"HTTP {status}", len(body.encode("utf-8")))

    print(f"result: HTTP {status}; page {len(body):,} letters; text {len(text):,} letters")
    print(f"saved: {os.path.join(folder, name)}.html and .txt")
    print(f"title: {html.unescape(reader.title.strip())}")
    print(f"description: {reader.description.strip()}")
    print("-" * 60)
    if grep_words:
        lines = text.split("\n")
        shown = set()
        matched = 0
        for number, line in enumerate(lines):
            if any(word in line.lower() for word in grep_words):
                matched += 1
                if len(shown) >= max_lines:
                    continue
                for keep in (number - 1, number, number + 1):
                    if 0 <= keep < len(lines) and keep not in shown:
                        shown.add(keep)
                        print(f"{keep + 1:5}: {lines[keep][:400]}")
        print(f"({matched} matching lines; {len(shown)} lines shown of {len(lines)})")
    else:
        print(text[:chars])
        if len(text) > chars:
            print(f"... ({len(text) - chars:,} more letters in the .txt)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
