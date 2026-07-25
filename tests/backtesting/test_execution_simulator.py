"""
Unit tests for ExecutionSimulator.
"""

from datetime import datetime

import pytest

from backtesting.execution_input import ExecutionInput
from backtesting.execution_simulator import ExecutionSimulator
from backtesting.exit_reason import ExitReason

from decision.decision import DecisionDirection

from market.historical_candles import (
    Candle,
    HistoricalCandles,
)

from risk.risk import (
    RiskStatus,
    TradePermission,
)

from risk.risk_plan import RiskPlan

from strategy.strategy import StrategyType


# ==========================================================
# Helpers
# ==========================================================


def _candle(
    minute: int,
    open_: float,
    high: float,
    low: float,
    close: float,
) -> Candle:
    return Candle(
        timestamp=datetime(2025, 1, 1, 9, minute),
        open=open_,
        high=high,
        low=low,
        close=close,
        volume=100,
    )


def _historical(*candles: Candle) -> HistoricalCandles:
    return HistoricalCandles(
        instrument_key="NIFTY",
        interval="1m",
        candles=tuple(candles),
    )


def _risk_plan(
    direction: DecisionDirection,
    *,
    entry: float = 100.0,
    stop: float = 95.0,
    target1: float = 110.0,
    target2: float = 120.0,
    quantity: int = 50,
) -> RiskPlan:
    return RiskPlan(
        strategy=StrategyType.ORB,
        direction=direction,
        status=RiskStatus.READY,
        permission=TradePermission.ALLOW,
        valid=True,
        quantity=quantity,
        capital_required=5000.0,
        risk_amount=(entry - stop) * quantity,
        entry_price=entry,
        stop_loss=stop,
        target_1=target1,
        target_2=target2,
        risk_reward=2.0,
        reasons=(),
    )


def _execution_input(
    candles: HistoricalCandles,
    risk_plan: RiskPlan,
    *,
    signal_index: int = 0,
) -> ExecutionInput:
    return ExecutionInput(
        historical_candles=candles,
        entry_candle_index=signal_index,
        risk_plan=risk_plan,
    )


@pytest.fixture
def simulator() -> ExecutionSimulator:
    return ExecutionSimulator()


# ==========================================================
# Entry Tests
# ==========================================================


def test_entry_never_triggered_returns_none(
    simulator: ExecutionSimulator,
):
    candles = _historical(
        _candle(15, 90, 92, 89, 91),
        _candle(16, 91, 94, 90, 93),
        _candle(17, 93, 94, 91, 92),
    )

    risk_plan = _risk_plan(
        DecisionDirection.BUY_CALL,
        entry=100,
    )

    execution_input = _execution_input(
        candles,
        risk_plan,
    )

    result = simulator.simulate(execution_input)

    assert result is None


# ==========================================================
# BUY CALL
# ==========================================================


def test_buy_call_hits_target(
    simulator: ExecutionSimulator,
):
    candles = _historical(
        _candle(15, 99, 99, 98, 99),
        _candle(16, 100, 101, 99, 100),
        _candle(17, 101, 111, 100, 110),
    )

    risk_plan = _risk_plan(
        DecisionDirection.BUY_CALL,
        entry=100,
        stop=95,
        target1=110,
        quantity=10,
    )

    execution_input = _execution_input(
        candles,
        risk_plan,
    )

    result = simulator.simulate(execution_input)

    assert result is not None

    trade = result.trade

    assert trade.exit_reason == ExitReason.TARGET_1
    assert trade.exit_price == 110
    assert trade.pnl == 100
    assert trade.holding_candles == 1


def test_buy_call_hits_stop_loss(
    simulator: ExecutionSimulator,
):
    candles = _historical(
        _candle(15, 99, 99, 98, 99),
        _candle(16, 100, 101, 99, 100),
        _candle(17, 100, 101, 94, 95),
    )

    risk_plan = _risk_plan(
        DecisionDirection.BUY_CALL,
        entry=100,
        stop=95,
        target1=110,
        quantity=10,
    )

    execution_input = _execution_input(
        candles,
        risk_plan,
    )

    result = simulator.simulate(execution_input)

    trade = result.trade

    assert trade.exit_reason == ExitReason.STOP_LOSS
    assert trade.exit_price == 95
    assert trade.pnl == -50


def test_buy_call_gap_stop_loss(
    simulator: ExecutionSimulator,
):
    candles = _historical(
        _candle(15, 99, 99, 98, 99),
        _candle(16, 100, 101, 99, 100),
        _candle(17, 93, 96, 92, 94),
    )

    risk_plan = _risk_plan(
        DecisionDirection.BUY_CALL,
        entry=100,
        stop=95,
        target1=110,
        quantity=10,
    )

    execution_input = _execution_input(
        candles,
        risk_plan,
    )

    result = simulator.simulate(execution_input)

    trade = result.trade

    assert trade.exit_reason == ExitReason.STOP_LOSS
    assert trade.exit_price == 93


