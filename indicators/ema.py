from evidence.classifier import EvidenceClassifier
import pandas as pd


# --------------------------------------------------
# Private Helper Functions
# --------------------------------------------------

def calculate_ema(candles, period):
    """
    Calculate Exponential Moving Average (EMA).

    Args:
        candles: List of candle dictionaries.
        period: EMA period (e.g. 20, 50)

    Returns:
        Latest EMA value.
    """

    df = pd.DataFrame(candles)

    df["ema"] = df["close"].ewm(
        span=period,
        adjust=False
    ).mean()

    return round(df["ema"].iloc[-1], 2)


# --------------------------------------------------
# Public API
# --------------------------------------------------

def generate_signal(candles):
    """
    Generate EMA Evidence Provider signal.

    Returns:
        Standard QDE Evidence Provider output.
    """

    ema20 = calculate_ema(candles, 20)
    ema50 = calculate_ema(candles, 50)

    difference = abs(ema20 - ema50)

    # Determine Direction
    if ema20 > ema50:
        direction = "Bullish"
    elif ema20 < ema50:
        direction = "Bearish"
    else:
        direction = "Neutral"

    # Classify Strength
    classifier = EvidenceClassifier()

    strength = classifier.classify_strength(
        score=difference,
        weak_threshold=5,
        moderate_threshold=20
    )

    return {
        "name": "EMA",
        "direction": direction,
        "strength": strength,
        "values": {
            "ema20": ema20,
            "ema50": ema50,
            "difference": round(difference, 2)
        }
    }