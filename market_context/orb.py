"""
ORB Context

Responsibility
--------------
Calculate ORB market facts.

Not Responsible
---------------
- Strategy decisions
- Risk management
- Order execution
"""

from dataclasses import dataclass

from market_context.market_context_snapshot import (
    ORBState,
)

from market_context.orb_utils import ORBUtils


@dataclass(frozen=True)
class ORBContext:
    """
    Immutable ORB market facts.
    """

    state: ORBState

    high: float

    low: float

    @classmethod
    def from_market(
        cls,
        collected_data,
    ):

        candles = (
            collected_data
            .historical_candles
            .candles
        )

        orb_candles = ORBUtils.orb_candles(
            candles
        )

        # --------------------------------------------------
        # ORB not formed
        # --------------------------------------------------

        if len(orb_candles) < 15:

            return cls(

                state=ORBState.NOT_FORMED,

                high=0.0,

                low=0.0,

            )

        orb_high = ORBUtils.orb_high(
            orb_candles
        )

        orb_low = ORBUtils.orb_low(
            orb_candles
        )

        current_price = (
            collected_data
            .price_quote
            .last_price
        )

        # --------------------------------------------------
        # State
        # --------------------------------------------------

        if current_price > orb_high:

            state = ORBState.BREAKOUT

        elif current_price < orb_low:

            state = ORBState.BREAKDOWN

        else:

            state = ORBState.FORMED

        return cls(

            state=state,

            high=orb_high,

            low=orb_low,

        )