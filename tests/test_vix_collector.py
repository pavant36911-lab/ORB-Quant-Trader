from collectors.vix_collector import VIXCollector


INDIA_VIX = "NSE_INDEX|India VIX"


print("\nTesting VIX Collector...\n")

collector = VIXCollector()

snapshot = collector.collect(
    INDIA_VIX,
)

print(snapshot)

assert snapshot.instrument_key == INDIA_VIX

assert snapshot.value > 0

print("\n✅ VIXCollector Test Passed")