#!/usr/bin/env python3
"""Tiny Parking Attendant.

Write the one-line excuse entry to entry.txt.

Competition: u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf
Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
not only white space, as a single line.
"""
import argparse
import os
import sys

ENTRY = (
    "Sorry, my neighbour's cat sat on my car keys like a tiny parking "
    "attendant and refused to validate my ticket."
)
MAX_CHARS = 140


def resolve_output(raw):
    """--output naming a .txt file is the file itself; otherwise it is a
    directory to join with entry.txt. Without --output, fall back to
    MAKEFUN_OUTPUT_DIR, then to /output/entry.txt."""
    if raw:
        return raw if raw.endswith(".txt") else os.path.join(raw, "entry.txt")
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return os.path.join(env, "entry.txt")
    return "/output/entry.txt"


def validate(text):
    """Raise ValueError if text breaks the gate. Real checks, not asserts,
    so they still run under `python -O`."""
    if not text or not text.strip():
        raise ValueError("entry must be non-empty and not only white space")
    if text.strip() != text:
        raise ValueError("entry must be unpadded")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit {MAX_CHARS}")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default=None,
                        help="Output directory or entry.txt path")
    parser.add_argument("--input", default=None,
                        help="Accepted for starter-contract compatibility; unused")
    args = parser.parse_args(argv)

    validate(ENTRY)

    out = resolve_output(args.output)
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)  # exact text, no trailing newline
    os.chmod(out, 0o644)

    # Verify what landed on disk matches exactly, byte for byte, so a
    # short or mangled write fails loudly instead of reaching the gate.
    with open(out, "rb") as f:
        if f.read() != ENTRY.encode("utf-8"):
            raise ValueError("written entry does not match source text")
    print(f"wrote {out} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
