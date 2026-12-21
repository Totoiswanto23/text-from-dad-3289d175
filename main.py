"""Text From Dad entry.

Writes one classic dad-style text reply to entry.txt in the output
directory ($MAKEFUN_OUTPUT_DIR, default /output).
"""

import os
from pathlib import Path

# The line: a dad who will fix the car himself, a kid on flashlight
# duty pointing it everywhere except the engine, and both of them
# pretending that helped. Signed, of course.
LINE = (
    "Bring the car Sunday. I'll fix it, you'll hold the flashlight "
    "and shine it everywhere except the engine, and we'll both "
    "pretend that helped. -Dad"
)


def validate(line: str) -> str:
    """Return the cleaned line, or raise if it breaks the gate rules."""
    cleaned = line.strip()
    if not 1 <= len(cleaned) <= 160:
        raise ValueError(f"line must be 1-160 characters, got {len(cleaned)}")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("line must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in cleaned):
        raise ValueError("line contains a control character")
    if "  " in cleaned:
        raise ValueError("line contains a double space")
    if not cleaned.strip():
        raise ValueError("line must not be only whitespace")
    # Round-trip through UTF-8 to prove it encodes cleanly.
    cleaned.encode("utf-8").decode("utf-8")
    return cleaned


def main() -> None:
    line = validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
