"""SOL Tomorrow: The Sharpest Call Wins — revision entry.

Writes the Dec 5 SOL close call to entry.txt in the output directory.
The call is anchored to the Dec 4 breakdown tape: SOL swept the Dec 3
capitulation low after BTC lost $50k and its realized price.
"""
import os

ENTRY = (
    "SOL trades $62.52 after Dec 4 failed at $69.90, broke $66.59 and "
    "swept $62.35; its Dec 5 close (00:00 UTC Dec 6): $59.70. "
    "BTC lost $50k and its $52.9k realized price, ETFs shed $716M, "
    "$1B+ of longs were liquidated, and Saturday has no ETF bid; "
    "invalidated by an hourly close above $65.00."
)


def check_gate(text: str) -> None:
    """Mirror the sealed gate: UTF-8 text of 1 to 300 characters."""
    if not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if not 1 <= len(text) <= 300:
        raise ValueError(f"entry length {len(text)} outside 1..300")
    text.encode("utf-8")


def main() -> None:
    check_gate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
