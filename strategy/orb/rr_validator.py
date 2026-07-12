"""
Risk Reward Validator

Responsibility
--------------
Validate whether the calculated trade satisfies the
minimum Risk:Reward requirement.

Not Responsible
---------------
- Entry calculation
- Stop-loss calculation
- Target calculation
- Trade planning
"""


class RRValidator:
    """
    Validates Risk:Reward.

    Phase 7 (v1)

    Minimum RR = 1:2
    """

    MIN_RISK_REWARD = 2.0

    def validate(
        self,
        entry_price: float,
        stop_loss: float,
        target_1: float,
    ) -> tuple[bool, tuple[str, ...]]:
        """
        Validate Risk:Reward.

        Returns
        -------
        tuple
            (
                is_valid,
                reasons,
            )
        """

        reasons = []

        risk = abs(entry_price - stop_loss)

        reward = abs(target_1 - entry_price)

        # --------------------------------------------------
        # Risk Validation
        # --------------------------------------------------

        if risk <= 0:

            reasons.append(
                "Risk must be greater than zero."
            )

            return (

                False,

                tuple(reasons),

            )

        rr = reward / risk

        # --------------------------------------------------
        # RR Validation
        # --------------------------------------------------

        if rr < self.MIN_RISK_REWARD:

            reasons.append(

                f"Risk:Reward {rr:.2f} is below "

                f"{self.MIN_RISK_REWARD:.1f}."

            )

        # --------------------------------------------------
        # Result
        # --------------------------------------------------

        return (

            len(reasons) == 0,

            tuple(reasons),

        )