"""Read several Shopify App Store listings of glasses try-on apps through fetch_page.py, and
print the parts that matter: rating, developer, launch date, description, plans.

Usage: C:\\Python313\\python.exe -I r1-shopify-eyewear-apps.py slug [slug ...]
Each slug is the part after apps.shopify.com/. Copies are saved by fetch_page.py as
work/pages/apps.shopify.com/r1-shopify-<slug>.txt
"""

import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT = os.path.dirname(HERE)
FETCH = os.path.join(HERE, "fetch_page.py")
PAGES = os.path.join(PROJECT, "work", "pages", "apps.shopify.com")


def block(lines, start_word, end_words, limit=40):
    """Lines from the first line equal to start_word up to a line starting with an end word."""
    out = []
    for index, line in enumerate(lines):
        if line.strip() == start_word:
            for follow in lines[index + 1:index + 1 + limit]:
                if any(follow.startswith(word) for word in end_words):
                    break
                out.append(follow)
            break
    return out


def after(lines, word, count=2):
    for index, line in enumerate(lines):
        if line.strip() == word:
            return lines[index + 1:index + 1 + count]
    return []


def main():
    sys.stdout.reconfigure(errors="replace")
    for slug in sys.argv[1:]:
        name = "r1-shopify-" + slug
        url = "https://apps.shopify.com/" + slug
        result = subprocess.run([sys.executable, "-I", FETCH, url, name, "--chars", "0"],
                                capture_output=True, text=True, errors="replace")
        status = [line for line in result.stdout.splitlines() if line.startswith("result:")]
        print("=" * 70)
        print(url, status[0] if status else result.stdout[-300:])
        path = os.path.join(PAGES, name + ".txt")
        if not os.path.exists(path):
            print("no copy saved")
            continue
        with open(path, encoding="utf-8") as handle:
            lines = handle.read().split("\n")
        title_lines = [line for line in lines[:120] if line.strip() and "Pricing" == line.strip()]
        print("rating:", " ".join(after(lines, "Rating", 2)))
        print("developer:", " ".join(after(lines, "Developer", 1)))
        print("launched:", " ".join(after(lines, "Launched", 1)))
        print("top price:", " ".join(after(lines, "Pricing", 1)))
        description = block(lines, "Next", ["Languages"], 25)
        print("description:")
        for line in description:
            print("   ", line[:300])
        plans = block(lines, "Choose the plan that best fits your business.", ["Recurring", "Reviews"], 60)
        print("plans:")
        for line in plans:
            if line.startswith("Prices in INR") or line.startswith("Learn more"):
                continue
            print("   ", line[:200])
        del title_lines


if __name__ == "__main__":
    main()
