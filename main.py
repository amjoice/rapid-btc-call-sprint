"""Rapid BTC Call Sprint entry for the make.fun bounty.

The whole submission is one committed sentence on where Bitcoin goes
next after the break below $46,000: down to retest $42,000 within 48
hours. The read behind it names the two flows the crash leaves behind
-- ETF outflows still leaving, and longs trapped above the break who
sell every rally to get out -- and their joint consequence: there is
no real bid left under the broken $46,000 support, so the next real
test is the round level below. The sentence is assembled below from
its natural clauses so each beat of the call stays readable on its
own, and the assembled text is written to /output/entry.txt as UTF-8
with exactly one trailing newline.
"""

from pathlib import Path

# The call, clause by clause. Joining these parts with single spaces
# reproduces the one submitted sentence exactly, period included.
CLAUSES = [
    "Bitcoin retests $42,000 within 48 hours:",
    "ETF outflows and trapped longs leave no bid",
    "under broken $46,000 support.",
]


def build_call() -> str:
    """Join the clauses into the single submitted sentence."""
    return " ".join(CLAUSES)


def main() -> None:
    """Write the call to /output/entry.txt, creating /output if needed."""
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build_call() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
