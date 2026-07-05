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

    atr = calculate_atr(candles, period)

    current_price = candles[-1]["close"]

    atr_percent = (atr / current_price) * 100

    # --------------------------------------------------
    # Temporary Strength Classification
    #
    # NOTE:
    # These thresholds will be replaced during the
    # Evidence Classification Sprint.
    # --------------------------------------------------

    if atr_percent < 0.5:
        strength = "Weak"

    elif atr_percent < 1.5:
        strength = "Moderate"

    else:
        strength = "Strong"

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