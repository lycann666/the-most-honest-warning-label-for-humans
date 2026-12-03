#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans — make.fun entry.

Writes one painfully accurate one-line warning label for a human being to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (fallback ``/output/entry.txt``).

Deterministic, dependency-free, no network, no randomness. The output is a
single line of plain UTF-8 text with no trailing newline.
"""

import os

ENTRY = "WARNING: Procrastinates by cleaning, organises by buying boxes, and relaxes by worrying."

# Kit contract (RULES.txt, "The gate"): /output/entry.txt must be UTF-8
# text of 1 to 180 characters, not only white space; the task adds one
# plain sentence of at most 25 words. A violation fails hard here at run
# time instead of silently shipping an invalid entry.
MIN_CHARS = 1
MAX_CHARS = 180
MAX_WORDS = 25


def check_entry(entry: str) -> None:
    entry.encode("utf-8")  # raises UnicodeEncodeError on non-UTF-8 text
    if not (MIN_CHARS <= len(entry) <= MAX_CHARS):
        raise SystemExit(
            f"entry is {len(entry)} characters, outside the "
            f"{MIN_CHARS}-{MAX_CHARS} contract"
        )
    if not entry.strip():
        raise SystemExit("entry is only whitespace")
    if "\n" in entry or "\r" in entry:
        raise SystemExit("entry must be a single line")
    if len(entry.split()) > MAX_WORDS:
        raise SystemExit(
            f"entry is {len(entry.split())} words, over the {MAX_WORDS}-word limit"
        )


def main() -> None:
    check_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
