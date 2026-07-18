from datetime import date, timedelta

from collectors.global_market_collector import GlobalMarketCollector
from collectors.historical_collector import HistoricalCollector
from collectors.institutional_collector import InstitutionalCollector
from collectors.macro_collector import MacroCollector
from collectors.news_collector import NewsCollector
from collectors.option_chain_collector import OptionChainCollector
from collectors.price_collector import PriceCollector
from collectors.vix_collector import VIXCollector

from market.collected_data import CollectedData
from market.collection_request import CollectionRequest


class CollectorManager:
    """
    Coordinates one complete market data collection cycle.

    Responsibility:
        - Own collector dependencies
        - Execute collectors
        - Return one CollectedData

    Not Responsible:
        - Scheduling
        - Validation
        - Decision making
    """

    def __init__(
        self,
        price_collector: PriceCollector,
        historical_collector: HistoricalCollector,
        option_chain_collector: OptionChainCollector,
        vix_collector: VIXCollector,
        institutional_collector: InstitutionalCollector,
        macro_collector: MacroCollector,
        news_collector: NewsCollector,
        global_market_collector: GlobalMarketCollector,
    ):
        self._price = price_collector
        self._historical = historical_collector
        self._option_chain = option_chain_collector
        self._vix = vix_collector
        self._institutional = institutional_collector
        self._macro = macro_collector
        self._news = news_collector
        self._global_market = global_market_collector

    def collect(
        self,
        request: CollectionRequest,
    ) -> CollectedData:

        today = date.today()

        from_date = (
            today - timedelta(days=request.lookback_days)
        ).isoformat()

        to_date = today.isoformat()

        return CollectedData(

            price_quote=self._price.collect(
                request.instrument_key,
            ),

            historical_candles=self._historical.collect(
                instrument_key=request.instrument_key,
                from_date=from_date,
                to_date=to_date,
                unit="minutes",
                interval="1",
            ),

            option_chain=self._option_chain.collect(
                request.instrument_key,
            ),

            vix=self._vix.collect(
                "NSE_INDEX|India VIX",
            ),

            institutional=self._institutional.collect(),

            news=self._news.collect(
                request.instrument_key,
            ),

            global_market=self._global_market.collect(),

            macro=self._macro.collect(),

            option_expiry=request.option_expiry,

        )