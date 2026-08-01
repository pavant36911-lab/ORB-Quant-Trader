"""
Integration Tests for BacktestSessionRunner

Responsibility
--------------
Verify BacktestSessionRunner's orchestration behavior end-to-end,
using the real pipeline components (MarketContextBuilder,
MarketAnalysisPipeline, DecisionManager, StrategyManager,
RiskManager, ExecutionSimulator) - not mocks. This mirrors how
tests/test_strategy_manager.py exercises the pipeline.

Pipeline
--------
CollectedData
    -> MarketContextBuilder
    -> MarketAnalysisPipeline
    -> DecisionManager
    -> StrategyManager
    -> RiskManager
    -> ExecutionSimulator
"""

from datetime import datetime, timedelta

import pytest

from market.historical_candles import Candle, HistoricalCandles
from market.option_chain_snapshot import OptionChainSnapshot
from market.vix_snapshot import VIXSnapshot

from market_context.builder import MarketContextBuilder
from market_analysis.market_analysis_pipeline import MarketAnalysisPipeline
from indicators.indicator_manager import IndicatorManager
from evidence.evidence_manager import EvidenceManager
from decision.decision_manager import DecisionManager
from strategy.strategy_manager import StrategyManager
from risk.risk_manager import RiskManager
from backtesting.execution_simulator import ExecutionSimulator
from backtesting.exit_reason import ExitReason

from backtesting.backtest_session_runner import BacktestSessionRunner


# ---------------------------------------------------------------------
# Shared Fixtures
# ---------------------------------------------------------------------

@pytest.fixture
def runner() -> BacktestSessionRunner:
    """
    Build a BacktestSessionRunner wired with real pipeline components.
    """

    return BacktestSessionRunner(
        market_context_builder=MarketContextBuilder(),
        market_analysis_pipeline=MarketAnalysisPipeline(
            IndicatorManager(),
            EvidenceManager(),
        ),
        decision_manager=DecisionManager(),
        strategy_manager=StrategyManager(),
        risk_manager=RiskManager(),
        execution_simulator=ExecutionSimulator(),
    )


@pytest.fixture
def vix_snapshot() -> VIXSnapshot:
    """A single fixed, calm-market VIX snapshot used across a run."""

    return VIXSnapshot(
        timestamp=datetime(2026, 7, 20),
        instrument_key="INDIA VIX",
        value=12.5,
        open=12.5,
        high=12.7,
        low=12.3,
        close=12.5,
        net_change=0.0,
    )


@pytest.fixture
def option_chain_snapshot() -> OptionChainSnapshot:
    """A single fixed option chain snapshot used across a run."""

    return OptionChainSnapshot(
        timestamp=datetime(2026, 7, 20),
        instrument_key="NSE_INDEX|Nifty 50",
        expiry="2099-12-31",
        spot_price=20000.0,
        pcr=1.1,
        strikes=(),
    )


def _lookback_candles(
    day_open: datetime,
    start_price: float,
) -> list[Candle]:
    """
    Build 40 minutes of calm pre-market history ending right before
    day_open, so indicators have enough lookback by market open.
    """

    candles = []

    price = start_price

    lookback_start = day_open - timedelta(minutes=40)

    for i in range(40):

        open_price = price
        high = price + 3
        low = price - 3
        close = price + 0.5

        candles.append(
            Candle(
                timestamp=lookback_start + timedelta(minutes=i),
                open=open_price,
                high=high,
                low=low,
                close=close,
                volume=1800,
            )
        )

        price = close

    return candles


def _orb_window_candles(
    day_open: datetime,
    start_price: float,
) -> list[Candle]:
    """
    Build the first 15 one-minute-equivalent candles of a trading
    day (the Opening Range) with a tight, consistent range.
    """

    candles = []

    price = start_price

    for i in range(15):

        open_price = price
        high = price + 5
        low = price - 5
        close = price + 1

        candles.append(
            Candle(
                timestamp=day_open + timedelta(minutes=i),
                open=open_price,
                high=high,
                low=low,
                close=close,
                volume=2000,
            )
        )

        price = close

    return candles


def _breakout_day_candles(
    day_open: datetime,
    start_price: float,
) -> list[Candle]:
    """
    Build one full trading day: lookback + ORB window + a clean
    upward breakout candle + a strong continuation trend, so a
    BUY_CALL trade should trigger and hit target.
    """

    candles = _lookback_candles(day_open, start_price)

    orb_candles = _orb_window_candles(day_open, candles[-1].close)

    candles += orb_candles

    orb_high = max(c.high for c in orb_candles)

    breakout_close = orb_high + 20

    candles.append(
        Candle(
            timestamp=day_open + timedelta(minutes=15),
            open=orb_high + 1,
            high=breakout_close + 2,
            low=orb_high - 1,
            close=breakout_close,
            volume=6000,
        )
    )

    price = breakout_close

    for i in range(16, 90):

        open_price = price
        high = price + 15
        low = price - 3
        close = price + 8

        candles.append(
            Candle(
                timestamp=day_open + timedelta(minutes=i),
                open=open_price,
                high=high,
                low=low,
                close=close,
                volume=3000,
            )
        )

        price = close

    return candles


