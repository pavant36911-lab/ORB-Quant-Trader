from scheduler.scheduler import Scheduler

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


print("\nTesting Scheduler...\n")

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

scheduler = Scheduler(manager)

request = CollectionRequest(
    instrument_key="NSE_INDEX|Nifty 50",
    interval="1",
    option_expiry="2026-07-30",
)

data = scheduler.run(request)

assert data.price_quote is not None
assert data.historical_candles is not None
assert data.option_chain is not None
assert data.vix is not None
assert data.institutional is not None
assert data.news is not None
assert data.global_market is not None
assert data.macro is not None

print("\n✅ Scheduler Test Passed")