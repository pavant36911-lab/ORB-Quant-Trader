from collectors.collector_manager import CollectorManager

print("\nTesting Collector Manager...\n")

manager = CollectorManager()

data = manager.collect("NSE_INDEX|Nifty 50")

print(data)

assert data.price.last_price is not None

print("\n✅ Collector Manager Test Passed")