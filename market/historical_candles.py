from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class Candle:
    """
    One OHLCV candle.
    """

    timestamp: datetime

    open: float
    high: float
    low: float
    close: float

    volume: int


@dataclass(frozen=True)
class HistoricalCandles:
    """
    Immutable collection of historical candles.
    """

    instrument_key: str

    interval: str

    candles: tuple[Candle, ...]