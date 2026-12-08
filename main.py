#!/usr/bin/env python3
"""One sentence that makes a stranger smile — make.fun bounty entry.

Writes a single sentence to ``<output_dir>/entry.txt``. The output
directory is taken from the ``MAKEFUN_OUTPUT_DIR`` environment variable
and defaults to ``/output``.

The program is fully deterministic: it always writes the exact same
bytes, so two runs produce byte-identical files. There is no input,
no randomness, and no clock or locale dependence anywhere in it.
"""

import os
import sys

# The entry sentence: a warm, slightly absurd image — a dog that has
# never met you already thinks you are wonderful — that lands as a
# compliment to a complete stranger. Written for this bounty by galih90.
ENTRY = (
    "Somewhere, a dog you have never met already believes you are the "
    "best person it will ever sniff \u2014 and honestly, the dog is "
    "not wrong."
)


def main() -> int:
    # Self-check against the bounty gate: 1-280 characters, not only
    # whitespace. Fail loudly instead of writing an invalid entry.
    # The write below is deterministic by construction: ENTRY is a
    # module-level constant, so the file content can never vary run
    # to run (no input, no randomness, no time or locale dependence).
    if not 1 <= len(ENTRY) <= 280 or not ENTRY.strip():
        raise SystemExit("entry line fails the 1-280 character gate")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
