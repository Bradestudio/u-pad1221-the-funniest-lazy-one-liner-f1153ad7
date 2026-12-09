"""The Funniest Lazy One-Liner — make.fun bounty entry.

Writes one line (107 chars) to entry.txt in
MAKEFUN_OUTPUT_DIR (fallback /output). Stdlib only, no network,
deterministic: the same bytes on every run.

The joke is a lazy person's cost-benefit analysis: a treadmill bought
to walk while watching TV loses to the couch, which already does the
same job for free — no walking required, no sweat, no plugging in.
The twist lands on the last two words: the "same job" turns out to
be watching TV, not walking. One read, one twist, no wasted words,
in the voice of someone entirely at peace with the couch.
"""

import os
import sys

ENTRY = (
    "I bought a treadmill to walk while watching TV, then realized "
    "the couch already does the same job for free."
)


def main():
    text = ENTRY
    if not text or not text.strip():
        sys.exit("entry text is blank")
    if "\n" in text or "\r" in text:
        sys.exit("entry must be exactly one line")
    if text != text.strip():
        sys.exit("entry must not start or end with whitespace")
    if "  " in text:
        # A double space reads as a typo in a line typed by a real
        # person, and it wastes a character the punchline could use.
        sys.exit("entry must not contain a double space")
    if not 1 <= len(text) <= 200:
        sys.exit("entry must be 1-200 characters, got %d" % len(text))
    if not text.startswith("I bought a treadmill"):
        sys.exit("entry must open with the treadmill setup")
    if not text.endswith("for free."):
        # The twist must land on the last words: the couch does the
        # same job for free.
        sys.exit("entry must end with the twist that it is free")
    if "couch" not in text:
        sys.exit("entry must name the couch that wins")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = text.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    # Re-read and verify the file is exactly the gated text, no newline.
    with open(path, "rb") as fh:
        written = fh.read()
    if written != data:
        sys.exit("entry.txt does not match the gated text")
    print("wrote %s (%d chars, %d bytes, 1 line)"
          % (path, len(text), len(data)))


if __name__ == "__main__":
    main()
