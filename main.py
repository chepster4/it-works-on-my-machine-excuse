#!/usr/bin/env python3
"""Entry for It Works on My Machine: One Line Excuse.

Writes one line to /output/entry.txt: the excuse after
"it works on my machine" when the thing fails everywhere else.
Pure stdlib, no network, deterministic.
"""

import os

LINE = "It works on my machine \u2014 because the production API key lives only in my shell history, and the new hire cleared it at 8:52 a.m. while fixing my prompt."


def main():
    # Enforce the competition gate ourselves: one line, 1-200 chars,
    # not only whitespace.
    assert "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE) <= 200
    assert LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
