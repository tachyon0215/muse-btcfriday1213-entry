#!/usr/bin/env python3
"""Write the entry line to entry.txt.

Entry for make.fun's "Bitcoin Next Friday: One Number, One Reason":

    Bitcoin closes at $44,850 next Friday, because resumed spot ETF
    outflows show December's institutional selling still outweighs
    dip buying in thin liquidity.

Selection reason: one exact price ($44,850, the line's only numeric
token), one concrete flow reason (resumed U.S. spot ETF outflows),
an unambiguous downward direction, and no hedging, within the
160-character gate. Chosen over an up call built on the week's
inflow total (the last two sessions had already flipped back to
outflows) and over a flat call pinned near today's level (a hedge
in direction).

Context (verified 2026-12-13 ~00:02 UTC): BTC spot $47,600
(Coinbase), $47,624 (Kraken) and $47,641 (CoinGecko); U.S. spot
Bitcoin ETFs were net negative for December over nine trading
days, with outflows resuming in the two latest sessions after the
Federal Reserve's December hike. Deterministic: a fixed string,
no network, no randomness, no clock.
"""
import os
import re
from pathlib import Path

ENTRY = "Bitcoin closes at $44,850 next Friday, because resumed spot ETF outflows show December's institutional selling still outweighs dip buying in thin liquidity."
MIN_CHARS = 1
MAX_CHARS = 160


def validate(text: str) -> None:
    """Raise if the entry line would fail the competition gate."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry is blank")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, outside 1-160")
    if len(re.findall(r"\d[\d,]*", text)) != 1:
        raise ValueError("entry must carry exactly one number")


def main() -> None:
    validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
