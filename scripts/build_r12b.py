"""Build docs/research/r12b-developers-struggles.md from its parts.

Usage:
    C:\\Python313\\python.exe -I build_r12b.py

Reads, in work/r12b-parts/:
    header.md                the title and the words explained
    forums.md                blocks from GitHub issues and developer forums (ids G.fN)
    official-docs.md         blocks from official platform documents (ids G.dN)
    papers.md                blocks from research papers (ids G.pN)
    closing.md               the closing sections (optional)
A block starts with a line "**G.xN** ..." (G = group 1 to 7) and runs to the next block or
heading. Blocks are sorted into their group in the order forums, official docs, papers, and
numbered again G.1, G.2, ... The old ids met inside any text are changed to the new ones.
The map old -> new is written to work/r12b-parts/id-map.txt.
"""

import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PARTS = os.path.join(ROOT, "work", "r12b-parts")
OUT = os.path.join(ROOT, "docs", "research", "r12b-developers-struggles.md")

GROUPS = {
    1: "Face tracking (jitter, fast moves, large turns, low light, glasses wearers, hair)",
    2: "Placement and true size",
    3: "Occlusion (arms behind the ears, hair)",
    4: "Rendering (lenses, transparency, light, thin frames)",
    5: "Browsers, cameras and devices (iPhone Safari, in-app browsers, permissions, "
       "low-end Android, memory, WebGL / WebGPU, download size)",
    6: "Performance and battery",
    7: "Testing and measuring quality",
}

START = re.compile(r"^\*\*([1-7])\.([fdp]\d+)\*\*")
OLD_ID = re.compile(r"\b([1-7])\.([fdp]\d+)\b")


def read(name):
    path = os.path.join(PARTS, name)
    if not os.path.exists(path):
        return ""
    with open(path, encoding="utf-8") as handle:
        return handle.read()


def blocks_of(text):
    found = []
    current = None
    for line in text.splitlines():
        match = START.match(line)
        if match:
            if current:
                found.append(current)
            current = {"group": int(match.group(1)), "old": match.group(1) + "." + match.group(2),
                       "lines": [line]}
        elif line.startswith("#"):
            if current:
                found.append(current)
            current = None
        elif current is not None:
            current["lines"].append(line)
    if current:
        found.append(current)
    for block in found:
        while block["lines"] and not block["lines"][-1].strip():
            block["lines"].pop()
    return found


def main():
    all_blocks = []
    for name in ("forums.md", "official-docs.md", "papers.md"):
        all_blocks.extend(blocks_of(read(name)))
    mapping = {}
    by_group = {g: [] for g in GROUPS}
    for block in all_blocks:
        by_group[block["group"]].append(block)
    for group, blocks in by_group.items():
        for number, block in enumerate(blocks, start=1):
            mapping[block["old"]] = f"{group}.{number}"

    def renumber(text):
        return OLD_ID.sub(lambda m: mapping.get(m.group(0), m.group(0)), text)

    out = [renumber(read("header.md").rstrip()), ""]
    for group, title in GROUPS.items():
        out.append(f"## {group}. {title}")
        out.append("")
        if not by_group[group]:
            out.append("Nothing found yet.")
            out.append("")
        for block in by_group[group]:
            out.append(renumber("\n".join(block["lines"])))
            out.append("")
    closing = read("closing.md").strip()
    if closing:
        out.append(renumber(closing))
        out.append("")
    text = "\n".join(out)
    text = text.replace("docs/07-RD-REPORT.md", "docs/07-LIVE-3D-GLASSES-TRY-ON-RESEARCH-REPORT.md")
    with open(OUT, "w", encoding="utf-8") as handle:
        handle.write(text)
    with open(os.path.join(PARTS, "id-map.txt"), "w", encoding="utf-8") as handle:
        for old, new in mapping.items():
            handle.write(f"{old} -> {new}\n")
    counts = ", ".join(f"group {g}: {len(b)}" for g, b in by_group.items())
    print(f"written {OUT}: {len(all_blocks)} blocks ({counts})")


if __name__ == "__main__":
    main()
