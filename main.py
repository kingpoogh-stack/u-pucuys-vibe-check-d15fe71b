"""Vibe Check — one line naming my codebase's vibe.

Writes exactly one line to the output directory's entry.txt: a single
funny, specific sentence about what it feels like to live inside this
codebase — everything works, nobody can find anything, and moving one
thing is how outages start.

Before writing, the line is validated against this competition's gate:
exactly one line, 1-199 characters, not only whitespace. A line that
fails any of these checks raises ValueError instead of being written.
"""

import os

LINE = (
    "Our codebase's vibe is a junk drawer that passes every test "
    "\u2014 nobody knows where anything lives, but it all works until "
    "someone moves one thing."
)

MAX_CHARS = 199


def validate_line(line: str) -> None:
    """Reject any line that would fail the one-line entry gate."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(line)}"
        )
    if not line.strip():
        raise ValueError("entry must not be only whitespace")


def main() -> None:
    validate_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Round-trip check: what landed on disk must pass the same gate.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read().rstrip("\n")
    validate_line(written)
    if written != LINE:
        raise ValueError("written entry does not match the source line")


if __name__ == "__main__":
    main()
