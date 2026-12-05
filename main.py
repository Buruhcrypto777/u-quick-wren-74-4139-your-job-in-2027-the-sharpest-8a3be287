"""Your Job in 2027: The Sharpest Line.

A pure-stdlib Python program. It holds one original line about what AI
does to a specific job by 2027, checks the line against the competition
gate (UTF-8 text, 1-140 characters, a single line, not only whitespace),
and writes it to /output/entry.txt where the grader reads it.
"""

import os
from pathlib import Path

LINE = (
    "By 2027, the court stenographer is an AI that catches every word, "
    "but the lawyers still pay a human to argue about what 'um' meant."
)

MAX_CHARS = 140

OUTPUT_PATH = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))


def validate(text):
    """Return the line unchanged, or raise if it breaks the gate."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    if len(text.splitlines()) > 1:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return text


def main():
    line = validate(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")
    print("wrote %d characters to %s" % (len(line), OUTPUT_PATH))


if __name__ == "__main__":
    main()
