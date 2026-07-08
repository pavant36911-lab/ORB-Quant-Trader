from dataclasses import dataclass
from datetime import datetime
from enum import Enum, auto
from typing import Any


class DataQuality(Enum):
    """
    Overall quality of the market snapshot.
    """

    COMPLETE = auto()
    PARTIAL = auto()
    STALE = auto()
    INVALID = auto()


@dataclass(frozen=True)
class MarketSnapshot:
    """
    Immutable snapshot of the market at a specific point in time.

    Responsibility:
        Store validated market data.

    This class DOES NOT:
        - Calculate indicators
        - Generate evidence
        - Build contexts
        - Make trading decisions
    """

    timestamp: datetime

    # Core Market Data
    live_price: Any
    historical_candles: Any
    option_chain: Any
    open_interest: Any
    volume: Any

    # Market Metrics
    pcr: Any
    india_vix: Any

    # Market Bias Inputs
    global_markets: Any
    institutional_data: Any
    macro_events: Any

    # Metadata
    data_quality: DataQuality