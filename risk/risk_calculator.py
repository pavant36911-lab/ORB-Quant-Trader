"""
Risk Calculator

Responsibility
--------------
Calculate the maximum monetary risk allowed
for a trade.

Not Responsible
---------------
- Capital allocation
- Position sizing
- Trade validation
"""

from risk.risk_input import RiskInput


class RiskCalculator:
    """
    Calculates the maximum monetary risk.

    Phase 8 (v1)

    Formula
    -------
    Allowed Risk = Available Capital × Risk %

    Example
    -------
    Capital = ₹100,000
    Risk % = 1%

    Allowed Risk = ₹1,000
    """

    def calculate(
        self,
        risk_input: RiskInput,
    ) -> float:
        """
        Calculate allowed monetary risk.
        """

        return (

            risk_input.available_capital

            * risk_input.risk_percent

            / 100.0

        )