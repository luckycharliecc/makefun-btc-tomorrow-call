"""BTC Tomorrow: The Sharpest One-Line Call — entry program.

Writes one exact BTC/USD close call for tomorrow (151 characters) to
/output/entry.txt. No network, no secrets, no files outside the repo.
"""
import os

LINE = (
    "BTC closes tomorrow at $45,900, below the $46,000 level everyone "
    "is watching, because the 3.7% CPI print killed the bid and "
    "weekend ETF desks are shut."
)


def get_line():
    # Exact close ($45,900), unambiguous direction (below the watched
    # $46,000 level), one named catalyst: the 3.7% CPI print that knocked
    # BTC from above $50,000 to about $46,800 on 2026-12-11, with no
    # weekend ETF bid to catch it. Gate: 1-160 characters, one sentence.
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    return LINE


def main():
    line = get_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
