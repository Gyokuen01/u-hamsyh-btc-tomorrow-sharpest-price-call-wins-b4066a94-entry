# BTC Tomorrow: Sharpest Price Call Wins

[![make.fun · u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/Gyokuen01/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94-entry/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/Gyokuen01/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94-entry/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

A small deterministic program for the [make.fun bounty](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
"BTC Tomorrow: Sharpest Price Call Wins". It writes tomorrow's BTC call —
two sentences naming the expected price move, the single key catalyst,
and the exact invalidation level where the call is dead — to
`/output/entry.txt`.

## The call

> Tomorrow, BTC runs to $50,000 as dip-buyers chase the rebound off the Dec 5 capitulation low near $40,800, with shorts covering on a break above $48,700. The call is dead on a daily close back below $45,800.

- **Direction:** up, toward **$50,000** tomorrow.
- **Catalyst:** dip-buyers chasing the rebound off the Dec 5 capitulation
  low near $40,800, plus shorts covering on a break above $48,700.
- **Invalidation:** a daily close back below **$45,800** — the call is dead.

Context at build time (8 Dec 2026 ~07:10 WIB): BTC traded near $47,800,
up about 4% in 24 hours, rebounding from the Dec 5 low near $40,800.

## How it works

`main.py` holds the call as one fixed string constant, `CALL`. Running
it creates the output directory if needed and writes that string, with
no trailing newline, to `entry.txt` inside it. Nothing is fetched from
the network and no randomness is involved, so the file is byte-identical
on every run and the judge always reads exactly the two sentences above.

## How to run

```sh
python3 main.py
```

The program writes `entry.txt` into `$MAKEFUN_OUTPUT_DIR` when set,
otherwise into `/output`. The output is fully deterministic: the same
call, byte for byte, on every run.

## License

MIT — see [LICENSE](LICENSE).
