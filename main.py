"""Hot Take entry: write one controversial-but-true line about AI coding agents.

The line is a single unhedged sentence naming a concrete practice (git
blame) and the ownership cost it creates on call. It is written to
/output/entry.txt with no trailing newline so the file holds exactly the
114 characters the gate counts.
"""

import os
import sys

def build_line():
    """Assemble the entry line from its two clauses.

    Kept as one sentence on purpose: the judge scores a single tight
    line, so the claim (git blame points at an agent) and its cost
    (nobody owns the code, on-call starts from zero) stay joined.
    """
    claim = "Git blame now points at an agent, so nobody on the team owns the code"
    cost = "and every on-call scramble starts from zero."
    return claim + " " + cost


LINE = build_line()


def main(argv):
    """Write LINE to the output path (default /output/entry.txt)."""
    out_path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
