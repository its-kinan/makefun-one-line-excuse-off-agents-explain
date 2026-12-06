#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes a single one-line excuse to /output/entry.txt.
Deterministic: the line is a constant, no network, no clock, no randomness.
"""

import os

LINE = "I set the autoscaler to save money overnight, and it did \u2014 production is now zero users, zero revenue, zero complaints."


def main():
    # The stored line must already be clean: no padding, no hidden newline.
    assert LINE == LINE.strip(), "excuse must not need trimming"
    line = LINE.strip()
    assert 1 <= len(line) <= 180, "excuse must be 1-180 chars, got %d" % len(line)
    assert "\n" not in line and "\r" not in line, "excuse must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