def test_buy_call_gap_target(
    simulator: ExecutionSimulator,
):
    candles = _historical(
        _candle(15, 99, 99, 98, 99),
        _candle(16, 100, 101, 99, 100),
        _candle(17, 112, 115, 111, 114),
    )

    risk_plan = _risk_plan(
        DecisionDirection.BUY_CALL,
        entry=100,
        stop=95,
        target1=110,
        quantity=10,
    )

    execution_input = _execution_input(
        candles,
        risk_plan,
    )

    result = simulator.simulate(execution_input)

    trade = result.trade

    assert trade.exit_reason == ExitReason.TARGET_1
    assert trade.exit_price == 110

def test_buy_put_hits_target(
    simulator: ExecutionSimulator,
):
    candles = _historical(
        _candle(15, 101, 102, 101, 101),
        _candle(16, 100, 101, 99, 100),
        _candle(17, 99, 100, 89, 90),
    )

    risk_plan = _risk_plan(
        DecisionDirection.BUY_PUT,
        entry=100,
        stop=105,
        target1=90,
        quantity=10,
    )

    execution_input = _execution_input(
        candles,
        risk_plan,
    )

    result = simulator.simulate(execution_input)

    trade = result.trade

    assert trade.exit_reason == ExitReason.TARGET_1
    assert trade.exit_price == 90
    assert trade.pnl == 100


def test_buy_put_hits_stop_loss(
    simulator: ExecutionSimulator,
):
    candles = _historical(
        _candle(15, 101, 102, 101, 101),
        _candle(16, 100, 101, 99, 100),
        _candle(17, 101, 106, 100, 105),
    )

    risk_plan = _risk_plan(
        DecisionDirection.BUY_PUT,
        entry=100,
        stop=105,
        target1=90,
        quantity=10,
    )

    execution_input = _execution_input(
        candles,
        risk_plan,
    )

    result = simulator.simulate(execution_input)

    trade = result.trade

    assert trade.exit_reason == ExitReason.STOP_LOSS
    assert trade.exit_price == 105
    assert trade.pnl == -50


def test_buy_put_gap_stop_loss(
    simulator: ExecutionSimulator,
):
    candles = _historical(
        _candle(15, 101, 102, 101, 101),
        _candle(16, 100, 101, 99, 100),
        _candle(17, 108, 109, 107, 108),
    )

    risk_plan = _risk_plan(
        DecisionDirection.BUY_PUT,
        entry=100,
        stop=105,
        target1=90,
        quantity=10,
    )

    execution_input = _execution_input(
        candles,
        risk_plan,
    )

    result = simulator.simulate(execution_input)

    trade = result.trade

    assert trade.exit_reason == ExitReason.STOP_LOSS
    assert trade.exit_price == 108


def test_buy_put_gap_target(
    simulator: ExecutionSimulator,
):
    candles = _historical(
        _candle(15, 101, 102, 101, 101),
        _candle(16, 100, 101, 99, 100),
        _candle(17, 88, 89, 87, 88),
    )

    risk_plan = _risk_plan(
        DecisionDirection.BUY_PUT,
        entry=100,
        stop=105,
        target1=90,
        quantity=10,
    )

    execution_input = _execution_input(
        candles,
        risk_plan,
    )

    result = simulator.simulate(execution_input)

    trade = result.trade

    assert trade.exit_reason == ExitReason.TARGET_1
    assert trade.exit_price == 90


def test_same_candle_stop_loss_has_priority(
    simulator: ExecutionSimulator,
):
    candles = _historical(
        _candle(15, 99, 99, 98, 99),
        _candle(16, 100, 101, 99, 100),
        _candle(17, 100, 111, 94, 108),
    )

    risk_plan = _risk_plan(
        DecisionDirection.BUY_CALL,
        entry=100,
        stop=95,
        target1=110,
        quantity=10,
    )

    execution_input = _execution_input(
        candles,
        risk_plan,
    )

    result = simulator.simulate(execution_input)

    trade = result.trade

    #
    # Both stop and target traded.
    # Simulator should always prioritise stop loss.
    #

    assert trade.exit_reason == ExitReason.STOP_LOSS
    assert trade.exit_price == 95


def test_end_of_day_exit(
    simulator: ExecutionSimulator,
):
    candles = _historical(
        _candle(15, 99, 99, 98, 99),
        _candle(16, 100, 101, 99, 100),
        _candle(17, 101, 105, 99, 102),
        _candle(18, 102, 106, 100, 103),
        _candle(19, 103, 107, 101, 104),
    )

    risk_plan = _risk_plan(
        DecisionDirection.BUY_CALL,
        entry=100,
        stop=95,
        target1=110,
        quantity=10,
    )

    execution_input = _execution_input(
        candles,
        risk_plan,
    )

    result = simulator.simulate(execution_input)

    trade = result.trade

    assert trade.exit_reason == ExitReason.END_OF_DAY
    assert trade.exit_price == 104
    assert trade.exit_candle_index == 4
    assert trade.pnl == 40