"""Group every entry of Fittingbox's VTO Advanced changelog by kind of struggle (researcher r12a).

Usage:
    C:\\Python313\\python.exe -I scripts\\r12a_group_fittingbox_changelog.py work\\pages\\fittingbox.com\\fittingbox-help-changelogs.txt

Reads the saved text copy of https://fittingbox.com/en/resources/help-center/changelogs, splits it
into entries (version, date as written, Fittingbox's own label, text), puts each entry into one kind
by the first matching keyword rule below, and prints the count per kind and every entry per kind.
The rules are keyword rules written before the run; an entry can land in only one kind.
"""

import re
import sys

LABELS = {
    "ui behavior", "internal changes", "internal change", "ui elements", "ui element",
    "general behavior", "new feature", "feature", "new feature/ui elements", "callback",
    "fixed callback", "instance method", "parameter", "vto translations", "translations",
}

# (kind, words); the first kind whose word appears in the entry text (lower case) wins.
RULES = [
    ("analytics and monitoring", ["analytics", "monitoring", "tracking of internal states",
                                  "new events", "user feedback feature"]),
    ("glasses removal", ["removal", "romoval"]),
    ("consent screen", ["disclaimer", "consent"]),
    ("true size", ["pupillary", "size guarantee", "size calculation", "right scale"]),
    ("face tracking and detection", ["tracking", "detection", "detected", "positioning guide",
                                     "positioning arrows", "guidance"]),
    ("placement on the face", ["positioning option", "lower on the face"]),
    ("3D frame missing or not found", ["frame not", "unavailable frame", "unknown frame",
                                       "invalid frame", "frame id", "frames identifier",
                                       "not available", "items are invalid"]),
    ("shop screen (carousel, buttons, viewer)", ["carousel", "viewer camera", "recenter camera",
                                                 "viewerdefaultposition",
                                                 "viewercameraposition"]),
    ("rendering (lenses, shadows, textures)", ["shadow", "lens", "texture", "reflection",
                                               "photochrom", "resolution", "lower quality"]),
    ("loading and network", ["loader", "loading", "connexion", "connection", "size of the libraries",
                             "starting time"]),
    ("devices, browsers and camera", ["ios", "ipad", " mac", "camera", "black", "mobile", "device",
                                      "webassembly", "screen size", "scaled"]),
    ("translations", ["translation", "language", "localization", "font", "hindi"]),
    ("integration into the shop's page (API, callbacks, console)", [
        "console", "callback", "instance", "vuejs", "apikey", "startvto", "stopvto", "crash",
        "restart", "parameter", "defaultmode", "method", "logging", "iframe", "stopped",
        "preparatory", "core engine", "internal engine", "processings", "logs"]),
    ("shop screen (carousel, buttons, viewer)", ["carousel", "cart", "button", "cta", "watermark",
                                                 "viewer", "materials bar", "error message",
                                                 "data-style", "view product", "switch"]),
]


def parse(path):
    lines = [l.strip() for l in open(path, encoding="utf-8").read().splitlines()]
    entries = []
    version = date = label = None
    text = []

    def flush():
        if version and label and text:
            entries.append((version, date, label, " ".join(text)))

    for line in lines:
        m = re.match(r"^VERSION\s+(\S+)\s+-\s+(\S+)", line)
        if m:
            flush()
            version, date, label, text = m.group(1), m.group(2), None, []
            continue
        if line.startswith("Was this article helpful"):
            flush()
            break
        if version is None:
            continue
        if line.lower() in LABELS:
            flush()
            label, text = line, []
            continue
        if line:
            text.append(line)
    return entries


def kind_of(version, label, text):
    t = text.lower()
    if version == "10.0.0" and label.lower() in ("instance method", "callback", "parameter"):
        return "integration: v10.0.0 interface rewrite (names listed)"
    for kind, words in RULES:
        if any(w in t for w in words):
            return kind
    if label.lower() in ("instance method", "callback", "parameter", "fixed callback"):
        return "integration into the shop's page (API, callbacks, console)"
    return "other"


def main():
    entries = parse(sys.argv[1])
    groups = {}
    for v, d, lab, txt in entries:
        groups.setdefault(kind_of(v, lab, txt), []).append((v, d, lab, txt))
    print("entries:", len(entries))
    print("versions:", len({e[0] for e in entries}))
    fixes = [e for e in entries if re.search(r"\bfix", e[3], re.I)]
    print("entries whose text says fix/fixed:", len(fixes))
    print()
    for kind, items in sorted(groups.items(), key=lambda kv: -len(kv[1])):
        nfix = sum(1 for e in items if re.search(r"\bfix", e[3], re.I))
        print(f"== {kind}: {len(items)} entries ({nfix} say fix)")
        for v, d, lab, txt in items:
            print(f"   {v} ({d}) [{lab}] {txt[:170]}")
        print()


if __name__ == "__main__":
    main()
