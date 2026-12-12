"""Letter a Friend entry: one short letter, written to /output/entry.txt."""

import os
import sys

LETTER = (
    "Hey. I heard about the 2 a.m. market buy and the red candle you "
    "watched until sunrise. The money stings, but the replaying it "
    "is worse, and everyone who stays in this market has a version "
    "of that night; yours just arrived on schedule. Keep the one "
    "lesson worth keeping: size every bet so being wrong is boring, "
    "not life-changing. That is the whole craft; the rest is "
    "weather. Close the app, eat something, sleep. You are not "
    "behind; you are initiated. I will be here for the next one, "
    "smaller and calmer."
)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
