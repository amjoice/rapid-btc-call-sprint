"""Rapid BTC Call Sprint — make.fun entry.

One sentence, one direction: after losing $46,000, Bitcoin retests
$42,000 within 48 hours. ETF outflows keep draining bids while
trapped longs sell rallies to exit, leaving no support bid under
the broken level. The call is stored in three named fragments and
assembled at runtime, then written to /output/entry.txt as UTF-8
with a single trailing newline.
"""

from pathlib import Path

PREDICTION = "Bitcoin retests $42,000 within 48 hours:"
DRIVERS = "ETF outflows and trapped longs leave no bid"
LEVEL = "under broken $46,000 support."


def build_call() -> str:
    """Assemble the three fragments into the submitted sentence."""
    return f"{PREDICTION} {DRIVERS} {LEVEL}"


def main() -> None:
    """Write the call to /output/entry.txt, creating /output if needed."""
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build_call() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
