from collectors.historical_collector import HistoricalCollector

print("\nTesting Historical Collector...\n")

collector = HistoricalCollector()

history = collector.get_historical_candles(
    instrument_key="NSE_INDEX|Nifty 50",
    from_date="2026-07-09",
    to_date="2026-07-10",
)

print(history)

assert len(history.candles) > 0

print(f"\nLoaded {len(history.candles)} candles")

print("\n✅ Historical Collector Test Passed")