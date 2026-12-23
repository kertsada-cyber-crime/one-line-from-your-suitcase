"""Suitcase's one-liner, spoken right after the trip.

The entry is a single deadpan line: a tired suitcase telling its owner
it was sat on to force it shut, dragged through two airports, then left
unopened by the door for a week -- until it stopped being luggage and
became furniture.

Running this module writes that line, byte for byte, to the destination
file (default ``/output/entry.txt``). The line is 147 characters, one
line, with no trailing newline.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

# The three beats of the complaint, kept as separate fragments so the
# wording stays easy to review; joined with plain spaces below.
_OPENING = "You sat on me to close me, dragged me through two airports,"
_MIDDLE = "and left me by the door for a week."
_CLOSING = "I am not your suitcase anymore. I am furniture now."

# Competition limits for a one-line entry.
MAX_CHARS = 160
DEFAULT_DESTINATION = Path("/output/entry.txt")


def build_line() -> str:
    """Assemble the suitcase's line from its three fragments."""
    return " ".join((_OPENING, _MIDDLE, _CLOSING))


def check_line(line: str) -> None:
    """Reject anything that is not exactly one non-empty line in range."""
    if not line.strip():
        raise SystemExit("entry must not be only whitespace")
    if not 1 <= len(line) <= MAX_CHARS:
        raise SystemExit(
            f"entry must be 1-{MAX_CHARS} characters, got {len(line)}"
        )
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")


def resolve_destination(argv: list[str]) -> Path:
    """Pick the output file: CLI argument wins, then $OUTPUT_PATH."""
    if len(argv) > 1:
        return Path(argv[1])
    return Path(os.environ.get("OUTPUT_PATH", str(DEFAULT_DESTINATION)))


def save_line(line: str, destination: Path) -> None:
    """Write the line exactly as-is, creating parent folders as needed."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line, encoding="utf-8")


def run(argv: list[str]) -> int:
    line = build_line()
    check_line(line)
    save_line(line, resolve_destination(argv))
    return 0


if __name__ == "__main__":
    raise SystemExit(run(sys.argv))
