#!/usr/bin/env python3
"""Entry for make.fun: Sorry, I Heard That Wrong.

Writes the smart speaker's one-line apology to /output/entry.txt.
"""
import os

ENTRY = "Sorry, I heard 'lights off' as 'life's off' — same thing, honestly, it's 2 a.m. and you're still scrolling."

def validate(text):
    """Mirror the sealed gate: UTF-8 text of 1-140 chars, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry must be str")
    if not (1 <= len(text) <= 140):
        raise ValueError("entry must be 1-140 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")
    return True

def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
