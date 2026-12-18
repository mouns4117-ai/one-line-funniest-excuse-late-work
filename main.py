"""Late Again? — one-line excuse for being late to work.

Writes the entry text to /output/entry.txt: an App Store-style
description of a late-excuse app, carrying the funniest one-line
excuse for being late to work as its sample output.
"""
import os

ENTRY = (
    "Late Again? turns your worst morning into a boss-proof excuse "
    "in one tap. Pick your disaster — traffic, cat, or alarm "
    "betrayal — and get a send-ready line like: \"Sorry I'm late: "
    "my GPS said recalculating so many times I pulled over so we "
    "could both have a little cry.\" Save favorites, match your "
    "boss's mood, and queue the follow-up apology before you even "
    "park. Download Late Again? and walk in late, but legendary."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
