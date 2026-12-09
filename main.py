#!/usr/bin/env python3
"""Write one short excuse line for being late to work."""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late \u2014 I spent ten minutes fact-checking whether "
    "'on my way' would count as a hallucination."
)


def main() -> None:
    # Ensure entry.txt is readable by the grader user regardless of the
    # caller's umask (e.g. a restrictive 0o077 inherited from the runner).
    os.umask(0o022)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
