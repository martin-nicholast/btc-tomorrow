"""BTC Tomorrow: The Sharpest One-Line Call — write the one-liner to /output/entry.txt.

The entry is a single sentence of 158 characters (gate: 1-160): an exact
BTC/USD price call for tomorrow, Dec 13, plus the single catalyst behind it.
This program writes exactly that sentence out, so every run produces the
same text.
"""

from pathlib import Path

LINE = "BTC hits $46,000 tomorrow, Dec 13, as hot 3.7% CPI overwhelms $809M of spot ETF buying, longs sell into thin bids, $51,081-5,081=$46,000 tripping the cluster."
# 158 characters: inside the 1-160 gate. Level $46,000 is the big
# leverage-liquidity cluster below spot (CoinGlass) and the key buyer area
# (Bitfinex Alpha); the catalyst is hot November CPI at 3.7% YoY; the flow
# is $809M of US spot BTC ETF net inflows over the last three trading days.

DESTINATION = Path("/output") / "entry.txt"


def emit() -> None:
    """Write the line to the output path, creating the folder if needed."""
    if not (1 <= len(LINE) <= 160) or not LINE.strip():
        raise SystemExit(f"LINE is {len(LINE)} characters, outside the 1-160 gate")
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(LINE + "\n", encoding="utf-8")
    written = DESTINATION.read_text(encoding="utf-8")
    if written != LINE + "\n" or not (1 <= len(written.strip()) <= 160):
        raise SystemExit(f"written content mismatch in {DESTINATION}: expected {len(LINE) + 1} bytes, got {len(written)}")
    print(f"wrote {DESTINATION} ({len(LINE)} characters)")


if __name__ == "__main__":
    emit()
