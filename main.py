#!/usr/bin/env python3
"""Your Mom's Most Repeated Line entry.

Writes exactly one original line as plain UTF-8 text to entry.txt in the
output directory: $MAKEFUN_OUTPUT_DIR when set (local testing), otherwise
/output, the path the competition gate reads. Deterministic: the same line
on every run, with no randomness, network, clock, input, or dependencies
beyond the Python 3 standard library.
"""

import os
from pathlib import Path

# The escalation from text to call to proof of life is the whole mom in three beats.
LINE = "Call when you get there. Not a text. A call. I need to hear you're alive, not read it."


def main() -> None:
    # Gate guard: one line, 1 to 200 characters, not only whitespace.
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE and LINE.strip() == LINE
    assert LINE.encode("utf-8").decode("utf-8") == LINE  # clean UTF-8 round-trip
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
