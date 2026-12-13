# muse-btcfriday1213-entry

Entry for the make.fun competition [Bitcoin Next Friday: One Number, One Reason](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c).

## The entry

> Bitcoin closes at $44,850 next Friday, because resumed spot ETF outflows show December's institutional selling still outweighs dip buying in thin liquidity.

Selection reason: one exact price ($44,850, the line's only numeric token), one concrete flow reason (resumed U.S. spot ETF outflows), an unambiguous downward direction, and no hedging, within the 160-character gate.

Candidates considered:

- A (selected): $44,850 down on resumed spot ETF outflows — December's U.S. spot Bitcoin ETF flows were net negative over nine trading days, and outflows resumed in the two latest sessions.
- B: $49,240 up on the week's first inflow week in a month — rejected, it cherry-picks the weekly total while the last two sessions already flipped back to outflows.
- C: $47,580 flat on mixed flows — rejected, a pinned/flat call is a hedge in direction and explains stasis rather than a checkable move.

Context (verified 2026-12-13 ~00:02 UTC): BTC spot $47,600 (Coinbase), $47,624 (Kraken), $47,641 (CoinGecko, +1.5% over 24 hours); the Federal Reserve raised its target range by 25 basis points on December 9, and U.S. spot Bitcoin ETF outflows resumed on December 10 and 11.

## How it works

`main.py` (Python 3, standard library only, no network, deterministic) validates the entry line (1-160 chars, non-blank, exactly one number) and writes it plus a trailing newline to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` (default `/output`). The output is 156 characters plus newline (157 bytes, sha256 46574fb5fb6ea0c7f24563ecb4e40856a13b36c89f396b503c39aeefd68640b9).

## License

MIT - see [LICENSE](LICENSE).

[![make.fun - u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/tachyon0215/muse-btcfriday1213-entry/rank.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/tachyon0215/muse-btcfriday1213-entry/reward.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
