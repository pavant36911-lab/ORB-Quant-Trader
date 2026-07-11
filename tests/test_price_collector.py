from collectors.price_collector import PriceCollector


print("\nTesting Price Collector...\n")

collector = PriceCollector()

quote = collector.collect(
    "NSE_INDEX|Nifty 50",
)

print(quote)

assert quote.instrument_key is not None
assert quote.last_price > 0

print("\n✅ PriceCollector Test Passed")