#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line — make.fun entry.

Writes a single one-line pitch (at most 199 characters) to /output/entry.txt.
The pitch is a fixed string: deterministic, no network, no randomness, so
two runs produce byte-identical output.
"""

import os

# v2 (revised once): tightened the luxury list to make room for a sharper
# closing turn — the payoff is now status (the colony's jealousy), the
# convincing reason a penguin would actually buy. Same angle, no snow/cold/
# fish jokes; umbrella gag kept as the visual punch.
PITCH = (
    "You've spent your whole life standing on free ice — time to own a cube "
    "that's actually yours: 10,000-year-old glacier, hand-carved, with a "
    "tiny umbrella. The colony is already jealous."
)


def main() -> None:
    line = PITCH.strip()
    assert 1 <= len(line) <= 199, f"pitch is {len(line)} chars, must be 1-199"
    assert "\n" not in line, "pitch must be a single line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
