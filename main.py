#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "One Line for 2027: Bitcoin and AI"
($2, https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: one line, at most 200 characters: an honest prediction about Bitcoin and AI agents in 2027, judged pairwise on being plainly on subject, honestly hedged rather than hyped, specific enough that the end of 2027 could prove it right or wrong, and sharp enough to remember.
"""

import os
from pathlib import Path

LINE = (
    'By the end of 2027, at least one AI agent will have bought Bitcoin with its own wallet — and lost money on it by Christmas.'
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
