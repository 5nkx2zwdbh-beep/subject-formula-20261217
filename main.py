#!/usr/bin/env python3
"""Cold email subject formula plus example, fewer than 40 words total. Hand-written 2026-12-17; verified locally against the brief."""
import os
from pathlib import Path

TEXT = 'Formula: [First name], [their recent win] + [one costly gap]?\nExample: Maya, congrats on the Berlin launch - who owns churn there?'


def main():
    assert len(TEXT.split()) < 40
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
