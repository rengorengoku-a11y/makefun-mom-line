#!/usr/bin/env python3
"""Write the entry line for the 'Your Mom's Most Repeated Line' bounty.

The program is intentionally self-contained: it uses only the Python
standard library, performs no network access, and deterministically
writes one UTF-8 text file named ``entry.txt`` into the output
directory selected by the ``MAKEFUN_OUTPUT_DIR`` environment variable,
falling back to ``/output`` when that variable is unset or empty.
"""

from __future__ import annotations

import os
from pathlib import Path

# The single line submitted for this bounty. It is kept as one literal so
# the exact wording, punctuation, and apostrophe are easy to audit.
ENTRY_LINE = "Call when you get there. Not a text. A call. I need to hear you're alive, not read it."


def output_directory() -> Path:
    """Return the directory that should receive ``entry.txt``.

    ``MAKEFUN_OUTPUT_DIR`` lets local tests (and the judging harness, if
    it chooses) redirect output to a clean temporary directory. When the
    variable is missing or blank, the conventional ``/output`` path is
    used instead.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("/output")


# The bounty caps the line at 200 characters; keep a byte-level guard as
# well so a future edit cannot silently push the payload over budget.
MAX_ENTRY_BYTES = 200


def entry_payload() -> bytes:
    """Encode the entry line as UTF-8 bytes with one trailing newline.

    Raises:
        ValueError: if the encoded line (without its newline) exceeds
            ``MAX_ENTRY_BYTES`` bytes.
    """
    encoded_line = ENTRY_LINE.encode("utf-8")
    if len(encoded_line) > MAX_ENTRY_BYTES:
        raise ValueError(
            f"entry line is {len(encoded_line)} bytes, "
            f"over the {MAX_ENTRY_BYTES}-byte guard"
        )
    return encoded_line + b"\n"


def write_entry(directory: Path) -> Path:
    """Write ``entry.txt`` into ``directory`` and return its path.

    The directory is created if necessary. Writing bytes (rather than
    text mode) avoids any platform newline translation, so the file is
    byte-identical on every run.
    """
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_bytes(entry_payload())
    return target


def self_check(path: Path) -> None:
    """Verify the written file round-trips to the expected line.

    This guards against accidental encoding or newline drift: the file
    must decode as UTF-8, end with exactly one newline, and contain the
    entry line verbatim.
    """
    raw = path.read_bytes()
    assert raw.endswith(b"\n"), "entry.txt must end with a newline"
    assert not raw.endswith(b"\n\n"), "entry.txt must not end with a blank line"
    decoded = raw.decode("utf-8")
    assert decoded == ENTRY_LINE + "\n", "entry.txt content mismatch"


def main() -> None:
    """Write the entry file and verify it before exiting."""
    written = write_entry(output_directory())
    self_check(written)


if __name__ == "__main__":
    main()
