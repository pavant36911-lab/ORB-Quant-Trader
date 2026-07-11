import pandas as pd


def calculate(
    candles,
    period: int = 14,
) -> float:
    """
    Calculate the latest ATR.
    """

    df = pd.DataFrame(candles)

    high = df["high"]
    low = df["low"]
    close = df["close"]

    tr1 = high - low
    tr2 = (high - close.shift()).abs()
    tr3 = (low - close.shift()).abs()

    true_range = pd.concat(
        [tr1, tr2, tr3],
        axis=1,
    ).max(axis=1)

    atr = true_range.rolling(period).mean()

    return round(float(atr.iloc[-1]), 2)