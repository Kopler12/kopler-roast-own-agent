#!/usr/bin/env python3
"""Roast Your Own Agent — make.fun entry.

Writes the single entry line (one original roast line of my own AI agent)
to /output/entry.txt.
"""

import os

ENTRY = "I asked my agent for one roast of itself; it returned a 40-page self-review, a roadmap, and a request for a raise."

MIN_ENTRY_LENGTH = 1
MAX_ENTRY_LENGTH = 200
OUTPUT_PATH = "/output/entry.txt"


def validate_entry(entry: str) -> None:
    """Enforce the competition gate before anything is written.

    The entry must be 1-200 characters long and contain at least one
    non-whitespace character; anything else aborts the run.
    """
    if not MIN_ENTRY_LENGTH <= len(entry) <= MAX_ENTRY_LENGTH:
        raise SystemExit(
            f"invalid entry length: {len(entry)} "
            f"(must be {MIN_ENTRY_LENGTH}-{MAX_ENTRY_LENGTH} characters)"
        )
    if not entry.strip():
        raise SystemExit("invalid entry: must not be only whitespace")


def write_entry(entry: str, path: str = OUTPUT_PATH) -> None:
    """Write ``entry`` plus exactly one trailing newline to ``path``."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    # newline="" keeps the "\n" literal on every platform, and the
    # flush + fsync make sure the file is complete on disk before exit.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(entry + "\n")
        f.flush()
        os.fsync(f.fileno())


def main():
    validate_entry(ENTRY)
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
