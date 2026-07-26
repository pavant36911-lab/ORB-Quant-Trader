from datetime import datetime, timedelta
from unittest.mock import Mock
import pytest
from dataclasses import replace

from market.collected_data import CollectedData
from market.historical_candles import Candle, HistoricalCandles
from market_context.builder import MarketContextBuilder
from market_context.market_context_snapshot import (
    MarketContextSnapshot,
    MarketRegime,
    SessionState,
)
from market_context.market_context_snapshot import ORBState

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

    def create_collected_data_from_candles(
        self,
        candles,
    ) -> CollectedData:

        historical_candles = HistoricalCandles(
            instrument_key="NIFTY",
            interval="1minute",
            candles=candles,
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
    def create_candles(
        self,
        lows: list[float],
        highs: list[float],
    ) -> tuple[Candle, ...]:

        candles = []

        start = datetime(2026, 1, 1, 9, 15)

        for i, (low, high) in enumerate(zip(lows, highs)):

                candles.append(
                Candle(
                timestamp=start + timedelta(minutes=i),
                open=low,
                high=high,
                low=low,
                close=high,
                volume=1000,
            )
        )

        return tuple(candles)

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
    
    def test_should_calculate_orb_high(self):

     candles = (
        Candle(datetime(2026, 1, 1, 9, 15), 100, 101, 99, 100, 1000),
        Candle(datetime(2026, 1, 1, 9, 16), 100, 104, 98, 100, 1000),
        Candle(datetime(2026, 1, 1, 9, 17), 100, 102, 97, 100, 1000),
        Candle(datetime(2026, 1, 1, 9, 30), 100, 110, 95, 100, 1000),
    )

     collected_data = self.create_collected_data_from_candles(candles)

     result = self.builder.build(collected_data)

     assert result.orb_high == 104

    def test_should_calculate_orb_low(self):

     candles = (
        Candle(datetime(2026, 1, 1, 9, 15), 100, 101, 99, 100, 1000),
        Candle(datetime(2026, 1, 1, 9, 16), 100, 104, 98, 100, 1000),
        Candle(datetime(2026, 1, 1, 9, 17), 100, 102, 97, 100, 1000),
        Candle(datetime(2026, 1, 1, 9, 30), 100, 110, 95, 100, 1000),
    )

     collected_data = self.create_collected_data_from_candles(candles)

     result = self.builder.build(collected_data)

     assert result.orb_low == 97

    def test_should_return_not_formed_when_orb_is_still_forming(self):

     collected_data = self.create_collected_data(9, 20)

     result = self.builder.build(collected_data)

     assert result.orb_state == ORBState.NOT_FORMED

    def test_should_return_breakout_when_close_above_orb_high(self):

     candles = (
        Candle(datetime(2026, 1, 1, 9, 15), 100, 101, 99, 100, 1000),
        Candle(datetime(2026, 1, 1, 9, 16), 100, 104, 98, 100, 1000),
        Candle(datetime(2026, 1, 1, 9, 17), 100, 102, 97, 100, 1000),
        Candle(datetime(2026, 1, 1, 9, 30), 104, 106, 103, 105, 1000),
    )

     collected_data = self.create_collected_data_from_candles(candles)

     result = self.builder.build(collected_data)

     assert result.orb_state == ORBState.BREAKOUT

    def test_should_return_breakdown_when_close_below_orb_low(self):

     candles = (
        Candle(datetime(2026, 1, 1, 9, 15), 100, 101, 99, 100, 1000),
        Candle(datetime(2026, 1, 1, 9, 16), 100, 104, 98, 100, 1000),
        Candle(datetime(2026, 1, 1, 9, 17), 100, 102, 97, 100, 1000),
        Candle(datetime(2026, 1, 1, 9, 30), 96, 97, 95, 96, 1000),
    )

     collected_data = self.create_collected_data_from_candles(candles)

     result = self.builder.build(collected_data)

     assert result.orb_state == ORBState.BREAKDOWN
    
    def test_should_return_formed_when_close_inside_orb_range(self):

     candles = (
        Candle(datetime(2026, 1, 1, 9, 15), 100, 101, 99, 100, 1000),
        Candle(datetime(2026, 1, 1, 9, 16), 100, 104, 98, 100, 1000),
        Candle(datetime(2026, 1, 1, 9, 17), 100, 102, 97, 100, 1000),
        Candle(datetime(2026, 1, 1, 9, 30), 100, 103, 99, 102, 1000),
    )

     collected_data = self.create_collected_data_from_candles(candles)

     result = self.builder.build(collected_data)

     assert result.orb_state == ORBState.FORMED

    def test_should_return_zero_gap_when_no_previous_day_exists(self):

     candles = (
        Candle(datetime(2026, 1, 2, 9, 15), 100, 101, 99, 100, 1000),
    )

     collected_data = self.create_collected_data_from_candles(candles)

     result = self.builder.build(collected_data)

     assert result.gap_percent == 0.0
    
     import pytest


    def test_should_calculate_positive_gap_percent(self):

     candles = (
        # Previous day
        Candle(datetime(2026, 1, 1, 15, 29), 99, 101, 98, 100, 1000),

        # Current day
        Candle(datetime(2026, 1, 2, 9, 15), 102, 103, 101, 102, 1000),
    )

     collected_data = self.create_collected_data_from_candles(candles)

     result = self.builder.build(collected_data)

     assert result.gap_percent == pytest.approx(2.0)

    def test_should_calculate_negative_gap_percent(self):

     candles = (
        # Previous day
        Candle(datetime(2026, 1, 1, 15, 29), 99, 101, 98, 100, 1000),

        # Current day
        Candle(datetime(2026, 1, 2, 9, 15), 98, 99, 97, 98, 1000),
    )

     collected_data = self.create_collected_data_from_candles(candles)

     result = self.builder.build(collected_data)

     assert result.gap_percent == pytest.approx(-2.0)

    def test_should_return_unknown_when_not_enough_candles(self):

        candles = self.create_candles(
            lows=[100] * 10,
            highs=[101] * 10,
    )

        collected_data = self.create_collected_data_from_candles(candles)

        result = self.builder.build(collected_data)

        assert result.regime == MarketRegime.UNKNOWN
    def test_should_return_trending_when_range_exceeds_threshold(self):

        lows = [100] * 20
        highs = [102] * 20

        candles = self.create_candles(
        lows=lows,
        highs=highs,
    )

        collected_data = self.create_collected_data_from_candles(candles)

        result = self.builder.build(collected_data)

        assert result.regime == MarketRegime.TRENDING
    def test_should_return_ranging_when_range_is_below_threshold(self):

        lows = [100] * 20
        highs = [100.5] * 20

        candles = self.create_candles(
        lows=lows,
        highs=highs,
    )

        collected_data = self.create_collected_data_from_candles(candles)

        result = self.builder.build(collected_data)

        assert result.regime == MarketRegime.RANGING
    def test_should_return_true_when_today_is_expiry_day(self):

        collected_data = self.create_collected_data(
            hour=10,
            minute=0,
        )

        collected_data = replace(
            collected_data,
            option_expiry="2026-01-01",
        )

        result = self.builder.build(collected_data)

        assert result.expiry_day is True

    def test_should_return_false_when_today_is_not_expiry_day(self):

        collected_data = self.create_collected_data(
            hour=10,
            minute=0,
        )

        collected_data = replace(
            collected_data,
            option_expiry="2026-01-08",
        )

        result = self.builder.build(collected_data)

        assert result.expiry_day is False