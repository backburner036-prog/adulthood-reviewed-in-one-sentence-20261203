#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence — make.fun entry.

Prints one sentence, in the voice of a product review of being an adult:
the emergency contact, the plumber's first call, and the adult saying
"we have food at home" — nobody asked, nobody trained me.

Deterministic: same input file always produces the same bytes out.
"""

import os

ENTRY_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def load_entry() -> str:
    with open(ENTRY_PATH, "r", encoding="utf-8") as f:
        text = f.read()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 160, f"entry must be 1-160 chars, got {len(text)}"
    assert len(text.split()) <= 25, f"entry must be at most 25 words, got {len(text.split())}"
    return text


def main() -> None:
    text = load_entry()
    print(text)
    os.makedirs("/output", exist_ok=True)
    # Write exactly the line: no trailing newline, so the file's bytes
    # are the entry itself (gate: 1-160 UTF-8 chars, not only whitespace).
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Self-check: read back and confirm byte-identical, single line.
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    assert raw.decode("utf-8") == text, "entry.txt does not match the final line"
    assert not raw.endswith(b"\n"), "entry must not end with a newline"


if __name__ == "__main__":
    main()
