import pandas as pd
import numpy as np


# --------------------------------------------------
# Private Helper Functions
# --------------------------------------------------

def calculate_adx(candles, period=14):
    """
    Calculate ADX, +DI and -DI.

    Args:
        candles : Parsed candle dictionaries
        period  : ADX period

    Returns:
        (adx, plus_di, minus_di)
    """

    df = pd.DataFrame(candles)

    high = df["high"]
    low = df["low"]
    close = df["close"]

    # True Range (TR)
    tr1 = high - low
    tr2 = (high - close.shift(1)).abs()
    tr3 = (low - close.shift(1)).abs()

    tr = pd.concat([tr1, tr2, tr3], axis=1).max(axis=1)

    # Directional Movement
    up_move = high.diff()
    down_move = -low.diff()

    plus_dm = np.where(
        (up_move > down_move) & (up_move > 0),
        up_move,
        0.0
    )

    minus_dm = np.where(
        (down_move > up_move) & (down_move > 0),
        down_move,
        0.0
    )

    # Wilder's smoothing
    atr = tr.rolling(period).mean()

    plus_dm = pd.Series(plus_dm).rolling(period).mean()
    minus_dm = pd.Series(minus_dm).rolling(period).mean()

    plus_di = (100 * plus_dm / atr)
    minus_di = (100 * minus_dm / atr)

    dx = (
        (plus_di - minus_di).abs()
        / (plus_di + minus_di)
    ) * 100

    adx = dx.rolling(period).mean()

    return (
        round(adx.iloc[-1], 2),
        round(plus_di.iloc[-1], 2),
        round(minus_di.iloc[-1], 2)
    )


# --------------------------------------------------
# Public API
# --------------------------------------------------

def generate_signal(candles, period=14):
    """
    Generate ADX Evidence Provider.

    Args:
        candles : Parsed candle dictionaries
        period  : ADX period

    Returns:
        Standard QDE Evidence Provider.
    """

    adx, plus_di, minus_di = calculate_adx(
        candles,
        period
    )

    if plus_di > minus_di:
        direction = "Bullish"

    elif minus_di > plus_di:
        direction = "Bearish"

    else:
        direction = "Neutral"

    if adx < 20:
        strength = "Weak"

    elif adx < 25:
        strength = "Moderate"

    else:
        strength = "Strong"

    return {
        "name": "ADX",
        "direction": direction,
        "strength": strength,
        "values": {
            "adx": adx,
            "plus_di": plus_di,
            "minus_di": minus_di,
            "period": period
        }
    }