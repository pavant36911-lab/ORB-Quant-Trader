from collectors.historical_collector import HistoricalCollector
from market.instruments import NIFTY_50

print("\nTesting HistoricalCollector...\n")

collector = HistoricalCollector()

history = collector.collect(
    instrument_key=NIFTY_50,
    from_date="2026-07-10",
    to_date="2026-07-18",
    unit="minutes",
    interval="1",
)

assert history is not None
assert len(history.candles) > 0

print(f"Candles Loaded: {len(history.candles)}")

print("\n✅ HistoricalCollector Test Passed")