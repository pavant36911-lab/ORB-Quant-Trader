from datetime import datetime

from market.vix_snapshot import VIXSnapshot


snapshot = VIXSnapshot(
    timestamp=datetime.now(),

    instrument_key="NSE_INDEX|India VIX",

    value=13.82,

    open=13.40,

    high=13.95,

    low=13.21,

    close=13.82,

    net_change=0.42,
)

print()
print(snapshot)

assert snapshot.value == 13.82

print("\n✅ VIXSnapshot Test Passed")