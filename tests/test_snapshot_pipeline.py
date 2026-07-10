from collectors.collector_manager import CollectorManager
from market.snapshot_builder import SnapshotBuilder

print("\nTesting Snapshot Pipeline...\n")

manager = CollectorManager()

collected_data = manager.collect(
    instrument_key="NSE_INDEX|Nifty 50",
    from_date="2026-07-09",
    to_date="2026-07-10",
)

builder = SnapshotBuilder()

snapshot = builder.build(collected_data)

print(snapshot)

assert snapshot.live_price == collected_data.price.last_price
assert snapshot.historical_candles is not None
assert len(snapshot.historical_candles.candles) > 0

print(
    f"\nHistorical Candles Loaded: {len(snapshot.historical_candles.candles)}"
)

print("\n✅ Snapshot Pipeline Test Passed")