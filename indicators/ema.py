import pandas as pd


def calculate(candles, period: int) -> float:
    """
    Calculate the latest Exponential Moving Average.
    """

    df = pd.DataFrame(candles)

    ema = (
        df["close"]
        .ewm(
            span=period,
            adjust=False,
        )
        .mean()
    )

    return round(float(ema.iloc[-1]), 2)