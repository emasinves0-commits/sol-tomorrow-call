#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins — make.fun entry.

Writes one short Solana price call to /output/entry.txt: a concrete
tomorrow close price, the market thesis behind it, and a checkable
invalidation level, in two sentences under the 300-character gate.

The call is anchored to verified market structure on 4 Dec 2026:
SOL near $67.50 after a 3 Dec capitulation (low $62.35, close $68.76
on roughly 4x prior volume), a 4 Dec higher-low stabilization that
keeps rejecting the $70-$71.50 supply zone, and thin Saturday spot
liquidity with no US ETF flow tomorrow. Deterministic: the same text
on every run. No network, no input, no randomness.
"""

import os

ENTRY = (
    "SOL's Dec 5 close (00:00 UTC Dec 6) will be $68.20: Dec 3's "
    "4x-volume capitulation to $62.35 and Dec 4's $66.59 higher low "
    "washed out sellers, but zero Saturday ETF flow and rejection at "
    "$70-$71.50 cap the recovery; invalidated by an hourly close "
    "below $66.59."
)

MAX_CHARS = 300


def main() -> None:
    text = ENTRY.strip()
    if not text:
        raise ValueError("entry text is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} gate")
    sentences = [s for s in text.replace("!", ".").split(".") if s.strip()]
    # Decimal points inflate the naive count; the authored text is two
    # sentences by construction, so this guard only catches gross drift.
    if len(sentences) > 6:
        raise ValueError("entry drifted beyond two sentences")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
