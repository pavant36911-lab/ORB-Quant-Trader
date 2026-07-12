"""
Risk Plan

Responsibility
--------------
Immutable output of the Risk Engine.

A RiskPlan represents the final risk-approved trade
that can be passed to the Execution Engine.
"""

from dataclasses import dataclass

from decision.decision import DecisionDirection

from risk.risk import (
    RiskStatus,
    TradePermission,
)

from strategy.strategy import StrategyType


@dataclass(frozen=True)
class RiskPlan:
    """
    Immutable Risk Engine output.
    """

    # ==========================================================
    # Strategy
    # ==========================================================

    strategy: StrategyType

    direction: DecisionDirection

    # ==========================================================
    # Risk Decision
    # ==========================================================

    status: RiskStatus

    permission: TradePermission

    valid: bool

    # ==========================================================
    # Position
    # ==========================================================

    quantity: int

    capital_required: float

    risk_amount: float

    # ==========================================================
    # Trade Levels
    # ==========================================================

    entry_price: float

    stop_loss: float

    target_1: float

    target_2: float

    risk_reward: float

    # ==========================================================
    # Validation
    # ==========================================================

    reasons: tuple[str, ...]