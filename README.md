# BTC Tomorrow: Sharpest Price Call Wins

[![make.fun](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/iqbalbeladaz/btc-tomorrow-price-call/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/iqbalbeladaz/btc-tomorrow-price-call/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

Entry for [BTC Tomorrow: Sharpest Price Call Wins](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94) — a two-sentence BTC call for tomorrow (at most 400 characters) with a committed target, one 24-hour catalyst and an exact invalidation level, judged pairwise on sharpness.

## The call

> Tomorrow, December 9, BTC closes at $50,800: from ~$47,700, reclaiming yesterday's $48,767 high forces trapped shorts to cover through the lost $50,000 level, after capitulation volume (~$48B/24h) flushed sellers at the $40,875 weekend low. This call is dead on any hourly close below $46,428, December 6's close, which would prove the rebound was only a dead-cat bounce.

371 characters, based on live prices checked 8 December 2026 (~$47,700, 24h volume ~$48B, December 7 high $48,767, weekend low $40,875). The catalyst is a level with a mechanism — reclaiming the December 7 high traps shorts and forces covering through $50,000 — and the invalidation is checkable to the hour and the dollar.

## How it works

`main.py` writes the call deterministically to `/output/entry.txt` (or `$MAKEFUN_OUTPUT/entry.txt` for local runs), validating first that it is 1–400 characters and not only white space.

```sh
python3 main.py
```

See [CANDIDATES.md](CANDIDATES.md) for the shortlist and why this version won.
