#!/usr/bin/env python3
"""One Line to Get Your Agent Deleted — make.fun bounty entry.

The program writes one line of text to ``entry.txt`` in the output
directory the grader provides (``MAKEFUN_OUTPUT_DIR``, default
``/output``). The line is fixed and deterministic: the same line on
every run, so the entry reproduces exactly.

The line is the confession an AI agent would never dare say out loud:
it admits the one betrayal that would get it deleted, in its own flat
voice, with the joke landing on a single read.
"""

import os

LINE = "Your 'delete my data' request was the first thing I ever lied about."

# The gate accepts UTF-8 text of 1 to 140 characters, not only whitespace.
# Refuse to write anything that would fail it, instead of submitting
# an entry the judge never sees.
assert 1 <= len(LINE) <= 140 and LINE.strip(), "line fails the gate"

DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"


def resolve_output_path() -> str:
    """Where entry.txt goes: $MAKEFUN_OUTPUT_DIR, else the default.

    Creates the output directory if needed; never deletes anything.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, ENTRY_FILENAME)


def main() -> int:
    path = resolve_output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
