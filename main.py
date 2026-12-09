#!/usr/bin/env python3
"""ETH Tomorrow sharpest price call for make.fun competition
u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.

Evidence (fetched live 2026-12-09): ETH spot about $1,430.17 at
2026-12-09 00:01 UTC (Finnhub/Binance); weekend low $1,243.20;
Dec 8 high $1,467.20, so that rise leg is $224.00 and its 50%
retracement is $1,355.20, the floor of the $1,355-$1,380
liquidation cluster reported Dec 8. The Dec 9 19:00 UTC FOMC
decision (expected hike to 4.25% with dot plot) is the dated
catalyst acting before the Dec 10 call day; $191M of weekly
spot-ETF outflows are the aligned flow behind the direction.

Writes the call to /output/entry.txt (grader) and ./entry.txt
(local check). Stdlib only, deterministic, no network.
"""

import os

CALL_PARTS = {
    "direction": "ETH falls to $1,355.20 on Dec 10",
    "catalyst": (
        "as Dec 9's 19:00 UTC FOMC hikes to 4.25%, raises its 2027 "
        "dot-plot median and $191M weekly ETF outflows persist"
    ),
    "arithmetic": "$1,467.20-50% x $224.00=$1,355.20",
    "invalidation": "Wrong above $1,467.20.",
}


def build_call() -> str:
    return (
        f"{CALL_PARTS['direction']} {CALL_PARTS['catalyst']}: "
        f"{CALL_PARTS['arithmetic']}. {CALL_PARTS['invalidation']}"
    )


def main() -> None:
    text = build_call()
    assert 1 <= len(text) <= 240, f"call is {len(text)} chars, must be 1-240"
    assert text.strip(), "call must not be only whitespace"
    # Arithmetic: Dec 8 high minus half the $224.00 rise from the low.
    assert abs((1467.20 - 0.50 * 224.00) - 1355.20) < 0.005
    assert abs((1467.20 - 1243.20) - 224.00) < 0.005
    data = text.encode("utf-8")
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "wb") as f:
            f.write(data)
    except OSError:
        pass
    local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    with open(local, "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
