#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are.

Writes one joke line (at most 200 characters) to /output/entry.txt,
where the sealed scorer reads it.

The joke is fixed text: no randomness, no clock, no network, no
model calls, no file reads besides this source. The program is
deterministic, so both graded runs produce the same file.
"""

import os

# The bounty gate: the line must be 1-200 characters, one line.
MAX_LENGTH = 200

LINE = (
    "Rerouting: in 300 metres, turn left at the roundabout, "
    "take the third exit, "
    "and pretend we meant to come here all along."
)

# How the joke is built: it stays in the GPS's own calm, chirpy
# navigation register the whole way through. The setup ("Rerouting:
# in 300 metres, turn left at the roundabout, take the third exit")
# sounds like a perfectly normal, confident instruction, so the
# punchline ("and pretend we meant to come here all along") lands as
# a cheerful confession that the machine is just as lost as the
# driver - and is brazening it out. The laugh comes from the
# situation itself (lost, confident reroute) rather than a worn
# "recalculating" gag. Length is 120 characters, inside the 200-char gate.
# The line is assembled from two string literals joined by the parser,
# so the full sentence is fixed at import time and never recomputed.


def validate_entry() -> None:
    if not 1 <= len(LINE) <= MAX_LENGTH:
        raise SystemExit(f"line must be 1-{MAX_LENGTH} characters")
    if LINE != LINE.strip():
        raise SystemExit("line must not have leading or trailing whitespace")
    if "\n" in LINE:
        raise SystemExit("line must be one line")


def write_entry(path: str) -> None:
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    # The grader collects outputs as another user: leave the file
    # readable by everyone.
    os.chmod(path, 0o644)


def main() -> None:
    validate_entry()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    write_entry(path)
    # Verify the graded file before exiting: read it back and confirm
    # it holds exactly the line, within the character gate.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE or not 1 <= len(written) <= MAX_LENGTH:
        raise SystemExit(f"verification failed for {path}")
    # Single fixed line; no formatting is applied to the line.
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
