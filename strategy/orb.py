"""
ORB Strategy

Responsibility
--------------
Generate a TradePlan using the frozen ORB Strategy v1.0.

Pipeline
--------
1. Validate ORB
2. Calculate Entry
3. Calculate Stop Loss
4. Calculate Targets
5. Validate Risk:Reward
6. Build TradePlan
"""

from strategy.strategy_input import StrategyInput
from strategy.trade_plan import TradePlan
from strategy.strategy import (
    StrategyType,
    TradePlanStatus,
)

from strategy.orb.orb_validator import ORBValidator
from strategy.orb.entry_calculator import EntryCalculator
from strategy.orb.stoploss_calculator import StopLossCalculator
from strategy.orb.target_calculator import TargetCalculator
from strategy.orb.rr_validator import RRValidator


class ORBStrategy:
    """
    ORB Strategy implementation.
    """

    def __init__(self):

        self._validator = ORBValidator()
        self._entry = EntryCalculator()
        self._stop_loss = StopLossCalculator()
        self._target = TargetCalculator()
        self._rr_validator = RRValidator()

    def create_trade_plan(
        self,
        strategy_input: StrategyInput,
    ) -> TradePlan:

        decision_snapshot = strategy_input.decision_snapshot
        market_context_snapshot = strategy_input.market_context_snapshot
        collected_data = strategy_input.collected_data

        # ======================================================
        # Validate ORB
        # ======================================================

        valid, reasons = self._validator.validate(
            market_context_snapshot
        )

        if not valid:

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

                reasons=reasons,

            )

        # ======================================================
        # Entry
        # ======================================================

        entry_price = self._entry.calculate(

            decision_snapshot,

            market_context_snapshot,

            collected_data,

        )

        # ======================================================
        # Stop Loss
        # ======================================================

        stop_loss = self._stop_loss.calculate(

            decision_snapshot,

            market_context_snapshot,

        )

        # ======================================================
        # Targets
        # ======================================================

        target_1, target_2 = self._target.calculate(

            entry_price,

            stop_loss,

            decision_snapshot,

        )

        # ======================================================
        # Risk Reward
        # ======================================================

        valid_rr, rr_reasons = self._rr_validator.validate(

            entry_price,

            stop_loss,

            target_1,

        )

        if not valid_rr:

            return TradePlan(

                strategy=StrategyType.ORB,

                direction=decision_snapshot.direction,

                status=TradePlanStatus.INVALID,

                entry_price=entry_price,

                stop_loss=stop_loss,

                target_1=target_1,

                target_2=target_2,

                risk_reward=0.0,

                valid=False,

                reasons=rr_reasons,

            )

        # ======================================================
        # Calculate Risk Reward
        # ======================================================

        risk = abs(entry_price - stop_loss)
        reward = abs(target_1 - entry_price)

        rr = reward / risk

        # ======================================================
        # Success
        # ======================================================

        return TradePlan(

            strategy=StrategyType.ORB,

            direction=decision_snapshot.direction,

            status=TradePlanStatus.VALID,

            entry_price=round(entry_price, 2),

            stop_loss=round(stop_loss, 2),

            target_1=round(target_1, 2),

            target_2=round(target_2, 2),

            risk_reward=round(rr, 2),

            valid=True,

            reasons=("ORB Trade Plan Generated",),

        )