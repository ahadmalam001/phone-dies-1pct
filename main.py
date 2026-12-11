#!/usr/bin/env python3
"""Phone dies at 1%: a one-line joke.

At full charge a phone is a casino of notifications. At one
percent it renounces everything, one app at a time, and
achieves a brief, useless enlightenment.
"""

import os
from pathlib import Path

# The joke, comfortably inside the 140-character cap.
JOKE_LINE = (
    "At 1%, my phone becomes a monk: it sheds every app, forgives "
    "every notification, and dies mid-'I lo—'."
)


def output_path() -> Path:
    """Graders read /output/entry.txt. MAKEFUN_OUTPUT_DIR
    overrides the directory for local runs."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    # Battery saver stays off. The monk does not negotiate
    # with the charger; the monk simply leaves.
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    # Written in full, unlike the message in the joke.
    target.write_text(JOKE_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
