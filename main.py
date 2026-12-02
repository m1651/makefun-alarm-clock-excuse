#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse.

Writes a single-line excuse, spoken by the alarm clock itself, to
/output/entry.txt (falling back to a local output/entry.txt if /output
is not writable). Gate: 1-100 UTF-8 characters, not only whitespace.
"""

import os

ENTRY = "I did ring \u2014 at 7. You hit snooze so hard I filed for workers' comp."

MIN_CHARS = 1
MAX_CHARS = 100


def main() -> None:
    text = ENTRY
    assert isinstance(text, str)
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"entry is {len(text)} chars, gate requires {MIN_CHARS}-{MAX_CHARS}"
    )
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"

    out_path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)

    print(text)
    print(f"[{len(text)} chars, {len(text.encode('utf-8'))} bytes -> {out_path}]")


if __name__ == "__main__":
    main()
