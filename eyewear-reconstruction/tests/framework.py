"""Tiny test framework for eyewear-reconstruction (no outside packages).

Every test is registered with: id, part, kind, added (date), why, evidence.
Kinds: PHYSICS (rule that must hold on every spec), KNOWN (fixed known case with expected result),
SNAPSHOT (close to the last accepted result), EXCEPTION (warnings allowed only if listed in exceptions.json),
CROSS (between parts), FORMAT (data present and well-formed).
A test function returns a list of failure strings (empty list = pass).
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]           # eyewear-reconstruction/
TESTS = Path(__file__).resolve().parent
REGISTRY = []


def test(id, part, kind, added, why, evidence):
    def deco(fn):
        REGISTRY.append(dict(id=id, part=part, kind=kind, added=added, why=why, evidence=evidence, fn=fn))
        return fn
    return deco


def load(rel):
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


def exceptions():
    return load("tests/exceptions.json")


def allowed(key, spec):
    """True if (key, spec) is in the listed exceptions."""
    return any(e["key"] == key and e["spec"] == spec for e in exceptions()["exceptions"])


def num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)
