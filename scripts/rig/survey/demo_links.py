"""Print the address behind "View demo store" in saved Shopify listing pages, without the
store pass (the "_bt=" part), so no token is printed or written.

Usage: C:\\Python313\\python.exe -I demo_links.py FILE.html ...
"""
import re
import sys

for path in sys.argv[1:]:
    with open(path, encoding="utf-8", errors="replace") as handle:
        text = handle.read().replace("\n", " ")
    found = re.findall(r'href="([^"]+)"[^>]*>\s*View demo store', text)
    clean = sorted({re.sub(r"[?&]_bt=[^&]*", "", url) for url in found})
    print(path.split("\\")[-1].split("/")[-1], "->", ", ".join(clean) or "none")
