"""
Completed Backtest Trade

Represents a fully executed trade after simulation.
"""

from dataclasses import dataclass
from datetime import date, datetime

from decision.decision import DecisionDirection
from strategy.strategy import StrategyType
from backtesting.exit_reason import ExitReason


@dataclass(frozen=True)
class BacktestTrade:
    trade_date: date

    strategy: StrategyType
    direction: DecisionDirection

    entry_candle_index: int
    entry_time: datetime
    entry_price: float

    initial_stop_loss: float
    initial_target_1: float
    initial_target_2: float

    quantity: int

    exit_candle_index: int
    exit_time: datetime
    exit_price: float
    exit_reason: ExitReason

    pnl: float
    r_multiple: float

    holding_candles: int