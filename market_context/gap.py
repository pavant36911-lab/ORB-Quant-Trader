"""
Gap Context

Responsibility
--------------
Calculate the overnight opening gap percentage.

Formula
-------
Gap % =
    ((Today's Open - Previous Close)
    / Previous Close) * 100

Not Responsible
---------------
- Gap classification
- Gap scoring
- Fill-risk analysis
- Strategy decisions
"""


class GapContext:
    """
    Calculates overnight market gap.
    """

    @staticmethod
    def calculate(
        previous_close: float,
        open_price: float,
    ) -> float:
        """
        Calculate overnight gap percentage.

        Returns
        -------
        Positive : Gap Up
        Negative : Gap Down
        Zero     : Flat
        """

        if previous_close <= 0:

            return 0.0

        gap_percent = (
            (
                open_price
                - previous_close
            )
            / previous_close
        ) * 100

        return round(
            gap_percent,
            2,
        )