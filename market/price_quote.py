from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class PriceQuote:
    """
    Immutable representation of the latest market price.

    Responsibility:
        Store the latest market price information.

    Not Responsible:
        - Fetching data
        - Validation
        - Decision making
        - Indicator calculations
    """

    instrument_key: str

    last_price: float

    timestamp: datetime

    open: float
    high: float
    low: float
    close: float

    net_change: float | None = None

    volume: int | None = None