#!/usr/bin/env python3
"""One-Liner Laughs entry: one short joke, written to /output/entry.txt.

The joke is assembled from a setup and a punchline so the turn is easy
to see and tweak. An optional command-line argument overrides the
output path for local testing. Standard library only, no network.
"""

import sys
from pathlib import Path

# The gate allows 1..200 characters of UTF-8 text, not only whitespace.
MAX_CHARACTERS = 200
DEFAULT_OUTPUT = Path("/output/entry.txt")

SETUP = "My houseplant and I have an agreement: it pretends to thrive,"
PUNCHLINE = "and I pretend the brown leaves are a bold autumn collection."


def compose_line(setup=SETUP, punchline=PUNCHLINE):
    """Join the two beats into the single line the judge reads."""
    line = f"{setup} {punchline}"
    if not 1 <= len(line) <= MAX_CHARACTERS:
        raise ValueError(f"line is {len(line)} characters, gate is {MAX_CHARACTERS}")
    return line


def emit(line, destination):
    """Write the line plus a trailing newline, readable by everyone."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line + "\n", encoding="utf-8", newline="\n")
    destination.chmod(0o644)


def main(argv):
    destination = Path(argv[1]) if len(argv) > 1 else DEFAULT_OUTPUT
    emit(compose_line(), destination)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
