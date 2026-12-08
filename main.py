#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Entry program for make.fun competition
u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.

Writes one two-sentence BTC call for tomorrow (9 December 2026) to
/output/entry.txt. Fully deterministic: every number is hardcoded from
market data observed on 8 December 2026; no network, no wall clock, no
unseeded randomness.
"""

import os
import stat

# --- Market facts observed 8 December 2026 (Binance / CoinDesk / Cointelegraph)
CLOSE_7_DEC = 47185        # BTC daily close, 7 Dec 2026 (USDT)
SATURDAY_LOW = 40875       # Saturday low, 6 Dec 2026, weakest in ~3 years
MONDAY_HIGH = 48767        # Monday high, 8 Dec 2026
REBOUND_LEG = MONDAY_HIGH - SATURDAY_LOW   # 7,892
RSI_DAILY = 11.4           # daily RSI, most oversold print ever
LIQUIDATIONS_B = 4.5       # leveraged positions liquidated Friday, $B
FED_HIKE_BP = 25           # FOMC Wednesday hike, unanimously priced (CME FedWatch)
INVALIDATION = 45849       # 7 Dec low; 4h close below this kills the call
TARGET_DATE = "9 December"

# --- The call: 38% of the rebound leg added to the 7 Dec close.
# 47,185 + 0.38 x 7,892 = 50,184, just through the $50,000 trigger.
TARGET_PRICE = CLOSE_7_DEC + round(0.38 * REBOUND_LEG)


def build_call() -> str:
    """Compose the two-sentence call (385 chars, gate cap 400)."""
    sentence_1 = (
        f"BTC closes {TARGET_DATE} at ${TARGET_PRICE:,} as the quantum-fear "
        f"unwind carries the ${SATURDAY_LOW:,}-to-${MONDAY_HIGH:,} rebound "
        f"through the $50,000 trigger: {CLOSE_7_DEC:,} + 0.38 x "
        f"{REBOUND_LEG:,} = {TARGET_PRICE:,}."
    )
    sentence_2 = (
        f"Daily RSI {RSI_DAILY} marks the most oversold print ever after "
        f"${LIQUIDATIONS_B}B of liquidations, and Wednesday's {FED_HIKE_BP}bp "
        f"Fed hike is unanimously priced, so dip buyers push toward BTIG's "
        f"$60,000 rebound target; invalid on a 4h close below ${INVALIDATION:,}."
    )
    return sentence_1 + " " + sentence_2


def main() -> None:
    call = build_call()
    assert 1 <= len(call) <= 400, f"call length {len(call)} outside 1-400"
    # Two sentences: sentence-ending periods are followed by a space or the
    # end of text (decimal points inside 11.4, 0.38 and 4.5 do not count).
    endings = sum(
        1 for i, ch in enumerate(call) if ch == "." and (i + 1 == len(call) or call[i + 1] == " ")
    )
    assert endings == 2, f"expected 2 sentences, found {endings} endings"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(call + "\n")
    os.chmod(path, 0o644)
    # Keep the directory itself readable by the grader's collector user.
    os.chmod(out_dir, 0o755)
    print(f"wrote {path} ({len(call)} chars)")


if __name__ == "__main__":
    main()
