from collectors.global_market_collector import GlobalMarketCollector
from providers.composite_global_provider import CompositeGlobalProvider
from providers.dummy_global_provider import DummyGlobalProvider


print("\nTesting Global Market Collector...\n")

provider = CompositeGlobalProvider(
    providers=[
        DummyGlobalProvider(),
    ]
)

collector = GlobalMarketCollector(provider)

snapshot = collector.collect()

print(snapshot)

print()

print("Provider :", provider.source_name)
print("Indices  :", len(snapshot.indices))

print()

for index in snapshot.indices:

    print("--------------------------------")

    print("Name     :", index.name)
    print("Price    :", index.last_price)
    print("Change   :", index.net_change)
    print("% Change :", index.percent_change)

assert len(snapshot.indices) == 3

print("\n✅ GlobalMarketCollector Test Passed")