#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes a single checkable prediction to entry.txt.

The prediction stakes two claims that the end of 2027 can settle:
a price threshold for Bitcoin, and who places the trade that
gets it there -- an agent, not a person.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Bitcoin ends 2027 above $60,000, and the trade that gets it "
    "there is placed by an agent, not a person."
)


def output_dir() -> Path:
    """Pick where entry.txt belongs.

    The grader mounts /output; locally (no /output) fall back to
    ./output so a plain `python3 main.py` still produces the file.
    An explicit argument or OUTPUT_DIR wins over both, which keeps
    clean-room verification simple.
    """
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    env = os.environ.get("OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir():
        return Path("/output")
    return Path("output")


def main() -> int:
    if not (1 <= len(ENTRY) <= 200) or not ENTRY.strip():
        raise SystemExit("entry must be 1..200 non-blank characters")

    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    # If we created the directory under a tight umask it could be
    # 0700 and block a grader running as another uid from even
    # reaching the file. Widen it when we own it; a pre-mounted
    # /output owned by the grader is already traversable, and
    # chmod on it may be refused, which is fine to ignore.
    try:
        os.chmod(directory, 0o755)
    except OSError:
        pass
    target = directory / "entry.txt"

    # Plain open/write on purpose. Writing via a private temp
    # file leaves the result at mode 0600, which a grader running
    # as a different uid cannot read. Write directly, then chmod
    # 0644 explicitly so the mode does not depend on the umask --
    # this also repairs a pre-existing 0600 entry.txt, since
    # truncating a file does not reset its mode.
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(target, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
