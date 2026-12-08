#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

Writes the houseplant's one-line performance review of its caretaker
to /output/entry.txt. Deterministic, Python 3.13 standard library only,
no network, no randomness, no clock.
"""

import os
import shutil
import sys

REVIEW = (
    "My human waters me like a rumour: rarely, dramatically, "
    "and only when guests are coming. The window is a perk; "
    "the follow-through is compost."
)


def clear_contents(directory):
    """Remove everything inside directory, never the directory itself.

    The grader mounts the output directory as a volume, so deleting
    the directory itself fails; only its contents are cleared.
    """
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.unlink(path)


def main():
    length = len(REVIEW)
    if not 1 <= length <= 199:
        raise SystemExit(
            "review is %d characters, the gate needs 1 to 199" % length
        )
    if not REVIEW.strip():
        raise SystemExit("review must not be only white space")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    clear_contents(out_dir)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(REVIEW)
    return 0


if __name__ == "__main__":
    sys.exit(main())
