#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off.

A tiny deterministic program: it writes a single-sentence excuse for
a missed deadline to /output/entry.txt.

No network, no randomness, no clock, no secrets — the line is fixed
in this file, so two runs produce byte-identical output.
"""

import os
from pathlib import Path

LINE = (
    "I missed the deadline because my calendar said Friday, my brain "
    "translated that to 'plenty of time', and my laptop picked that "
    "exact hour to install the update it had been threatening me about "
    "for weeks."
)


def main() -> None:
    # Gate the line the same way the sealed scorer does: UTF-8 text,
    # 1 to 280 characters, not only whitespace, exactly one sentence.
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars"
    assert LINE.strip() == LINE and LINE.count(".") == 1
    assert "deadline" in LINE and "calendar" in LINE
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} chars to {target}")


if __name__ == "__main__":
    main()
