from datetime import datetime

from market.collected_data import CollectedData
from market.option_chain_snapshot import OptionChainSnapshot
from market_context.analyzers.pcr_analyzer import PcrAnalyzer


class TestPcrAnalyzer:

    def setup_method(self):

        self.analyzer = PcrAnalyzer()

    def test_should_return_zero_when_option_chain_is_none(self):

        collected_data = CollectedData(
            price_quote=None,
            historical_candles=None,
            option_chain=None,
            vix=None,
            institutional=None,
            news=None,
            global_market=None,
            macro=None,
            option_expiry="2026-01-08",
        )

        result = self.analyzer.analyze(collected_data)

        assert result == 0.0

    def test_should_return_pcr(self):

        option_chain = OptionChainSnapshot(
            timestamp=datetime(2026, 1, 1, 9, 15),
            instrument_key="NIFTY",
            expiry="2026-01-08",
            spot_price=24000,
            pcr=1.18,
            strikes=(),
        )

        collected_data = CollectedData(
            price_quote=None,
            historical_candles=None,
            option_chain=option_chain,
            vix=None,
            institutional=None,
            news=None,
            global_market=None,
            macro=None,
            option_expiry="2026-01-08",
        )

        result = self.analyzer.analyze(collected_data)

        assert result == 1.18