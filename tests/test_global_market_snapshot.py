from datetime import datetime

from market.global_market_snapshot import (
    GlobalMarketIndex,
    GlobalMarketSnapshot,
)


snapshot = GlobalMarketSnapshot(
    timestamp=datetime.now(),

    indices=(
        GlobalMarketIndex(
            name="Dow Jones",
            last_price=45231.25,
            net_change=215.40,
            percent_change=0.48,
        ),
        GlobalMarketIndex(
            name="Nasdaq",
            last_price=20156.80,
            net_change=-82.15,
            percent_change=-0.41,
        ),
        GlobalMarketIndex(
            name="Nikkei 225",
            last_price=40122.90,
            net_change=126.70,
            percent_change=0.32,
        ),
    ),
)

print()
print(snapshot)

assert len(snapshot.indices) == 3

print("\n✅ GlobalMarketSnapshot Test Passed")