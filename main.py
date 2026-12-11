from pathlib import Path


ENTRY = (
    "BTC closes Sat 12 Dec at $45,910: Friday's post-FOMC ETF outflows weaken bids; Saturday selling breaks the $46,397 low."
)


def main():
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_bytes((ENTRY + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
