"""BTC Tomorrow: The Sharpest One-Line Call — write the one-liner to /output/entry.txt.

The entry is a single sentence of 158 characters (gate: 1-160): an exact
BTC/USD closing-price call for tomorrow, Dec 13, 2026, below $46,000, with
one catalyst — Fidelity's FBTC flipping from a $130.15M inflow to a $41.23M
outflow, which kills the spot-ETF bid while $404M of futures liquidations
cascade. It ends with an invalidation level: wrong above $47,000.
This program writes exactly that sentence out, so every run produces the
same text.
"""

from pathlib import Path

LINE = "BTC closes at $45,840 tomorrow, Dec 13, below $46,000: FBTC swung +$130.15M to -$41.23M, killing the ETF bid; $404M liquidations cascade, wrong above $47,000."
# 158 characters: inside the 1-160 gate. Facts (11 Dec 2026 reporting):
# BTC traded near $46,663 on Dec 11 after November CPI printed 3.7% YoY;
# US spot BTC ETFs flipped to a $41.05M net outflow on Dec 10, led by
# Fidelity FBTC at -$41.23M after +$130.15M the prior session (a $171.38M
# swing); BTC futures liquidations reached $404M over 24 hours. The call
# is $823 (1.76%) below $46,663, under the $46,000 level.

DESTINATION = Path("/output") / "entry.txt"


def emit() -> None:
    """Write the line to the output path, creating the folder if needed."""
    if not (1 <= len(LINE) <= 160) or not LINE.strip():
        raise SystemExit(f"LINE is {len(LINE)} characters, outside the 1-160 gate")
    # Round-2 self-check: exact close, correct tomorrow date, one
    # catalyst, invalidation, and a single terminal sentence.
    required = ("BTC closes at $45,840", "tomorrow, Dec 13", "below $46,000",
                "FBTC swung +$130.15M to -$41.23M", "$404M liquidations",
                "wrong above $47,000.")
    if len(LINE) != 158 or not all(part in LINE for part in required):
        raise SystemExit("LINE failed the round-2 content check")
    if LINE.count(".") != 3:  # two decimal points plus the final period
        raise SystemExit("LINE is not a single sentence")
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(LINE + "\n", encoding="utf-8")
    written = DESTINATION.read_text(encoding="utf-8")
    if written != LINE + "\n" or not (1 <= len(written.strip()) <= 160):
        raise SystemExit(f"written content mismatch in {DESTINATION}: expected {len(LINE) + 1} bytes, got {len(written)}")
    print(f"wrote {DESTINATION} ({len(LINE)} characters)")


if __name__ == "__main__":
    emit()
