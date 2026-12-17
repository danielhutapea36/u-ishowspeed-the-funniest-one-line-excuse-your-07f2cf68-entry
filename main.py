"""Umbrella excuse entry for make.fun bounty
u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68.

Writes ONE funny line to /output/entry.txt: the excuse the umbrella
gave for vanishing in the rain, in the umbrella's own voice.
Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 280
characters, not only white space. The line is also a single line.
"""

import os

LINE = (
    "I didn't vanish, I retired - after ten years of being ripped open "
    "in storms, folded up soaking wet, and left in taxis, I moved to the "
    "desert, where it never rains and nobody asks me to work overtime "
    "in a thunderstorm."
)


def main():
    line = LINE.strip()
    assert line, "line must not be empty"
    assert "\n" not in line, "line must be a single line"
    assert 1 <= len(line) <= 280, f"line is {len(line)} chars, gate is 1-280"
    assert line.strip(), "line must not be only white space"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"Wrote {len(line)} chars to {path}")


if __name__ == "__main__":
    main()
