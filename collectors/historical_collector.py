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
        into QDE HistoricalCandles.

    Not Responsible:
        - Indicator calculations
        - Validation
        - Snapshot creation
    """

    def get_historical_candles(
        self,
        instrument_key: str,
        from_date: str,
        to_date: str,
        unit: str = "minutes",
        interval: str = "1",
    ) -> HistoricalCandles:

        response = get_historical_data(
            instrument_key=instrument_key,
            from_date=from_date,
            to_date=to_date,
            unit=unit,
            interval=interval,
        )

        candles = []

        for c in response.data.candles:

            candles.append(
                Candle(
                    timestamp=datetime.fromisoformat(c[0]),
                    open=float(c[1]),
                    high=float(c[2]),
                    low=float(c[3]),
                    close=float(c[4]),
                    volume=int(c[5]),
                )
            )

        return HistoricalCandles(
            instrument_key=instrument_key,
            interval=f"{interval}{unit}",
            candles=tuple(candles),
        )