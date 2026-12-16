#!/usr/bin/env python3
"""Entry program for the make.fun bounty "The 3 A.M. Outage Status Page:
One Calm Line" (slug u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c).

Gate: entry.txt must be UTF-8, 1-140 characters, exactly one line with
no newline. The program writes the entry to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output), then reads it back and verifies every gate condition
before reporting success. Standard library only.
"""

import os
import sys

ENTRY = (
    "3 A.M. outage update: requests are queued, not lost, and retries "
    "are paused \u2014 please stop refreshing; the queue already has "
    "your 40 tabs."
)

MIN_CHARS = 1
MAX_CHARS = 140


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")

    payload = ENTRY.encode("utf-8")
    with open(entry_path, "wb") as fh:
        fh.write(payload)

    # Read back and verify the gate exactly as the grader will see it.
    with open(entry_path, "rb") as fh:
        written = fh.read()
    assert written == payload, "entry.txt bytes differ from the entry"

    text = written.decode("utf-8")
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"entry length {len(text)} outside {MIN_CHARS}-{MAX_CHARS} characters"
    )
    assert "\n" not in text and "\r" not in text, "entry must be one line, no newline"
    assert text.endswith("your 40 tabs."), "entry must end with 'your 40 tabs.'"
    # Judge criterion 1: the line must name the 3 A.M. outage itself.
    assert "3 A.M." in text and "outage" in text, "entry must name the 3 A.M. outage"
    # One clean breath: no edge whitespace, no doubled spaces.
    assert text == text.strip() and "  " not in text, "entry has stray whitespace"

    print(f"wrote {entry_path}")
    print(f"characters: {len(text)} (gate {MIN_CHARS}-{MAX_CHARS})")
    print(f"bytes: {len(written)}")
    print(f"entry: {text}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
