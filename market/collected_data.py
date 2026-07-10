from dataclasses import dataclass

from market.price_quote import PriceQuote
from market.historical_candles import HistoricalCandles


@dataclass(frozen=True)
class CollectedData:
    """
    Immutable container holding all market data collected
    during one collection cycle.

    Responsibility:
        Store collected market data.

    Not Responsible:
        - Collecting data
        - Validation
        - Snapshot creation
        - Decision making
    """

    price: PriceQuote

    historical: HistoricalCandles