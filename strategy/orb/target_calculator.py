"""
Target Calculator

Responsibility
--------------
Calculate trade targets for the ORB Strategy.

Not Responsible
---------------
- Entry calculation
- Stop-loss calculation
- Risk validation
- Strategy validation
"""


class TargetCalculator:
    """
    Calculates strategy targets.

    Phase 7 (v1)
    ------------

    Target 1 = 1:2 Risk Reward

    Target 2 = Reserved for future implementation
               (OI Wall / Pivot / Support & Resistance)
    """

    MIN_RISK_REWARD = 2.0

    def calculate(
        self,
        entry_price: float,
        stop_loss: float,
        decision_snapshot,
    ) -> tuple[float, float]:
        """
        Calculate Target 1 and Target 2.

        Returns
        -------
        tuple
            (target_1, target_2)
        """

        risk = abs(entry_price - stop_loss)

        # --------------------------------------------------
        # BUY CALL
        # --------------------------------------------------

        if decision_snapshot.direction.name == "BUY_CALL":

            target_1 = entry_price + (
                risk * self.MIN_RISK_REWARD
            )

            # Phase 7 Placeholder
            target_2 = target_1

            return (

                round(target_1, 2),

                round(target_2, 2),

            )

        # --------------------------------------------------
        # BUY PUT
        # --------------------------------------------------

        if decision_snapshot.direction.name == "BUY_PUT":

            target_1 = entry_price - (
                risk * self.MIN_RISK_REWARD
            )

            # Phase 7 Placeholder
            target_2 = target_1

            return (

                round(target_1, 2),

                round(target_2, 2),

            )

        raise ValueError(
            "Target cannot be calculated for NO_TRADE."
        )