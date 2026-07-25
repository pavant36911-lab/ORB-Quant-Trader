"""
QDE Test Factory

Responsibility
--------------
Build reusable immutable snapshots for integration tests.

Design
------
- Lazy creation
- Cached objects
- Reset support
- No duplicated object creation
"""

from datetime import timedelta

from tests.test_constants import *

from market.historical_candles import Candle, HistoricalCandles
from market.price_quote import PriceQuote
from market.option_chain_snapshot import OptionChainSnapshot
from market.vix_snapshot import VIXSnapshot
from market.institutional_snapshot import InstitutionalSnapshot
from market.news_snapshot import NewsSnapshot
from market.global_market_snapshot import GlobalMarketSnapshot
from market.macro_snapshot import MacroSnapshot
from market.collected_data import CollectedData

from indicators.indicator_manager import IndicatorManager
from market_context.market_context_manager import MarketContextManager
from evidence.evidence_manager import EvidenceManager
from decision.decision_manager import DecisionManager


class QDETestFactory:

    def __init__(self):

        self.reset()

    # ==========================================================
    # Cache
    # ==========================================================

    def reset(self):

        self._cache = {}

    # ==========================================================
    # Internal Helper
    # ==========================================================

    def _get(self, key, builder):

        if key not in self._cache:

            self._cache[key] = builder()

        return self._cache[key]

    # ==========================================================
    # Base Objects
    # ==========================================================

    @property
    def collected_data(self):

        return self._get(
            "collected_data",
            self._build_collected_data,
        )

    @property
    def indicator_snapshot(self):

        return self._get(
            "indicator_snapshot",
            lambda: IndicatorManager().calculate(
                self.collected_data
            ),
        )

    @property
    def market_context_snapshot(self):

        return self._get(
            "market_context_snapshot",
            lambda: MarketContextManager().build(
                self.collected_data,
                self.indicator_snapshot,       # ← fix: pass indicator_snapshot
            ),
        )

    @property
    def evidence_snapshot(self):

        return self._get(
            "evidence_snapshot",
            lambda: EvidenceManager().evaluate(
                self.collected_data,
                self.indicator_snapshot,
            ),
        )

    @property
    def decision_snapshot(self):

        return self._get(
            "decision_snapshot",
            lambda: DecisionManager().evaluate(
                self.evidence_snapshot,
                self.market_context_snapshot,
            ),
        )

    # ==========================================================
    # Builders
    # ==========================================================

    def _build_collected_data(self):

        candles = []

        price = DEFAULT_OPEN

        for i in range(DEFAULT_CANDLE_COUNT):

            candles.append(

                Candle(

                    timestamp=DEFAULT_TIMESTAMP + timedelta(minutes=i),

                    open=price,

                    high=price + DEFAULT_HIGH_OFFSET,

                    low=price - DEFAULT_LOW_OFFSET,

                    close=price + DEFAULT_PRICE_INCREMENT,

                    volume=DEFAULT_VOLUME + (i * 10),

                )

            )

            price += DEFAULT_PRICE_INCREMENT

        historical = HistoricalCandles(

            instrument_key=DEFAULT_SYMBOL,

            interval="1minute",

            candles=tuple(candles),

        )

        price_quote = PriceQuote(

            instrument_key=DEFAULT_SYMBOL,

            last_price=DEFAULT_LAST_PRICE,

            timestamp=DEFAULT_TIMESTAMP,

            open=DEFAULT_OPEN,

            high=DEFAULT_HIGH,

            low=DEFAULT_LOW,

            close=DEFAULT_CLOSE,

        )

        option_chain = OptionChainSnapshot(

            timestamp=DEFAULT_TIMESTAMP,

            instrument_key=DEFAULT_SYMBOL,

            expiry=DEFAULT_EXPIRY,

            spot_price=DEFAULT_LAST_PRICE,

            pcr=DEFAULT_PCR,

            strikes=(),

        )

        vix = VIXSnapshot(

            timestamp=DEFAULT_TIMESTAMP,

            instrument_key="NSE_INDEX|India VIX",

            value=DEFAULT_VIX,

            open=DEFAULT_VIX,

            high=DEFAULT_VIX,

            low=DEFAULT_VIX,

            close=DEFAULT_VIX,

            net_change=0,

        )

        institutional = InstitutionalSnapshot(

            timestamp=DEFAULT_TIMESTAMP,

            trading_date=DEFAULT_TIMESTAMP.date(),

            fii_buy=0,
            fii_sell=0,
            fii_net=0,

            dii_buy=0,
            dii_sell=0,
            dii_net=0,

        )

        news = NewsSnapshot(

            timestamp=DEFAULT_TIMESTAMP,

            source="Test",

            articles=(),

        )

        global_market = GlobalMarketSnapshot(

            timestamp=DEFAULT_TIMESTAMP,

            indices=(),

        )

        macro = MacroSnapshot(

            timestamp=DEFAULT_TIMESTAMP,

            events=(),

        )

        return CollectedData(

            price_quote=price_quote,

            historical_candles=historical,

            option_chain=option_chain,

            vix=vix,

            institutional=institutional,

            news=news,

            global_market=global_market,

            macro=macro,
            option_expiry=DEFAULT_EXPIRY,

        )