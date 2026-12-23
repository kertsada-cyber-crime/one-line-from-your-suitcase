"""One line spoken by a suitcase right after the trip.

Writes exactly one line to /output/entry.txt (or the path given as the
first argument / $OUTPUT_PATH): a deadpan, tired suitcase accusing its
owner of sitting on it to close it, dragging it through airports, then
leaving it unopened by the door for a week.
"""

import os
import sys

ENTRY = (
    "You sat on me to close me, dragged me through two airports, "
    "and left me by the door for a week. "
    "I am not your suitcase anymore. I am furniture now."
)


def main() -> int:
    if not (1 <= len(ENTRY) <= 160):
        raise SystemExit(f"entry must be 1-160 characters, got {len(ENTRY)}")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry must be a single line")
    if not ENTRY.strip():
        raise SystemExit("entry must not be only whitespace")

    out_path = sys.argv[1] if len(sys.argv) > 1 else os.environ.get(
        "OUTPUT_PATH", "/output/entry.txt"
    )
    parent = os.path.dirname(os.path.abspath(out_path))
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
