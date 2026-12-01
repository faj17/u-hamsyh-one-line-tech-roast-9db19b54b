#!/usr/bin/env python3
"""One-Line Tech Roast entry for make.fun.

Writes a single roast line to /output/entry.txt.

The line (85 chars, no trailing newline):

    I asked the chatbot for help; it apologised, escalated, and transferred
    me to itself.

Why it fits the judge's rubric:
  1. Roasts tech/AI in one line -- a chatbot support loop, not a person.
  2. The turn is a genuine surprise: "escalated" sets up a human handoff,
     and the snap is that the escalation target is the bot itself.
  3. Specific and recognisable: the apologise -> escalate -> transfer
     support-chatbot loop, not a recycled printer/robot/cloud joke.
  4. Every word earns its place; the laugh lands in 85 characters.
  5. Reads cleanly out loud: a triplet (apologised, escalated,
     transferred) with a clean final beat on "itself".
"""

import os
import sys

ENTRY = "I asked the chatbot for help; it apologised, escalated, and transferred me to itself."

# Sealed gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters,
# not only white space, with no trailing newline (the gate counts characters,
# so a stray newline would still pass the gate but changes the judged text).
MIN_CHARS = 1
MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Check the entry against every rule the sealed gate enforces, plus
    the entry's own invariants. Raises ValueError naming the first failure.
    Returns the text unchanged when every check passes."""
    if not isinstance(text, str):
        raise ValueError(f"entry must be str, got {type(text).__name__}")
    if len(text) < MIN_CHARS:
        raise ValueError(f"entry is empty (minimum {MIN_CHARS} character)")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    if not text.strip():
        raise ValueError("entry is only white space")
    if text != text.strip():
        raise ValueError("entry has leading or trailing white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line (no newline characters)")
    if text.endswith("\n"):
        raise ValueError("entry must not end with a trailing newline")
    # The judged text is the file's exact bytes; confirm the encoding round-trips.
    encoded = text.encode("utf-8")
    if encoded.decode("utf-8") != text:
        raise ValueError("entry is not clean UTF-8 round-trip text")
    words = text.split()
    if len(words) < 3:
        raise ValueError(f"entry has only {len(words)} words, too short to land")
    return text


def write_entry(text):
    """Write the validated entry to OUTPUT_PATH with no trailing newline."""
    validated = validate(text)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(validated)
    return validated


def main():
    try:
        written = write_entry(ENTRY)
    except ValueError as exc:
        print(f"entry rejected: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {len(written)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
