"""Count issue titles by theme in saved GitHub issue-list pages (a rough count by keywords).

Usage:
    C:\\Python313\\python.exe -I r12b_count_themes.py FILE.txt [FILE.txt ...]
Each title is matched against keyword lists (case ignored); one title can fall in several
themes. Prints per theme: the count and the issue numbers. Titles only, not the issue text.
"""

import re
import sys

REF = re.compile(r"^([\w.-]+/[\w.-]+)#(\d+)\s.*?(opened|closed)\s+on\s+(\w+ \d+, \d{4})")
THEMES = {
    "camera / webcam / video resolution": r"camera|webcam|video|resolution|getusermedia",
    "browser or device (Safari, iOS, Chrome, Android, mobile)": r"safari|ios|chrome|android|mobile|firefox",
    "3D model of the glasses (adding frames, file format)": r"model|glb|gltf|json|3d|frame|sku|glasses",
    "setting it up in an app or web framework": r"next|react|vue|npm|build|integrat|jquery|dotnet|module|load|resolve|install",
    "tracking quality (jitter, distance, tilt)": r"jitter|far|distance|tilt|stabil|flicker|stretch",
    "speed or GPU load": r"gpu|performance|slow|benchmark|fps",
}


def main():
    titles = []
    for path in sys.argv[1:]:
        with open(path, encoding="utf-8", errors="replace") as handle:
            lines = [line.strip() for line in handle]
        for index, line in enumerate(lines):
            match = REF.match(line)
            if match and index:
                titles.append((match.group(1) + "#" + match.group(2), lines[index - 1]))
    print(f"{len(titles)} titles read")
    for theme, pattern in THEMES.items():
        hits = [ref for ref, title in titles if re.search(pattern, title, re.I)]
        print(f"{len(hits):3d}  {theme}: {', '.join(hits)}")


if __name__ == "__main__":
    main()
