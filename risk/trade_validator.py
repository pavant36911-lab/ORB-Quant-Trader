"""
Trade Validator

Responsibility
--------------
Perform final validation before approving a trade.

Not Responsible
---------------
- Capital allocation
- Position sizing
- Risk calculation
"""

from risk.risk_input import RiskInput


class TradeValidator:
    """
    Final trade validation.

    Phase 8 (v1)

    Current Rules
    -------------
    • Quantity must be greater than zero.
    • Entry price must be valid.
    • Stop loss must be valid.
    • Risk Reward must be at least 2.
    """

    MIN_RISK_REWARD = 2.0

    def validate(
        self,
        risk_input: RiskInput,
        quantity: int,
    ) -> tuple[bool, tuple[str, ...]]:
        """
        Validate trade before execution.
        """

        reasons = []

        trade_plan = risk_input.trade_plan

        # ======================================================
        # Quantity
        # ======================================================

        if quantity <= 0:

            reasons.append(
                "Quantity must be greater than zero."
            )

        # ======================================================
        # Entry Price
        # ======================================================

        if trade_plan.entry_price <= 0:

            reasons.append(
                "Invalid entry price."
            )

        # ======================================================
        # Stop Loss
        # ======================================================

        if trade_plan.stop_loss <= 0:

            reasons.append(
                "Invalid stop loss."
            )

        # ======================================================
        # Risk Reward
        # ======================================================

        if trade_plan.risk_reward < self.MIN_RISK_REWARD:

            reasons.append(
                f"Risk Reward must be at least {self.MIN_RISK_REWARD:.1f}."
            )

        # ======================================================
        # Result
        # ======================================================

        return (

            len(reasons) == 0,

            tuple(reasons),

        )