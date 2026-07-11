from evidence.evidence_snapshot import EvidenceSnapshot

from evidence.providers.ema_provider import EMAProvider
from evidence.providers.rsi_provider import RSIProvider
from evidence.providers.atr_provider import ATRProvider
from evidence.providers.macd_provider import MACDProvider
from evidence.providers.adx_provider import ADXProvider
from evidence.providers.vwap_provider import VWAPProvider
from evidence.providers.volume_provider import VolumeProvider
from evidence.providers.market_context_provider import MarketContextProvider
from evidence.providers.news_provider import NewsProvider
from evidence.providers.institutional_provider import InstitutionalProvider
from evidence.providers.global_market_provider import GlobalMarketProvider
from evidence.providers.macro_provider import MacroProvider


class EvidenceManager:
    """
    Responsibility:
        Execute every Evidence Provider and
        aggregate the results into one EvidenceSnapshot.

    Not Responsible:
        - Indicator calculation
        - Market data collection
        - Decision making
    """

    def __init__(self):

        self._ema = EMAProvider()

        self._rsi = RSIProvider()

        self._atr = ATRProvider()

        self._macd = MACDProvider()

        self._adx = ADXProvider()

        self._vwap = VWAPProvider()

        self._volume = VolumeProvider()

        self._market_context = MarketContextProvider()

        self._news = NewsProvider()

        self._institutional = InstitutionalProvider()

        self._global_market = GlobalMarketProvider()

        self._macro = MacroProvider()

    def evaluate(
        self,
        collected_data,
        indicator_snapshot,
    ) -> EvidenceSnapshot:

        return EvidenceSnapshot(

            ema=self._ema.evaluate(
                indicator_snapshot
            ),

            rsi=self._rsi.evaluate(
                indicator_snapshot
            ),

            atr=self._atr.evaluate(
                indicator_snapshot
            ),

            macd=self._macd.evaluate(
                indicator_snapshot
            ),

            adx=self._adx.evaluate(
                indicator_snapshot
            ),

            vwap=self._vwap.evaluate(
                collected_data,
                indicator_snapshot
            ),

            volume=self._volume.evaluate(
                indicator_snapshot
            ),

            market_context=self._market_context.evaluate(
                collected_data,
                indicator_snapshot
            ),

            news=self._news.evaluate(
                collected_data
            ),

            institutional=self._institutional.evaluate(
                collected_data
            ),

            global_market=self._global_market.evaluate(
                collected_data
            ),

            macro=self._macro.evaluate(
                collected_data
            ),
        )