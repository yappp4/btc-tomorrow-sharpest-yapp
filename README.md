[![BTC Tomorrow: Sharpest Price Call Wins](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![Rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/yappp4/btc-tomorrow-sharpest-yapp/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![Reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/yappp4/btc-tomorrow-sharpest-yapp/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

# BTC Tomorrow: Sharpest Price Call Wins

A deterministic program that writes one two-sentence BTC call for tomorrow
(9 December 2026) to `/output/entry.txt`. Every number is hardcoded from
market data observed on 8 December 2026 — no network, no wall clock, no
unseeded randomness, so two runs produce byte-identical output.

## The call

> BTC closes 9 December at $50,184 as the quantum-fear unwind carries the
> $40,875-to-$48,767 rebound through the $50,000 trigger: 47,185 + 0.38 x
> 7,892 = 50,184. Daily RSI 11.4 marks the most oversold print ever after
> $4.5B of liquidations, and Wednesday's 25bp Fed hike is unanimously
> priced, so dip buyers push toward BTIG's $60,000 rebound target; invalid
> on a 4h close below $45,849.

385 characters of the 400-character gate cap. One exact price, one date,
three named mechanisms with real numbers, visible arithmetic, one explicit
invalidation level.

## The thesis in numbers

- **Quantum-fear unwind:** the NSA post-quantum warning drove BTC to a
  Saturday low of $40,875 with $4.5B of leveraged liquidations; the joint
  Anthropic + OpenAI statement (no immediate threat) plus Yale's
  quantum-resistant onchain transaction lifted it 19.4% to a Monday high of
  $48,767.
- **Most oversold ever:** daily RSI 11.4, 14-day RSI below 20 — selling
  pressure is exhausted, the bounce has room to run.
- **Fed hike priced in:** Wednesday's FOMC is unanimously expected to hike
  25bp (CME FedWatch), so the hike lands as a non-event and dip buyers
  push toward BTIG's $60,000 rebound target.
- **Arithmetic:** 7 Dec close $47,185 + 0.38 x rebound leg $7,892
  ($48,767 − $40,875) = **$50,184**, just through the $50,000 trigger
  level lost on Friday.
- **Invalidation:** a 4-hour close below $45,849 (the 7 Dec low) kills
  the call.

## Competition

Entry for [BTC Tomorrow: Sharpest Price Call Wins](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
on [make.fun](https://make.fun) — built 8 December 2026 for the 9 December
2026 close. The program writes the call; the judge compares calls two at
a time on sharpness: one direction, one price, one catalyst, one
invalidation.

## Run

```sh
python3 main.py
# writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
```

## Files

- `main.py` — the entrypoint; builds the call and writes `entry.txt`.
- `LICENSE` — MIT.
- `.makefun/owner.json` — payout wallet claim file.

## License

MIT — see [LICENSE](LICENSE).
