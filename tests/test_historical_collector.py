from datetime import date, timedelta

from collectors.historical_collector import HistoricalCollector


print("\nTesting Historical Collector...\n")

collector = HistoricalCollector()

to_date = date.today()
from_date = to_date - timedelta(days=5)

candles = collector.collect(
    instrument_key="NSE_INDEX|Nifty 50",
    from_date=from_date.isoformat(),
    to_date=to_date.isoformat(),
)

print(candles)

assert len(candles.candles) > 0

print("\nCandles :", len(candles.candles))

print("\n✅ HistoricalCollector Test Passed")