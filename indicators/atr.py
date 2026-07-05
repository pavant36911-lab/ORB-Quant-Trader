from evidence.classifier import EvidenceClassifier

import pandas as pd


# --------------------------------------------------
# Private Helper Functions
# --------------------------------------------------

def calculate_atr(candles, period=14):
    """
    Calculate Average True Range (ATR).

    Args:
        candles : Parsed candle dictionaries
        period  : ATR period

    Returns:
        Latest ATR value.
    """

    df = pd.DataFrame(candles)

    high = df["high"]
    low = df["low"]
    close = df["close"]

    tr1 = high - low
    tr2 = (high - close.shift(1)).abs()
    tr3 = (low - close.shift(1)).abs()

    true_range = pd.concat(
        [tr1, tr2, tr3],
        axis=1
    ).max(axis=1)

    atr = true_range.rolling(window=period).mean()

    return round(atr.iloc[-1], 2)


# --------------------------------------------------
# Public API
# --------------------------------------------------

def generate_signal(candles, period=14):
    """
    Evidence Provider: ATR

    Purpose:
        Measures current market volatility.

    Question Answered:
        "How volatile is the market?"

    Args:
        candles : Parsed candle dictionaries
        period  : ATR period

    Returns:
        Standard QDE Evidence Provider.
    """

    classifier = EvidenceClassifier()

    atr = calculate_atr(candles, period)

    current_price = candles[-1]["close"]

    atr_percent = (atr / current_price) * 100

    strength = classifier.classify_strength(
        score=atr_percent,
        weak_threshold=0.5,
        moderate_threshold=1.5
    )

    return {
        "name": "ATR",
        "direction": "Neutral",
        "strength": strength,
        "values": {
            "atr": atr,
            "atr_percent": round(atr_percent, 4),
            "current_price": current_price,
            "period": period
        }
    }