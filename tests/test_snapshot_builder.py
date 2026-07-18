from collectors.collector_manager import CollectorManager

from collectors.price_collector import PriceCollector
from collectors.historical_collector import HistoricalCollector
from collectors.option_chain_collector import OptionChainCollector
from collectors.vix_collector import VIXCollector
from collectors.institutional_collector import InstitutionalCollector
from collectors.macro_collector import MacroCollector
from collectors.news_collector import NewsCollector
from collectors.global_market_collector import GlobalMarketCollector

from providers.dummy_news_provider import DummyNewsProvider
from providers.dummy_global_provider import DummyGlobalProvider

from market.collection_request import CollectionRequest
from market.snapshot_builder import SnapshotBuilder


print("\nTesting SnapshotBuilder...\n")

manager = CollectorManager(
    price_collector=PriceCollector(),
    historical_collector=HistoricalCollector(),
    option_chain_collector=OptionChainCollector(),
    vix_collector=VIXCollector(),
    institutional_collector=InstitutionalCollector(),
    macro_collector=MacroCollector(),
    news_collector=NewsCollector(
        provider=DummyNewsProvider(),
    ),
    global_market_collector=GlobalMarketCollector(
        provider=DummyGlobalProvider(),
    ),
)

request = CollectionRequest(
    instrument_key="NSE_INDEX|Nifty 50",
    interval="1",
    option_expiry="2026-07-30",
)

collected_data = manager.collect(request)

builder = SnapshotBuilder()

snapshot = builder.build(collected_data)

assert snapshot.live_price == collected_data.price_quote.last_price
assert snapshot.historical_candles == collected_data.historical_candles
assert snapshot.option_chain == collected_data.option_chain
assert snapshot.india_vix == collected_data.vix

print(snapshot)

print("\n✅ SnapshotBuilder Test Passed")