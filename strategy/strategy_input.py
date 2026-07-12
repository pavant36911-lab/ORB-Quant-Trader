"""
Strategy Input

Responsibility
--------------
Immutable input to the Strategy Engine.

This object groups all information required by
StrategyManager so future engines (Risk,
Execution, Backtesting) pass only one object.
"""

from dataclasses import dataclass

from market.collected_data import CollectedData
from market_context.market_context_snapshot import MarketContextSnapshot
from decision.decision_snapshot import DecisionSnapshot


@dataclass(frozen=True)
class StrategyInput:
    """
    Immutable Strategy Engine input.
    """

    collected_data: CollectedData

    market_context_snapshot: MarketContextSnapshot

    decision_snapshot: DecisionSnapshot