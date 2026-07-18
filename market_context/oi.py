"""
OI Context

Responsibility
--------------
Calculate the overall Open Interest (OI) Bias
from the complete option chain.

Formula
-------
OI Bias % =
(
    Total Put OI - Total Call OI
)
/
(
    Total Put OI + Total Call OI
)
× 100

Returns
-------
Positive : Put OI dominance (Bullish)
Negative : Call OI dominance (Bearish)
Zero     : Neutral

Not Responsible
---------------
- OI scoring
- Long Build-up
- Short Build-up
- Max Pain
- Strategy decisions
"""


from market.option_chain_snapshot import (
    OptionChainSnapshot,
)


class OIContext:
    """
    Calculates overall Open Interest Bias.
    """

    @staticmethod
    def calculate(
        option_chain: OptionChainSnapshot,
    ) -> float:

        total_put_oi = 0
        total_call_oi = 0

        for strike in option_chain.strikes:

            total_call_oi += strike.call.oi
            total_put_oi += strike.put.oi

        total_oi = (
            total_put_oi
            + total_call_oi
        )

        if total_oi == 0:

            return 0.0

        oi_bias = (
            (
                total_put_oi
                - total_call_oi
            )
            / total_oi
        ) * 100

        return round(
            oi_bias,
            2,
        )