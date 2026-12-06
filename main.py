#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out.

Writes a single line of plain text to /output/entry.txt naming the better
store of value a year from today, and why. No arguments needed.

Angle (v2, audit 6 Dec 2026): supply elasticity, not the recycled "21M
fixed" slogan. Gold's supply answers price -- when price rises, miners dig
more and recycling rises. Bitcoin's supply never answers price, at any
price. The line faces its own pick's main risk up front ("it can halve in
a month") and still lands: the halving pun is deliberate.
"""

import os

LINE = "Bitcoin: it can halve in a month, but when price rises gold miners just dig more — Bitcoin's supply never answers price."


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
    # not only white space.
    assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
    assert LINE.strip(), "entry must not be blank"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Self-check: what landed on disk must be byte-identical to LINE.
    with open(out_path, "r", encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt does not match LINE"


if __name__ == "__main__":
    main()
