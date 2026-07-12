"""
Daily Loss Validator

Responsibility
--------------
Ensure the trader has not exceeded the
maximum daily loss limit.

Not Responsible
---------------
- Position sizing
- Capital allocation
- Exposure validation
"""

from risk.risk_input import RiskInput


class DailyLossValidator:
    """
    Daily loss validation.

    Phase 8 (v1)

    Rule
    ----
    Daily Loss must not exceed the
    allowed monetary risk.

    Future
    ------
    - Daily drawdown
    - Weekly loss
    - Monthly loss
    """

    def validate(
        self,
        risk_input: RiskInput,
    ) -> tuple[bool, tuple[str, ...]]:
        """
        Validate daily loss.
        """

        reasons = []

        allowed_daily_loss = (

            risk_input.available_capital

            * risk_input.risk_percent

            / 100.0

        )

        if risk_input.daily_loss >= allowed_daily_loss:

            reasons.append(

                "Maximum daily loss reached."

            )

        return (

            len(reasons) == 0,

            tuple(reasons),

        )