def _crash_day_candles(
    day_open: datetime,
    start_price: float,
) -> list[Candle]:
    """
    Build one full trading day: lookback + ORB window + an upward
    breakout candle followed immediately by a sharp reversal, so a
    BUY_CALL trade should trigger and then hit stop loss.
    """

    candles = _lookback_candles(day_open, start_price)

    orb_candles = _orb_window_candles(day_open, candles[-1].close)

    candles += orb_candles

    orb_high = max(c.high for c in orb_candles)

    orb_low = min(c.low for c in orb_candles)

    breakout_close = orb_high + 20

    candles.append(
        Candle(
            timestamp=day_open + timedelta(minutes=15),
            open=orb_high + 1,
            high=breakout_close + 2,
            low=orb_high - 1,
            close=breakout_close,
            volume=6000,
        )
    )

    # A quiet candle right after the breakout, small enough in range
    # to guarantee the entry price actually trades (fills) here.
    candles.append(
        Candle(
            timestamp=day_open + timedelta(minutes=16),
            open=breakout_close,
            high=breakout_close + 3,
            low=breakout_close - 3,
            close=breakout_close + 1,
            volume=4000,
        )
    )

    # Sharp reversal candle - crashes straight through the ORB low
    # (the stop loss level) right after entry has filled.
    candles.append(
        Candle(
            timestamp=day_open + timedelta(minutes=17),
            open=breakout_close + 1,
            high=breakout_close + 1,
            low=orb_low - 10,
            close=orb_low - 5,
            volume=6000,
        )
    )

    price = orb_low - 5

    for i in range(18, 90):

        open_price = price
        high = price + 3
        low = price - 3
        close = price - 1

        candles.append(
            Candle(
                timestamp=day_open + timedelta(minutes=i),
                open=open_price,
                high=high,
                low=low,
                close=close,
                volume=2000,
            )
        )

        price = close

    return candles


def _flat_day_candles(
    day_open: datetime,
    start_price: float,
) -> list[Candle]:
    """
    Build one full trading day: lookback + ORB window + a day that
    stays inside the Opening Range the whole session, so no
    breakout ever occurs and no trade should be taken.
    """

    candles = _lookback_candles(day_open, start_price)

    orb_candles = _orb_window_candles(day_open, candles[-1].close)

    candles += orb_candles

    price = orb_candles[-1].close

    for i in range(15, 90):

        open_price = price
        high = price + 1
        low = price - 1
        close = price + 0.2

        candles.append(
            Candle(
                timestamp=day_open + timedelta(minutes=i),
                open=open_price,
                high=high,
                low=low,
                close=close,
                volume=1500,
            )
        )

        price = close

    return candles


def _to_historical_candles(candles: list[Candle]) -> HistoricalCandles:
    """Wrap a list of candles as a HistoricalCandles instance."""

    return HistoricalCandles(
        instrument_key="NSE_INDEX|Nifty 50",
        interval="5minute",
        candles=tuple(candles),
    )


# ---------------------------------------------------------------------
# run()
# ---------------------------------------------------------------------

