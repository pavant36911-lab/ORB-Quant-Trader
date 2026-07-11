import pandas as pd
import numpy as np


def calculate(
    candles,
    period: int = 14,
):
    """
    Calculate ADX, +DI and -DI.
    """

    df = pd.DataFrame(candles)

    high = df["high"]
    low = df["low"]
    close = df["close"]

    tr1 = high - low
    tr2 = (high - close.shift(1)).abs()
    tr3 = (low - close.shift(1)).abs()

    tr = pd.concat(
        [tr1, tr2, tr3],
        axis=1,
    ).max(axis=1)

    up_move = high.diff()
    down_move = -low.diff()

    plus_dm = np.where(
        (up_move > down_move) & (up_move > 0),
        up_move,
        0.0,
    )

    minus_dm = np.where(
        (down_move > up_move) & (down_move > 0),
        down_move,
        0.0,
    )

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
        round(float(adx.iloc[-1]), 2),
        round(float(plus_di.iloc[-1]), 2),
        round(float(minus_di.iloc[-1]), 2),
    )