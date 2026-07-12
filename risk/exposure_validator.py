"""
Exposure Validator

Responsibility
--------------
Ensure the allocated capital does not exceed the
currently available capital.

Not Responsible
---------------
- Position sizing
- Risk calculation
- Daily loss validation
"""

from risk.risk_input import RiskInput


class ExposureValidator:
    """
    Exposure validation for Phase 8 (v1).
    """

    def validate(
        self,
        risk_input: RiskInput,
        allocated_capital: float,
    ) -> tuple[bool, tuple[str, ...]]:
        """
        Validate portfolio exposure.
        """

        reasons = []

        available = risk_input.available_capital

        current = risk_input.current_exposure

        if current + allocated_capital > available:

            reasons.append(
                "Exposure exceeds available capital."
            )

        return (

            len(reasons) == 0,

            tuple(reasons),

        )