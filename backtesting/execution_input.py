"""
Execution Input

Input required by ExecutionSimulator.
"""

from dataclasses import dataclass

from market.historical_candles import HistoricalCandles
from risk.risk_plan import RiskPlan


@dataclass(frozen=True)
class ExecutionInput:
    """
    Input required to simulate a trade.
    """

    historical_candles: HistoricalCandles

    entry_candle_index: int

    risk_plan: RiskPlan