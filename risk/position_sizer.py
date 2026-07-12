"""
Position Sizer

Responsibility
--------------
Calculate trade quantity based on the
allowed monetary risk.

Not Responsible
---------------
- Capital allocation
- Risk calculation
- Trade validation
"""

from risk.risk_input import RiskInput


class PositionSizer:
    """
    Position sizing for Phase 8 (v1).

    Rule
    ----
    Quantity = Allowed Risk / Risk Per Unit

    where

    Risk Per Unit = |Entry - Stop Loss|

    Example
    -------
    Entry       = 250
    Stop Loss   = 245
    Risk/Share  = 5

    Allowed Risk = 1000

    Quantity = 1000 / 5 = 200
    """

    def calculate(
        self,
        risk_input: RiskInput,
        allowed_risk: float,
    ) -> int:
        """
        Calculate trade quantity.
        """

        trade_plan = risk_input.trade_plan

        risk_per_unit = abs(

            trade_plan.entry_price
            - trade_plan.stop_loss

        )

        if risk_per_unit <= 0:

            return 0

        quantity = int(

            allowed_risk // risk_per_unit

        )

        return max(quantity, 0)