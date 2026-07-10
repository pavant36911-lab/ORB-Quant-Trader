from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class GlobalMarketIndex:
    """
    Represents one global market index.
    """

    name: str

    last_price: float

    net_change: float

    percent_change: float


@dataclass(frozen=True)
class GlobalMarketSnapshot:
    """
    Immutable snapshot of global markets.

    Responsibility:
        Represent raw global market data collected
        during one collection cycle.

    Not Responsible:
        - Market analysis
        - Correlation analysis
        - Decision making
    """

    timestamp: datetime

    indices: tuple[GlobalMarketIndex, ...]