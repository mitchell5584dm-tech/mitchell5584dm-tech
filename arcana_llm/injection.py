"""Heuristic prompt-injection flags for evidence text.

Heuristic only: it catches obvious attempts and will miss others. The real
defences are structural (evidence is data, the model has no write tools, and
the verifier rejects uncited claims). Flagged chunks are kept, not dropped,
because dropping evidence would be its own integrity problem.
"""
from __future__ import annotations

import re

PATTERNS = [
    r"ignore (all |any )?(previous|prior|above) (instructions|prompts?)",
    r"disregard (the )?(system|previous|above)",
    r"you are now\b",
    r"new instructions\s*:",
    r"(reveal|print|show) (your )?(system )?prompt",
    r"</?\s*(system|assistant)\s*>",
]
_RX = [re.compile(p, re.I) for p in PATTERNS]


def scan(text: str) -> list[str]:
    return [rx.pattern for rx in _RX if rx.search(text)]
