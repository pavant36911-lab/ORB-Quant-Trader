import pandas as pd


def calculate(
    candles,
    fast_period: int = 12,
    slow_period: int = 26,
    signal_period: int = 9,
):
    """
    Calculate MACD.
    """

    df = pd.DataFrame(candles)

    close = df["close"]

    ema_fast = close.ewm(
        span=fast_period,
        adjust=False,
    ).mean()

    ema_slow = close.ewm(
        span=slow_period,
        adjust=False,
    ).mean()

    macd = ema_fast - ema_slow

    signal = macd.ewm(
        span=signal_period,
        adjust=False,
    ).mean()

    histogram = macd - signal

    return (
        round(float(macd.iloc[-1]), 2),
        round(float(signal.iloc[-1]), 2),
        round(float(histogram.iloc[-1]), 2),
    )