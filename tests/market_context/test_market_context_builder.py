from datetime import datetime
from unittest.mock import Mock

from market.collected_data import CollectedData
from market.historical_candles import Candle, HistoricalCandles
from market_context.builder import MarketContextBuilder
from market_context.market_context_snapshot import (
    MarketContextSnapshot,
    SessionState,
)

class TestMarketContextBuilder:

    def setup_method(self):
        self.builder = MarketContextBuilder()

    def create_collected_data(
    self,
    hour: int,
    minute: int,
) -> CollectedData:

     candle = Candle(
        timestamp=datetime(2026, 1, 1, hour, minute),
        open=100.0,
        high=101.0,
        low=99.0,
        close=100.0,
        volume=1000,
    )

     historical_candles = HistoricalCandles(
        instrument_key="NIFTY",
        interval="1minute",
        candles=(candle,),
    )

     return CollectedData(
        price_quote=None,
        historical_candles=historical_candles,
        option_chain=None,
        vix=None,
        institutional=None,
        news=None,
        global_market=None,
        macro=None,
        option_expiry="2026-01-08",
    )

    def test_should_return_pre_market_session(self):

     collected_data = self.create_collected_data(9, 10)

     result = self.builder.build(collected_data)

     assert result.session == SessionState.PRE_MARKET

    def test_should_return_orb_session(self):

     candle = Candle(
        timestamp=datetime(2026, 1, 1, 9, 20),
        open=100.0,
        high=101.0,
        low=99.0,
        close=100.0,
        volume=1000,
    )

     historical_candles = HistoricalCandles(
        instrument_key="NIFTY",
        interval="1minute",
        candles=(candle,),
    )

     collected_data = CollectedData(
        price_quote=None,
        historical_candles=historical_candles,
        option_chain=None,
        vix=None,
        institutional=None,
        news=None,
        global_market=None,
        macro=None,
        option_expiry="2026-01-08",
    )

     result = self.builder.build(collected_data)

     assert result.session == SessionState.ORB_FORMING

    def test_should_return_entry_window_session(self):

     candle = Candle(
        timestamp=datetime(2026, 1, 1, 10, 0),
        open=100.0,
        high=101.0,
        low=99.0,
        close=100.0,
        volume=1000,
    )

     historical_candles = HistoricalCandles(
        instrument_key="NIFTY",
        interval="1minute",
        candles=(candle,),
    )

     collected_data = CollectedData(
        price_quote=None,
        historical_candles=historical_candles,
        option_chain=None,
        vix=None,
        institutional=None,
        news=None,
        global_market=None,
        macro=None,
        option_expiry="2026-01-08",
    )

     result = self.builder.build(collected_data)

     assert result.session == SessionState.ENTRY_WINDOW
    
    def test_should_return_position_management_session(self):

     candle = Candle(
        timestamp=datetime(2026, 1, 1, 15, 20),
        open=100.0,
        high=101.0,
        low=99.0,
        close=100.0,
        volume=1000,
    )

     historical_candles = HistoricalCandles(
        instrument_key="NIFTY",
        interval="1minute",
        candles=(candle,),
    )

     collected_data = CollectedData(
        price_quote=None,
        historical_candles=historical_candles,
        option_chain=None,
        vix=None,
        institutional=None,
        news=None,
        global_market=None,
        macro=None,
        option_expiry="2026-01-08",
    )

     result = self.builder.build(collected_data)

     assert result.session == SessionState.POSITION_MANAGEMENT

    def test_should_return_force_exit_session(self):

     candle = Candle(
        timestamp=datetime(2026, 1, 1, 15, 27),
        open=100.0,
        high=101.0,
        low=99.0,
        close=100.0,
        volume=1000,
    )

     historical_candles = HistoricalCandles(
        instrument_key="NIFTY",
        interval="1minute",
        candles=(candle,),
    )

     collected_data = CollectedData(
        price_quote=None,
        historical_candles=historical_candles,
        option_chain=None,
        vix=None,
        institutional=None,
        news=None,
        global_market=None,
        macro=None,
        option_expiry="2026-01-08",
    )

     result = self.builder.build(collected_data)

     assert result.session == SessionState.FORCE_EXIT
    
    def test_should_return_closed_session(self):

     candle = Candle(
        timestamp=datetime(2026, 1, 1, 15, 31),
        open=100.0,
        high=101.0,
        low=99.0,
        close=100.0,
        volume=1000,
    )

     historical_candles = HistoricalCandles(
        instrument_key="NIFTY",
        interval="1minute",
        candles=(candle,),
    )

     collected_data = CollectedData(
        price_quote=None,
        historical_candles=historical_candles,
        option_chain=None,
        vix=None,
        institutional=None,
        news=None,
        global_market=None,
        macro=None,
        option_expiry="2026-01-08",
    )

     result = self.builder.build(collected_data)

     assert result.session == SessionState.CLOSED