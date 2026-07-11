from dataclasses import dataclass


@dataclass(frozen=True)
class IndicatorSnapshot:
    """
    Immutable snapshot of all calculated indicators.

    Responsibility:
        Store raw indicator values.

    Not Responsible:
        - Evidence generation
        - Decision making
        - Trading logic
    """

    ema20: float

    ema50: float

    rsi: float

    atr: float

    macd: float

    macd_signal: float

    macd_histogram: float

    adx: float

    plus_di: float

    minus_di: float

    vwap: float

    current_volume: float

    average_volume: float

    rvol: float