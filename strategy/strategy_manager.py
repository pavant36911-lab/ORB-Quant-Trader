"""
Strategy Manager

Responsibility
--------------
Convert a DecisionSnapshot into a TradePlan using the
selected trading strategy.

Not Responsible
---------------
- Market analysis
- Indicator calculation
- Evidence generation
- Risk management
- Order execution
"""

from decision.decision import DecisionDirection

from strategy.strategy_input import StrategyInput
from strategy.trade_plan import TradePlan
from strategy.strategy import (
    StrategyType,
    TradePlanStatus,
)

from strategy.orb.orb_strategy import ORBStrategy


class StrategyManager:
    """
    Strategy Engine Orchestrator.

    Current Strategies
    ------------------
    - ORB Strategy

    Future
    ------
    - VWAP Reversal
    - CPR Breakout
    - Mean Reversion
    """

    def __init__(self):

        self._orb_strategy = ORBStrategy()

    def create_trade_plan(
        self,
        strategy_input: StrategyInput,
    ) -> TradePlan:
        """
        Create a TradePlan from StrategyInput.
        """

        decision_snapshot = strategy_input.decision_snapshot

        # ======================================================
        # Decision Engine rejected trading
        # ======================================================

        if decision_snapshot.direction == DecisionDirection.NO_TRADE:

            return TradePlan(

                strategy=StrategyType.ORB,

                direction=decision_snapshot.direction,

                status=TradePlanStatus.INVALID,

                entry_price=0.0,

                stop_loss=0.0,

                target_1=0.0,

                target_2=0.0,

                risk_reward=0.0,

                valid=False,

                reasons=("Decision Engine returned NO_TRADE.",),

            )

        # ======================================================
        # Delegate to ORB Strategy
        # ======================================================

        return self._orb_strategy.create_trade_plan(
            strategy_input
        )