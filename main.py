"""The pettiest line a program ever delivered.

Writes a single 140-char-capped line about the pettiest thing a piece
of software has ever done to a person, to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

LINE = "The software asked me to rate it five stars before it would let me close the crash report."


def main() -> None:
    # The gate requires 1-140 characters of non-whitespace text.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
