#!/usr/bin/env python3
"""Last Slice, One Line — make.fun entry (u-adzinsyariif-last-slice-one-line-12be72c5).

Writes one original line, in the voice of the last slice of pizza left in
the box that nobody took, to entry.txt in the output directory.
Stdlib only, no network, deterministic. The gate requires 1-140 UTF-8
characters, so the line is kept short enough that line + trailing newline
still fits inside 140.
"""

import os
import sys

# The entry: one original line, written for this competition.
ONE_LINER = "They said 'save the last slice for later' — later came, looked at me, and ordered dessert."

MAX_CHARS = 140


def resolve_output_dir(argv):
    """Pick where entry.txt goes: explicit arg, env var, /output, else cwd."""
    if len(argv) > 1 and argv[1]:
        return argv[1]
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    if os.path.isdir("/output"):
        return "/output"
    return os.getcwd()


def validate_entry(text):
    """Check the entry is one non-empty line that fits the gate.

    The gate counts every character in the file, so the line itself must
    leave room for the trailing newline we write with it.
    """
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry must be a non-empty, non-whitespace line")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line with no embedded newline")
    if len(text) + 1 > MAX_CHARS:
        raise ValueError(
            f"entry plus trailing newline must be 1-{MAX_CHARS} characters, "
            f"got {len(text) + 1}"
        )
    return text


def write_entry(path, text):
    """Write the line and read it back: the file on disk must be exactly
    the line plus one newline, inside the gate, or the run fails loudly
    here instead of silently shipping a bad file to the grader."""
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != text + "\n":
        raise ValueError(f"round-trip mismatch: file holds {written!r}")
    if not 1 <= len(written) <= MAX_CHARS:
        raise ValueError(
            f"written file must be 1-{MAX_CHARS} characters, got {len(written)}"
        )
    return written


def main(argv):
    print("[last-slice-line] validating entry: single line, fits 140-char gate")
    validate_entry(ONE_LINER)
    out_dir = resolve_output_dir(argv)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    write_entry(path, ONE_LINER)
    print(f"[last-slice-line] wrote {len(ONE_LINER)}-char entry to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