class TestRun:
    """Unit tests for BacktestSessionRunner.run()."""

    def test_produces_a_trade_on_a_clear_breakout_day(
        self,
        runner: BacktestSessionRunner,
        vix_snapshot: VIXSnapshot,
        option_chain_snapshot: OptionChainSnapshot,
    ) -> None:
        """A clean breakout day should produce exactly one trade."""

        day_open = datetime(2026, 7, 20, 9, 15)

        candles = _breakout_day_candles(day_open, 19980.0)

        historical_candles = _to_historical_candles(candles)

        results = runner.run(
            historical_candles=historical_candles,
            vix_snapshot=vix_snapshot,
            option_chain_snapshot=option_chain_snapshot,
            initial_capital=100000.0,
            risk_percent=2.0,
        )

        assert len(results) == 1

        trade = results[0].trade

        assert trade.pnl > 0

    def test_no_trade_when_price_stays_inside_the_opening_range(
        self,
        runner: BacktestSessionRunner,
        vix_snapshot: VIXSnapshot,
        option_chain_snapshot: OptionChainSnapshot,
    ) -> None:
        """A day with no breakout should produce zero trades."""

        day_open = datetime(2026, 7, 20, 9, 15)

        candles = _flat_day_candles(day_open, 19980.0)

        historical_candles = _to_historical_candles(candles)

        results = runner.run(
            historical_candles=historical_candles,
            vix_snapshot=vix_snapshot,
            option_chain_snapshot=option_chain_snapshot,
            initial_capital=100000.0,
            risk_percent=2.0,
        )

        assert results == []

    def test_only_one_trade_taken_per_day(
        self,
        runner: BacktestSessionRunner,
        vix_snapshot: VIXSnapshot,
        option_chain_snapshot: OptionChainSnapshot,
    ) -> None:
        """
        Across two separate trading days, exactly one trade per day
        should be taken - not more, even though each day's breakout
        candle would otherwise be re-evaluated.
        """

        day1_open = datetime(2026, 7, 20, 9, 15)

        day2_open = datetime(2026, 7, 21, 9, 15)

        candles = (
            _breakout_day_candles(day1_open, 19980.0)
            + _breakout_day_candles(day2_open, 19980.0)
        )

        historical_candles = _to_historical_candles(candles)

        results = runner.run(
            historical_candles=historical_candles,
            vix_snapshot=vix_snapshot,
            option_chain_snapshot=option_chain_snapshot,
            initial_capital=100000.0,
            risk_percent=2.0,
        )

        assert len(results) == 2

        traded_dates = {
            result.trade.entry_time.date()
            for result in results
        }

        assert traded_dates == {day1_open.date(), day2_open.date()}

    def test_daily_loss_resets_between_days(
        self,
        runner: BacktestSessionRunner,
        vix_snapshot: VIXSnapshot,
        option_chain_snapshot: OptionChainSnapshot,
    ) -> None:
        """
        A loss on day 1 should not block day 2's trade - the daily
        loss counter must reset when the calendar day changes.
        """

        day1_open = datetime(2026, 7, 20, 9, 15)

        day2_open = datetime(2026, 7, 21, 9, 15)

        # Day 1 loses (stop loss hit). Day 2 is a clean breakout.
        candles = (
            _crash_day_candles(day1_open, 19980.0)
            + _breakout_day_candles(day2_open, 19980.0)
        )

        historical_candles = _to_historical_candles(candles)

        results = runner.run(
            historical_candles=historical_candles,
            vix_snapshot=vix_snapshot,
            option_chain_snapshot=option_chain_snapshot,
            initial_capital=100000.0,
            risk_percent=2.0,
        )

        assert len(results) == 2

        day1_trade = results[0].trade

        day2_trade = results[1].trade

        assert day1_trade.exit_reason == ExitReason.STOP_LOSS

        assert day1_trade.pnl < 0

        # If daily loss had NOT been reset, day 2's trade would have
        # been blocked by the Risk Engine and never appear here.
        assert day2_trade.pnl > 0

    def test_capital_updates_after_a_trade(
        self,
        runner: BacktestSessionRunner,
        vix_snapshot: VIXSnapshot,
        option_chain_snapshot: OptionChainSnapshot,
    ) -> None:
        """
        A winning trade should size the next day's trade off updated
        (increased) capital - proof that available_capital carries
        forward between days rather than resetting.
        """

        day1_open = datetime(2026, 7, 20, 9, 15)

        day2_open = datetime(2026, 7, 21, 9, 15)

        candles = (
            _breakout_day_candles(day1_open, 19980.0)
            + _breakout_day_candles(day2_open, 19980.0)
        )

        historical_candles = _to_historical_candles(candles)

        results = runner.run(
            historical_candles=historical_candles,
            vix_snapshot=vix_snapshot,
            option_chain_snapshot=option_chain_snapshot,
            initial_capital=100000.0,
            risk_percent=2.0,
        )

        day1_trade = results[0].trade

        day2_trade = results[1].trade

        assert day1_trade.pnl > 0

        # Day 2's allowed risk is 2% of capital AFTER day 1's profit
        # was added. Position size = floor(allowed_risk / risk_per_unit),
        # using the actual entry/stop distance for day 2's trade - this
        # directly proves capital carried forward, independent of
        # whatever stop distance day 2 happens to have.
        capital_after_day1 = 100000.0 + day1_trade.pnl

        expected_allowed_risk_day2 = capital_after_day1 * 2.0 / 100.0

        risk_per_unit_day2 = abs(
            day2_trade.entry_price - day2_trade.initial_stop_loss
        )

        expected_quantity_day2 = int(
            expected_allowed_risk_day2 // risk_per_unit_day2
        )

        assert day2_trade.quantity == expected_quantity_day2