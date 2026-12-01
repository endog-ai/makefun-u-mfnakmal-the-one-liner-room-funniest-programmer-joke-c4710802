#!/usr/bin/env python3
"""The One-Liner Room: Funniest Programmer Joke.

Writes a single programmer one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Standard library only; deterministic; no network.
"""

import os
import sys

JOKE = "My code worked on the first try, so I spent the rest of the day figuring out what I broke."

MAX_CHARS = 140


def main() -> int:
    text = JOKE
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    if "\n" in text.strip():
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read-back verification: the file on disk must be exactly the joke.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        print("read-back mismatch: entry.txt differs from the joke", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} characters to {path} (read-back verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
