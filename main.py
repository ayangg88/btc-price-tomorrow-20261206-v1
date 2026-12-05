"""Write the $43,400 BTC close call for 00:00 UTC on 7 Dec 2026.

On 5 Dec at about 19:46 UTC, CoinGecko quoted $42,952, down 12.58%
in 24 hours; Kraken quoted $42,935.90, a $40,702.60 low, and a
$45,432.70 open. The $40,700 support level rounds Kraken's $40,702.60
low; the call assumes buying by traders closing shorts extends the
bounce toward $43,400, with sellers capping it below $44,000.
"""

from pathlib import Path


ENTRY_TEXT = "$43,400. The $40,700 low held and short-covering carries BTC higher, but sellers cap the recovery below $44,000 into the close."


def main():
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
