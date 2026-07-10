from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class VIXSnapshot:
    """
    Immutable snapshot of India VIX.

    Responsibility:
        Represent the market volatility
        at one point in time.

    Not Responsible:
        - Fetching data
        - Validation
        - Decision making
    """

    timestamp: datetime

    instrument_key: str

    value: float

    open: float

    high: float

    low: float

    close: float

    net_change: float