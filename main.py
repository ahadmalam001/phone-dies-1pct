# Phone Dies at 1%: One-Line Joke Contest
#
# Entry program for the make.fun bounty "Phone Dies at 1%: One-Line Joke Contest"
# (u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29).
#
# What it does: it writes one line (at most 140 characters) to
# /output/entry.txt, exactly as the bounty asks. The house judge
# compares that line against other entries two at a time.
#
# Standard library only, no network, deterministic: the same line
# every run.

import os

# The one line (102 characters, inside the 1-140 gate).
LINE = "At 1%, my phone becomes a monk: it sheds every app, forgives every notification, and dies mid-'I lo—'."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
