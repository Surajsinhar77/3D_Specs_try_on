"""Tests about the tests: every test documented; no test removed or replaced without evidence."""
from framework import test, load, REGISTRY

FIELDS = ("status", "input", "expected", "reason", "evidence", "challenge", "history")


@test("M01", "meta", "FORMAT", "2026-12-15", "every test has input, expected, reason, evidence, challenge, history", "tests/cases.json")
def _():
    cases = load("tests/cases.json")["cases"]; f = []
    for t in REGISTRY:
        c = cases.get(t["id"])
        if c is None:
            f.append(f"{t['id']}: no entry in cases.json"); continue
        for k in FIELDS:
            if not c.get(k):
                f.append(f"{t['id']}: empty '{k}'")
    return f


@test("M03", "meta", "FORMAT", "2026-12-16", "every test id is unique and cases.json has no duplicate key (a duplicate silently replaces another part's record)",
      "found 2026-12-16: look tests were first named L01-L07, clashing with the lens tests; M01/M02 did not see it")
def _():
    import collections, json
    from framework import ROOT
    f = [f"{i}: test id used {n} times" for i, n in collections.Counter(t["id"] for t in REGISTRY).items() if n > 1]
    dup = []
    def hook(pairs):
        dup.extend(k for k, n in collections.Counter(k for k, _ in pairs).items() if n > 1)
        return dict(pairs)
    json.loads((ROOT / "tests/cases.json").read_text(encoding="utf-8"), object_pairs_hook=hook)
    return f + [f"cases.json duplicate key {k}" for k in dup]


@test("M02", "meta", "FORMAT", "2026-12-15", "no test removed; a retired test has a history entry with evidence", "tests/cases.json")
def _():
    cases = load("tests/cases.json")["cases"]; ids = {t["id"] for t in REGISTRY}; f = []
    for k, c in cases.items():
        if c.get("status") == "retired":
            last = (c.get("history") or [{}])[-1]
            if not (last.get("evidence") and last.get("by")):
                f.append(f"{k}: retired without evidence and decision in history")
        elif k not in ids:
            f.append(f"{k}: active case but no test runs it (removed?)")
    return f
