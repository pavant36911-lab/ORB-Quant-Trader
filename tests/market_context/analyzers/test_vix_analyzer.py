from datetime import datetime

from market.collected_data import CollectedData
from market_context.analyzers.vix_analyzer import VixAnalyzer
from market.vix_snapshot import VIXSnapshot


class TestVixAnalyzer:

    def setup_method(self):

        self.analyzer = VixAnalyzer()

    def test_should_return_zero_when_vix_is_none(self):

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

    def test_should_return_vix_value(self):

        collected_data = CollectedData(
            price_quote=None,
            historical_candles=None,
            option_chain=None,
            vix=VIXSnapshot(
                timestamp=datetime(2026, 1, 1, 9, 15),
                instrument_key="INDIA_VIX",
                value=14.75,
                open=14.50,
                high=15.10,
                low=14.40,
                close=14.75,
                net_change=0.25,
            ),
            institutional=None,
            news=None,
            global_market=None,
            macro=None,
            option_expiry="2026-01-08",
        )

        result = self.analyzer.analyze(collected_data)

        assert result == 14.75