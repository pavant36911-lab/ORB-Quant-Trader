from evidence.classifier import EvidenceClassifier
from indicators.atr import calculate_atr

import pandas as pd


# --------------------------------------------------
# Private Helper Functions
# --------------------------------------------------

def calculate_macd(
    candles,
    fast_period=12,
    slow_period=26,
    signal_period=9
):
    """
    Calculate MACD values.

    Args:
        candles       : Parsed candle dictionaries
        fast_period   : Fast EMA period
        slow_period   : Slow EMA period
        signal_period : Signal EMA period

    Returns:
        MACD, Signal and Histogram values.
    """

    df = pd.DataFrame(candles)

    close = df["close"]

    ema_fast = close.ewm(
        span=fast_period,
        adjust=False
    ).mean()

    ema_slow = close.ewm(
        span=slow_period,
        adjust=False
    ).mean()

    macd = ema_fast - ema_slow

    signal = macd.ewm(
        span=signal_period,
        adjust=False
    ).mean()

    histogram = macd - signal

    return (
        round(macd.iloc[-1], 2),
        round(signal.iloc[-1], 2),
        round(histogram.iloc[-1], 2)
    )


# --------------------------------------------------
# Public API
# --------------------------------------------------

def generate_signal(
    candles,
    fast_period=12,
    slow_period=26,
    signal_period=9
):
    """
    Generate MACD Evidence Provider.

    Returns:
        Standard QDE Evidence Provider.
    """

    classifier = EvidenceClassifier()

    macd, signal, histogram = calculate_macd(
        candles,
        fast_period,
        slow_period,
        signal_period
    )

    atr = calculate_atr(candles)

    # --------------------------------------------------
    # Provider-specific normalization
    # --------------------------------------------------

    raw_strength = abs(histogram) / atr

    # --------------------------------------------------
    # Direction
    # --------------------------------------------------

    if macd > signal:
        direction = "Bullish"
    elif macd < signal:
        direction = "Bearish"
    else:
        direction = "Neutral"

    # --------------------------------------------------
    # Strength
    # --------------------------------------------------

    strength = classifier.classify_strength(
        score=raw_strength,
        weak_threshold=0.10,
        moderate_threshold=0.30
    )

    return {
        "name": "MACD",
        "direction": direction,
        "strength": strength,
        "values": {
            "macd": macd,
            "signal": signal,
            "histogram": histogram,
            "raw_strength": round(raw_strength, 4),
            "atr": atr,
            "fast_period": fast_period,
            "slow_period": slow_period,
            "signal_period": signal_period
        }
    }