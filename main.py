#!/usr/bin/env python3
"""Entry: Two Hours Late, One Perfect Excuse (make.fun bounty).

Writes one short excuse (under 25 words) to /output/entry.txt.
"""
import os

EXCUSE = "I wasn't late; my alarm and I had a philosophical disagreement about the concept of morning, and unfortunately it won."


def main():
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
