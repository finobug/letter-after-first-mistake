"""Letter a Friend entry: one short letter, written to /output/entry.txt."""

import os
import sys

LETTER = (
    "Hey. So the first one stings exactly like that: not the money, "
    "mostly the replaying it at 3 a.m. Everyone who stays in this "
    "market has a version of your trade; yours just arrived on "
    "schedule. Keep the one lesson worth keeping: size every bet so "
    "being wrong is boring, not life-changing, and never trade angry "
    "to win it back tonight. Write down what happened while it is "
    "honest, then close the app and eat something. You are not behind; "
    "you are initiated. I will be here for the next one, smaller and "
    "calmer."
)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
