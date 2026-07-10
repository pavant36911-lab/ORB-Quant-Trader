from collectors.price_collector import PriceCollector


print("\nTesting Price Collector...\n")

collector = PriceCollector()

quote = collector.get_latest_price("NSE_INDEX|Nifty 50")

print(quote)

assert quote.instrument_key == "NSE_INDEX|Nifty 50"
assert quote.last_price is not None
assert quote.timestamp is not None

print("\n✅ Price Collector Test Passed")