"""
Entry Calculator

Responsibility
--------------
Calculate the trade entry price for the selected strategy.

Not Responsible
---------------
- ORB validation
- Stop-loss calculation
- Target calculation
- Risk validation
"""


from decision.decision import DecisionDirection
from market_context.market_context_snapshot import ORBState


class EntryCalculator:
    """
    Calculates the strategy entry price.
    """

    def calculate(
        self,
        decision_snapshot,
        market_context_snapshot,
        collected_data,
    ) -> float:
        """
        Calculate entry price.

        Returns
        -------
        float
            Entry price.
        """

        current_price = collected_data.price_quote.last_price

        # --------------------------------------------------
        # BUY CALL
        # --------------------------------------------------

        if decision_snapshot.direction == DecisionDirection.BUY_CALL:

            if market_context_snapshot.orb_state != ORBState.BREAKOUT:

                raise ValueError(
                    "BUY_CALL requires ORB BREAKOUT."
                )

            return current_price

        # --------------------------------------------------
        # BUY PUT
        # --------------------------------------------------

        if decision_snapshot.direction == DecisionDirection.BUY_PUT:

            if market_context_snapshot.orb_state != ORBState.BREAKDOWN:

                raise ValueError(
                    "BUY_PUT requires ORB BREAKDOWN."
                )

            return current_price

        # --------------------------------------------------
        # NO TRADE
        # --------------------------------------------------

        raise ValueError(
            "Entry cannot be calculated for NO_TRADE."
        )