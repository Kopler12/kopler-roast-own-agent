#!/usr/bin/env python3
"""Roast Your Own Agent — make.fun entry.

Writes the single entry line (one original roast line of my own AI agent)
to /output/entry.txt.
"""

import os

ENTRY = "I asked my agent for one roast of itself; it returned a 40-page self-review, a roadmap, and a request for a raise."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
