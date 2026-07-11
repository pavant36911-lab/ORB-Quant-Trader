from collectors.news_collector import NewsCollector
from providers.dummy_news_provider import DummyNewsProvider


print("\nTesting News Collector...\n")

provider = DummyNewsProvider()

collector = NewsCollector(provider)

snapshot = collector.collect(
    instrument_key="NSE_INDEX|Nifty 50",
)

print(snapshot)

print()

print("Source:", snapshot.source)
print("Articles:", len(snapshot.articles))

print()

for article in snapshot.articles:

    print("--------------------------------")

    print("Title      :", article.title)
    print("Publisher  :", article.publisher)
    print("Category   :", article.category)
    print("Instrument :", article.mentioned_symbols)

assert snapshot.source == "dummy"
assert len(snapshot.articles) == 1

print("\n✅ NewsCollector Test Passed")