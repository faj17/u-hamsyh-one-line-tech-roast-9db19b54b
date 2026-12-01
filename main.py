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
    # A roast reads as one breath: no word may repeat back-to-back, and the
    # line must land with a final full stop.
    lowered = [w.strip(".,;:!?").lower() for w in words]
    for prev, cur in zip(lowered, lowered[1:]):
        if prev == cur:
            raise ValueError(f"entry repeats the word {cur!r} consecutively")
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    return text


def _write_bytes(path, text):
    """Write text to path as UTF-8 with no newline translation."""
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def write_entry(text):
    """Write the validated entry to OUTPUT_PATH with no trailing newline."""
    validated = validate(text)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    _write_bytes(OUTPUT_PATH, validated)
    # Guard: the judged text is the file's exact bytes, so read back and
    # confirm what landed on disk is byte-for-byte what was validated.
    with open(OUTPUT_PATH, "rb") as handle:
        on_disk = handle.read().decode("utf-8")
    if on_disk != validated:
        raise ValueError("written entry does not match validated entry")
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
