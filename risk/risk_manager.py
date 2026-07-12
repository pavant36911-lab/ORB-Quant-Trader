"""
Risk Manager

Responsibility
--------------
Evaluate a TradePlan and produce a RiskPlan.

Pipeline
--------
TradePlan
    ↓
Capital Allocator
    ↓
Risk Calculator
    ↓
Position Sizer
    ↓
Exposure Validator
    ↓
Daily Loss Validator
    ↓
Trade Validator
    ↓
RiskPlan
"""

from risk.risk import (
    RiskStatus,
    TradePermission,
)

from risk.risk_input import RiskInput
from risk.risk_plan import RiskPlan

from risk.capital_allocator import CapitalAllocator
from risk.position_sizer import PositionSizer
from risk.risk_calculator import RiskCalculator
from risk.exposure_validator import ExposureValidator
from risk.daily_loss_validator import DailyLossValidator
from risk.trade_validator import TradeValidator


class RiskManager:
    """
    Risk Engine Orchestrator.
    """

    def __init__(self):

        self._capital_allocator = CapitalAllocator()

        self._risk_calculator = RiskCalculator()

        self._position_sizer = PositionSizer()

        self._exposure_validator = ExposureValidator()

        self._daily_loss_validator = DailyLossValidator()

        self._trade_validator = TradeValidator()

    def evaluate(
        self,
        risk_input: RiskInput,
    ) -> RiskPlan:

        trade_plan = risk_input.trade_plan

        # ======================================================
        # Strategy rejected trade
        # ======================================================

        if not trade_plan.valid:

            return RiskPlan(

                strategy=trade_plan.strategy,

                direction=trade_plan.direction,

                status=RiskStatus.INVALID,

                permission=TradePermission.BLOCK,

                valid=False,

                quantity=0,

                capital_required=0.0,

                risk_amount=0.0,

                entry_price=trade_plan.entry_price,

                stop_loss=trade_plan.stop_loss,

                target_1=trade_plan.target_1,

                target_2=trade_plan.target_2,

                risk_reward=trade_plan.risk_reward,

                reasons=("Strategy Engine rejected trade.",),

            )

        # ======================================================
        # Capital Allocation
        # ======================================================

        allocated_capital = self._capital_allocator.allocate(
            risk_input
        )

        # ======================================================
        # Allowed Monetary Risk
        # ======================================================

        allowed_risk = self._risk_calculator.calculate(
            risk_input
        )

        # ======================================================
        # Position Size
        # ======================================================

        quantity = self._position_sizer.calculate(

            risk_input,

            allowed_risk,

        )

        # ======================================================
        # Exposure Validation
        # ======================================================

        valid, reasons = self._exposure_validator.validate(

            risk_input,

            allocated_capital,

        )

        # ======================================================
        # Daily Loss Validation
        # ======================================================

        if valid:

            valid, reasons = self._daily_loss_validator.validate(

                risk_input,

            )

        # ======================================================
        # Trade Validation
        # ======================================================

        if valid:

            valid, reasons = self._trade_validator.validate(

                risk_input,

                quantity,

            )

        # ======================================================
        # Build RiskPlan
        # ======================================================

        return RiskPlan(

            strategy=trade_plan.strategy,

            direction=trade_plan.direction,

            status=(
                RiskStatus.READY
                if valid
                else RiskStatus.INVALID
            ),

            permission=(
                TradePermission.ALLOW
                if valid
                else TradePermission.BLOCK
            ),

            valid=valid,

            quantity=quantity if valid else 0,

            capital_required=(
                allocated_capital if valid else 0.0
            ),

            risk_amount=(
                allowed_risk if valid else 0.0
            ),

            entry_price=trade_plan.entry_price,

            stop_loss=trade_plan.stop_loss,

            target_1=trade_plan.target_1,

            target_2=trade_plan.target_2,

            risk_reward=trade_plan.risk_reward,

            reasons=(
                ("Risk Approved",)
                if valid
                else reasons
            ),

        )