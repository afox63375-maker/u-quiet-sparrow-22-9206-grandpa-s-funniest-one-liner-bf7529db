"""Grandpa's Funniest One-Liner.

Writes a single grandpa-style text message to entry.txt in the
output directory named by MAKEFUN_OUTPUT_DIR (fallback /output).
Standard library only.
"""

import os

# The message is assembled from its beats: a warm reason for joining
# the gym, the trainer's question, and the deadpan answer.
OPENING = "Update: I joined a gym so I can keep up with you kids. "
SETUP = "Trainer asked my goal. "
PUNCHLINE = "I said, 'Stand up from a chair without making the sound.' "
SIGN_OFF = "He wrote it down. -Grandpa"

LINE = OPENING + SETUP + PUNCHLINE + SIGN_OFF


def main() -> None:
    assert "\n" not in LINE, "entry must be exactly one line"
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert LINE.strip(), "entry must not be only whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
