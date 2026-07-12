"""
ORB Utilities

Responsibility
--------------
Utility functions for ORB calculation.

Not Responsible
---------------
- ORB state detection
- Strategy decisions
"""

from datetime import time


class ORBUtils:
    """
    Utility methods for ORB calculation.
    """

    ORB_START = time(9, 15)
    ORB_END = time(9, 30)

    @staticmethod
    def latest_trading_date(candles):
        """
        Return the latest trading date present
        in the candle collection.
        """

        if not candles:
            return None

        return max(
            candle.timestamp.date()
            for candle in candles
        )

    @classmethod
    def orb_candles(
        cls,
        candles,
    ):
        """
        Return only today's ORB candles.
        """

        latest_date = cls.latest_trading_date(
            candles
        )

        if latest_date is None:
            return tuple()

        orb = [

            candle

            for candle in candles

            if (
                candle.timestamp.date() == latest_date
                and
                cls.ORB_START
                <= candle.timestamp.time()
                < cls.ORB_END
            )

        ]

        return tuple(orb)

    @staticmethod
    def orb_high(
        candles,
    ):

        if not candles:
            return 0.0

        return max(
            candle.high
            for candle in candles
        )

    @staticmethod
    def orb_low(
        candles,
    ):

        if not candles:
            return 0.0

        return min(
            candle.low
            for candle in candles
        )