from datetime import datetime

from market.collected_data import CollectedData
from market.option_chain_snapshot import (
    OptionChainSnapshot,
    OptionStrike,
    OptionLeg,
    OptionGreeks,
)
from market_context.analyzers.oi_bias_analyzer import OIBiasAnalyzer


class TestOIBiasAnalyzer:

    def setup_method(self):

        self.analyzer = OIBiasAnalyzer()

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

    def test_should_return_put_oi_minus_call_oi(self):

        greeks = OptionGreeks(
            iv=0,
            delta=0,
            gamma=0,
            theta=0,
            vega=0,
        )

        call = OptionLeg(
            instrument_key="CALL",
            ltp=100,
            volume=100,
            oi=4000,
            previous_oi=3900,
            close_price=100,
            bid_price=99,
            bid_quantity=10,
            ask_price=101,
            ask_quantity=10,
            greeks=greeks,
        )

        put = OptionLeg(
            instrument_key="PUT",
            ltp=100,
            volume=100,
            oi=7000,
            previous_oi=6900,
            close_price=100,
            bid_price=99,
            bid_quantity=10,
            ask_price=101,
            ask_quantity=10,
            greeks=greeks,
        )

        option_chain = OptionChainSnapshot(
            timestamp=datetime(2026, 1, 1, 9, 15),
            instrument_key="NIFTY",
            expiry="2026-01-08",
            spot_price=24000,
            pcr=1.0,
            strikes=(
                OptionStrike(
                    strike_price=24000,
                    call=call,
                    put=put,
                ),
            ),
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

        assert result == 3000