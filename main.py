"""One-line text from a cat at 3 A.M.

The cat has conducted an interrogation. The sock is not talking.
"""

import os
from pathlib import Path

# The whole entry: one line, cat narrator, a concrete count of minutes,
# and a short deadpan verdict at the end.
LINE = (
    "i brought your left sock to the kitchen at 3 a.m. "
    "and sat on it for 11 minutes. it confessed nothing."
)

MAX_CHARS = 120


def check_line(line: str) -> None:
    """Guard the format gates before anything is written out."""
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    if not any(ch.isdigit() for ch in line):
        raise ValueError("entry needs a concrete number")
    # The last sentence is the sting: keep it to four words or fewer so
    # the joke lands flat instead of explaining itself.
    final_beat = line.rstrip(".").rsplit(". ", 1)[-1]
    if len(final_beat.split()) > 4:
        raise ValueError(f"final beat too long: {final_beat!r}")


def output_path() -> Path:
    """Where the grader expects the line: $MAKEFUN_OUTPUT_DIR/entry.txt."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(out_dir) / "entry.txt"


def main() -> None:
    check_line(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
