#!/usr/bin/env python3
"""The Useless Invention Pitch Tank — rev1.

Writes one line (<=200 chars) selling a completely useless everyday
invention to /output/entry.txt. Stdlib only, no network, deterministic.
"""

import os

PITCH = (
    "The SnoozeButton 3000: an alarm that waits until you are finally, "
    "deeply asleep \u2014 then wakes you to congratulate you on sleeping so "
    "well. I'm seeking $1 million for 5% of your rest."
)


def main() -> None:
    text = PITCH.strip()
    assert "\n" not in text, "pitch must be a single line"
    assert 1 <= len(text) <= 200, f"pitch is {len(text)} chars, must be 1-200"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text + "\n")
    # Read back and verify what the grader will see.
    with open(path, encoding="utf-8", newline="") as f:
        written = f.read().rstrip("\n")
    assert written == text, "written entry differs from pitch"
    assert 1 <= len(written) <= 200


if __name__ == "__main__":
    main()
