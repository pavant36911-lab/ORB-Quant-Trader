from datetime import datetime

from market.historical import get_historical_data
from market.historical_candles import (
    Candle,
    HistoricalCandles,
)


class HistoricalCollector:
    """
    Responsibility:
        Collect historical candles and convert them
        into immutable HistoricalCandles.

    Not Responsible:
        - Indicator calculations
        - Validation
        - Decision making
    """

    def collect(
        self,
        instrument_key: str,
        from_date: str,
        to_date: str,
        unit: str = "minutes",
        interval: str = "1",
    ) -> HistoricalCandles:
        """
        Collect historical OHLCV candles.
        """

        response = get_historical_data(
            instrument_key=instrument_key,
            from_date=from_date,
            to_date=to_date,
            unit=unit,
            interval=interval,
        )

        candles = []

        for candle in response.data.candles:

            candles.append(
                Candle(
                    timestamp=datetime.fromisoformat(candle[0]),
                    open=float(candle[1]),
                    high=float(candle[2]),
                    low=float(candle[3]),
                    close=float(candle[4]),
                    volume=int(candle[5]),
                )
            )

        return HistoricalCandles(
            instrument_key=instrument_key,
            interval=f"{interval}{unit}",
            candles=tuple(candles),
        )