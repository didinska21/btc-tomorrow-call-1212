"""Print tomorrow's BTC close call: one level, one catalyst, no hedge."""

import os

# 119 characters: inside the 160-char gate, single sentence.

CALL = (
    "BTC closes Sat 12 Dec at $45,910: Friday's post-FOMC ETF outflows "
    "weaken bids; Saturday selling breaks the $46,397 low."
)


def publish() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(CALL + "\n")


if __name__ == "__main__":
    publish()
