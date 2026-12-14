"""Checker v4: confirm that old wordings are gone from docs/07 and new ones are present (read only).

Usage: C:\\Python313\\python.exe scripts\\checker\\check_v4_edits.py <path to docs/07>
Also prints whether anything before section 13 or from section 16 on contains a "checker v4" note
(it should not: checker v4 edits only sections 13 to 15).
"""
import sys

path = sys.argv[1]
text = open(path, encoding="utf-8").read()
# Unwrap lines so phrases that cross a line break still match.
flat = " ".join(part.strip() for part in text.split("\n"))

OLD = [
    "any product or paper that shows the frame moving",
    "is about the arms when the head moves",
    "Meta sells its display glasses only after an in-store fitting",
    "shift glasses-shaped devices enough to add",
    "Warby Parker: on low or flat nose bridges",
    "scores such as cheek-raise and jaw-open",
    "Most good single-camera 3D face methods",
    "Our test head can be made to smile",
    "using time (4D) truly helps three deep problems",
    "Snap already hides the arms",
    "live glasses removal still broke in hard light",
    "so the size cannot jump",
    "nobody has shown it live",
    "Google's face model page puts faces",
    "is not shown by anyone at low cost",
    "A home study found one false trigger",
    "one read as an abstract only",
    "which every maker says fails",
    "Active patents near this",
    "by r13d's reading of file headers; not checked",
    "Fittingbox, the market leader",
    "The leader's own measuring tool",
    "gives every face the same size",
    "about 10% different in each of three sessions",
    "Shaking (jitter) is left to each builder",
    "so no smoothing at all (one developer's report",
    "stops shaking without lag",
    "the issue was closed as \"stale\", not fixed",
    "3D engines have no simple switch",
    "not a solved, tested problem",
    "the leader added a low-quality switch",
    "From May 2024 to",
    "Jeeliz gave up its hand-made",
    "Shops' own 3D frames arrive at",
    "Fittingbox, which makes frames itself",
    "Links opened inside Instagram or Facebook",
    "advance work for each new iPhone system",
    "refused to start on a camera that did",
    "Running the face model on the graphics chip",
    "Kit makers test on top phones only",
    "Every maker names where its removal fails",
    "A large face-tracking kit maker",
    "the leader's changelog",
    "The consent screen alone twice stopped",
    "Builders lost their work when Meta",
    "and is rarely measured",
    "Google closed an iPhone crash report",
    "Browsers' fake cameras",
    "Very few teams in the world have built",
    "Still open even at the leader",
    "Hit by Fittingbox, Warby Parker, Jeeliz",
    "the leader sells shadows",
    "the leader worked on it",
    "every maker read here",
    "weeks per batch at the leader",
    "visible on every turn",
    "the leader's recorded work",
    "The leader's most-fixed feature",
]
NEW = [
    "simulates or shows the virtual frame",
    "in two of the four set-ups",
    "52 ARKit expression blendshapes",
    "could be made to smile and talk",
    "From January 2024 to August 2026",
    "This is fixed in MediaPipe Tasks iOS 1.2.3",
    "overcame this challenge",
    "not a face model",
    "both read as abstracts only",
    "Each of the three makers whose words we read",
    "checked by checker v4 (docs/09)",
]
bad = 0
for p in OLD:
    if p in flat:
        print("OLD STILL PRESENT:", p)
        bad += 1
for p in NEW:
    if p not in flat:
        print("NEW MISSING:", p)
        bad += 1
s13 = text.index("## 13. 4D")
s16 = text.index("## 16. Sources")
outside = text[:s13].count("checker v4") + text[s16:].count("checker v4")
print("checker v4 notes outside sections 13 to 15:", outside)
inside = text[s13:s16]
print("Checked lines in 13 to 15:", inside.count("- **Checked:**"))
print("of them by checker v4:", inside.count("- **Checked:** checked by checker v4")
      + inside.count("- **Checked:** CONFIRMED by checker v4"))
print("table rows (|---) in 13 to 15:", inside.count("|---"))
print("problems:", bad)
