#!/usr/bin/env python3
"""Write the single-line entry for the Text From Dad bounty.

The program validates one short message, then saves it as entry.txt
inside the directory named by MAKEFUN_OUTPUT_DIR (or /output when
that variable is not set).
"""

import os
import sys
from pathlib import Path


ENTRY = "Bring the car Sunday. I'll fix it, you'll hold the flashlight and shine it everywhere except the engine, and we'll both pretend that helped. -Dad"


def validate_entry(text: str) -> str:
    """Return text unchanged when it satisfies every entry rule.

    Rules: between 1 and 160 characters, exactly one line, no control
    characters, no double spaces, not whitespace only, and able to
    survive a UTF-8 encode/decode round trip unchanged.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must contain 1 to 160 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on one line")
    if not text.strip():
        raise ValueError("entry must not be whitespace only")
    if "  " in text:
        raise ValueError("entry must not contain a double space")
    for char in text:
        code = ord(char)
        if code < 32 or code == 127:
            raise ValueError("entry must not contain control characters")
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry must round-trip through UTF-8")
    return text


def main() -> int:
    """Validate the message and write it to the output directory."""
    try:
        entry = validate_entry(ENTRY)
    except ValueError as exc:
        print(f"Invalid entry: {exc}", file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # End the file with one newline; the message itself stays a
    # single line, exactly as a dad would text it.
    (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
