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

    rsi = calculate_rsi(candles, period)

    if rsi >= 70:
        direction = "Bearish"
        strength = "Strong"

    elif rsi >= 60:
        direction = "Bullish"
        strength = "Moderate"

    elif rsi >= 40:
        direction = "Neutral"
        strength = "Moderate"

    elif rsi >= 30:
        direction = "Bearish"
        strength = "Moderate"

    else:
        direction = "Bullish"
        strength = "Strong"

    return {
        "name": "RSI",
        "direction": direction,
        "strength": strength,
        "values": {
            "rsi": rsi,
            "period": period
        }
    }