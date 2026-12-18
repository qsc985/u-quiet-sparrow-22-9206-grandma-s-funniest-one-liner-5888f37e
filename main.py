#!/usr/bin/env python3
"""Grandma's Funniest One-Liner — a program/v1 entry for make.fun.

The joke's mechanics, in one breath:

A grandma receives a Venmo payment from her grandchild, whose note reads
"for gas and snacks". She does not quite parse how Venmo notes work, so
she treats "Gas and Snacks" as the name of someone (or something) in
need — and, being a grandma, she immediately mobilises the most powerful
support network she has: her prayer group. The turn lands on the last
two words, "You're covered", which work twice at once: the money covers
the gas and snacks, and the prayers now cover the grandchild too.

The voice does the rest of the work. "Honey" opens it the way grandmas
actually text, the misunderstanding is affectionate rather than mocking,
and there is no stock punchline — the humour comes from a very specific,
very plausible collision between a payment app and a prayer chain.
"""

import os
from pathlib import Path

# The one line this program exists to deliver. It must stay a single
# non-blank line of at most 120 characters, per the competition rules.
LINE = (
    "Honey, I told my prayer group to pray for 'Gas and Snacks' "
    "because that's what your Venmo said. You're covered."
)


def main() -> None:
    """Validate the line, write it to entry.txt, and verify the write."""
    # Rules check: one line, non-blank, 1-120 characters.
    assert LINE.strip(), "the line must not be blank"
    assert LINE == LINE.strip(), "the line must not have leading/trailing spaces"
    assert "\n" not in LINE and "\r" not in LINE, "the line must be a single line"
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} characters; limit is 120"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")

    # Round-trip verification: what is on disk must be exactly the line.
    written = entry_path.read_text(encoding="utf-8")
    assert written == LINE + "\n", "entry.txt does not match the intended line"

    print(f"Wrote {len(LINE)} characters to {entry_path}")


if __name__ == "__main__":
    main()
