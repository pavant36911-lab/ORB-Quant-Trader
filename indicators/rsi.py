from evidence.classifier import EvidenceClassifier
import pandas as pd


# --------------------------------------------------
# Private Helper Functions
# --------------------------------------------------

def calculate_rsi(candles, period=14):
    """
    Calculate Relative Strength Index (RSI).

    Args:
        candles : List of parsed candle dictionaries
        period  : RSI period (default = 14)

    Returns:
        Latest RSI value.
    """

    df = pd.DataFrame(candles)

    delta = df["close"].diff()

    gain = delta.where(delta > 0, 0.0)
    loss = -delta.where(delta < 0, 0.0)

    avg_gain = gain.rolling(window=period).mean()
    avg_loss = loss.rolling(window=period).mean()

    rs = avg_gain / avg_loss

    df["rsi"] = 100 - (100 / (1 + rs))

    return round(df["rsi"].iloc[-1], 2)


# --------------------------------------------------
# Public API
# --------------------------------------------------

def generate_signal(candles, period=14):
    """
    Generate RSI Evidence Provider.

    Args:
        candles : Parsed candle data
        period  : RSI period (default = 14)

    Returns:
        Standard QDE Evidence Provider.
    """

    classifier = EvidenceClassifier()

    rsi = calculate_rsi(candles, period)

    # Distance from equilibrium (50)
    score = abs(rsi - 50)

    # Direction
    if rsi >= 70:
        direction = "Bearish"

    elif rsi >= 60:
        direction = "Bullish"

    elif rsi >= 40:
        direction = "Neutral"

    elif rsi >= 30:
        direction = "Bearish"

    else:
        direction = "Bullish"

    # Strength
    strength = classifier.classify_strength(
        score=score,
        weak_threshold=5,
        moderate_threshold=15
    )

    return {
        "name": "RSI",
        "direction": direction,
        "strength": strength,
        "values": {
            "rsi": rsi,
            "period": period
        }
    }