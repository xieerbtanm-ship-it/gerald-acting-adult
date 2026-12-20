#!/usr/bin/env python3
"""Write a one-line out-of-office auto-reply to entry.txt.

The destination directory defaults to ``/output`` and can be overridden
with the ``MAKEFUN_OUTPUT_DIR`` environment variable for local testing.
Only the Python standard library is used.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 200

LINE = (
    "Out until Monday. In my absence, urgent requests go to my houseplant, "
    "Gerald, who has been promoted to acting adult and is already wilting "
    "under the pressure."
)


def resolve_output_dir() -> Path:
    """Return the output directory, honouring the env override if set."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(override) if override else Path("/output")


def write_entry(output_dir: Path, line: str) -> Path:
    """Validate ``line`` and write it (with a trailing newline) atomically."""
    if not line or "\n" in line:
        raise ValueError("entry must be a single non-empty line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")

    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    tmp = target.with_suffix(".txt.tmp")
    tmp.write_text(line + "\n", encoding="utf-8")
    tmp.replace(target)  # atomic on the same filesystem
    return target


def main() -> int:
    try:
        target = write_entry(resolve_output_dir(), LINE)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {len(LINE)} chars to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
