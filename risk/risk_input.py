"""
Risk Input

Responsibility
--------------
Immutable input to the Risk Engine.

This object groups everything required to evaluate
whether a trade can be executed safely.
"""

from dataclasses import dataclass

from strategy.trade_plan import TradePlan


@dataclass(frozen=True)
class RiskInput:
    """
    Immutable input for the Risk Engine.
    """

    # ==========================================================
    # Strategy Output
    # ==========================================================

    trade_plan: TradePlan

    # ==========================================================
    # Trading Capital
    # ==========================================================

    available_capital: float

    # ==========================================================
    # Risk Configuration
    # ==========================================================

    risk_percent: float

    # ==========================================================
    # Current Portfolio
    # ==========================================================

    current_exposure: float

    daily_loss: float