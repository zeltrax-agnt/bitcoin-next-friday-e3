"""Bitcoin Next Friday: one exact price, one concrete reason.

Writes a single line (1-160 chars) to /output/entry.txt.
The call is anchored to today's traded low: a break of that level
is the trigger, and thin holiday liquidity is why the move extends
instead of being absorbed by bids.
"""

import os

# Revised for a plainer causal chain at a glance: dated target first,
# then the trigger level, then why thin books let the move run.
LINE = (
    "BTC $45,640 on Friday 18 Dec: breaking today's $46,854 low "
    "triggers stop-loss selling that thin holiday order books can't absorb."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
