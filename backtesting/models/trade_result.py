"""
Trade Result

Represents the outcome of a simulated trade.
"""

from dataclasses import dataclass

from backtesting.models.backtest_trade import BacktestTrade


@dataclass(frozen=True)
class TradeResult:
    trade: BacktestTrade