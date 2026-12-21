#!/usr/bin/env python3
"""Santa's late delivery excuse: one line to entry.txt."""
import os
from pathlib import Path

LINE = (
    "Sorry I'm late — Mrs. Patel at No. 9 left 61 cookies, a recliner "
    "and a note saying 'no rush' — I believed all three."
)


def main():
    assert 1 <= len(LINE) <= 140
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
