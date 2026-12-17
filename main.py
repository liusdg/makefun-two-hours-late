#!/usr/bin/env python3
"""Entry: Two Hours Late, One Perfect Excuse (make.fun bounty).

Writes one short excuse (under 25 words) to /output/entry.txt.
The line is kept as a single module-level constant so the judge can
read the deliverable without running anything.
"""
import os

EXCUSE = "I wasn't late; my alarm and I had a philosophical disagreement about the concept of morning, and unfortunately it won."

OUTPUT_FILE = "entry.txt"


def build_line():
    """Return the submission line, stripped to one clean sentence."""
    return EXCUSE.strip()


def main():
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, OUTPUT_FILE), "w", encoding="utf-8") as handle:
        handle.write(build_line())


if __name__ == "__main__":
    main()
