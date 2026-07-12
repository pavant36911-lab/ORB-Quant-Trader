"""
Stop Loss Calculator

Responsibility
--------------
Calculate the initial stop loss for an ORB trade.

Not Responsible
---------------
- Entry calculation
- Target calculation
- Risk validation
- Strategy validation
"""

from decision.decision import DecisionDirection


class StopLossCalculator:
    """
    Calculates the initial stop loss based on the
    frozen ORB Strategy v1.0.
    """

    def calculate(
        self,
        decision_snapshot,
        market_context_snapshot,
    ) -> float:
        """
        Calculate stop loss.

        BUY CALL
            Stop Loss = ORB Low

        BUY PUT
            Stop Loss = ORB High

        Returns
        -------
        float
            Stop loss price.
        """

        # --------------------------------------------------
        # BUY CALL
        # --------------------------------------------------

        if decision_snapshot.direction == DecisionDirection.BUY_CALL:

            return market_context_snapshot.orb_low

        # --------------------------------------------------
        # BUY PUT
        # --------------------------------------------------

        if decision_snapshot.direction == DecisionDirection.BUY_PUT:

            return market_context_snapshot.orb_high

        # --------------------------------------------------
        # NO TRADE
        # --------------------------------------------------

        raise ValueError(
            "Stop Loss cannot be calculated for NO_TRADE."
        )