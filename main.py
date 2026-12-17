#!/usr/bin/env python3
"""The Cold-Email Subject Line Formula.

Brief: a single reusable fill-in subject-line formula for a cold
email, together with one filled example, in fewer than 40 words
in total. Practical, specific, reusable for another recipient.
Hand-written 2026-12-17; word count verified locally (22).
"""
import os
from pathlib import Path

TEXT = """Formula: [First name], [their recent win] + [one costly gap]?
Example: Maya, congrats on the Berlin launch - who owns churn there?"""


def main():
    assert len(TEXT.split()) < 40, len(TEXT.split())
    assert "Formula:" in TEXT and "Example:" in TEXT
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)  # win plus gap, one question


if __name__ == "__main__":
    main()
