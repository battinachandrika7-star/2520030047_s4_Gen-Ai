"""Sensitive-entity detection (Week 1).

Pattern rules find personal and secret data in free text. Each match becomes an
Entity with its position, type and sensitivity level.
"""
import re
from dataclasses import dataclass


@dataclass(frozen=True)
class Rule:
    name: str
    pattern: re.Pattern
    sensitivity: str


@dataclass(frozen=True)
class Entity:
    start: int
    end: int
    type: str
    value: str
    sensitivity: str


# Order matters: earlier rules win when two matches overlap.
RULES = [
    Rule("API_KEY", re.compile(r"\bsk-[A-Za-z0-9]{16,}\b"), "High"),
    Rule("EMAIL", re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"), "Medium"),
    Rule("CARD", re.compile(r"\b(?:\d{4}[ -]?){3}\d{4}\b"), "High"),
    Rule("AADHAAR", re.compile(r"\b\d{4}\s\d{4}\s\d{4}\b|\b\d{12}\b"), "High"),
    Rule("PAN", re.compile(r"\b[A-Za-z]{5}\d{4}[A-Za-z]\b"), "High"),
    Rule("PHONE", re.compile(r"(?:\+91[\s-]?)?\b\d{5}[\s-]?\d{5}\b"), "Medium"),
    Rule("NAME", re.compile(r"\b(?:Ravi|Anita|Priya|Rahul|Sree|Chandrika)\s[A-Z][a-z]+\b"), "Medium"),
]


def detect(text, rules=RULES):
    """Return the non-overlapping entities found in text, in reading order."""
    found = []
    for rule in rules:
        for m in rule.pattern.finditer(text or ""):
            start, end = m.span()
            if any(start < e.end and end > e.start for e in found):
                continue
            found.append(Entity(start, end, rule.name, m.group(), rule.sensitivity))
    return sorted(found, key=lambda e: e.start)
