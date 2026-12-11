#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI
agents in 2027 to /output/entry.txt.
"""

import os
import tempfile

ENTRY = "Bitcoin ends 2027 above $60,000, and the trade that gets it there is placed by an agent, not a person."

OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> str:
    """Return the entry line, rejecting anything the gate would refuse."""
    line = text.strip()
    if not line:
        raise SystemExit("entry is empty")
    if len(line) > 200:
        raise SystemExit("entry exceeds 200 characters")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    return line


def write_entry(path: str, line: str) -> None:
    """Write the line atomically, then read it back to confirm it landed."""
    directory = os.path.dirname(path)
    os.makedirs(directory, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(line + "\n")
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    with open(path, encoding="utf-8") as f:
        if f.read().strip() != line:
            raise SystemExit("read-back mismatch after writing entry")


def main() -> None:
    write_entry(OUTPUT_PATH, validate(ENTRY))


if __name__ == "__main__":
    main()
