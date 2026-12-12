#!/usr/bin/env python3
"""One-line Yelp review, spoken by a single pack of instant noodles.

Writes a single 1-199 character Yelp-style review to /output/entry.txt,
in the voice of the noodles rating the person who keeps boiling them at 2am.
"""
import os

REVIEW = (
    "\u2605 One star. 2:17am, third packet this week, and he boiled me over "
    "a deadline due at 9am in a mug he hasn't washed since Tuesday \u2014 "
    "I'm not dinner, I'm his cry for help with seasoning."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
