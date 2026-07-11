import pandas as pd


def calculate(
    candles,
    period: int = 14,
) -> float:
    """
    Calculate the latest RSI.
    """

    df = pd.DataFrame(candles)

    delta = df["close"].diff()

    gain = delta.where(delta > 0, 0.0)
    loss = -delta.where(delta < 0, 0.0)

    avg_gain = gain.rolling(period).mean()
    avg_loss = loss.rolling(period).mean()

    rs = avg_gain / avg_loss

    rsi = 100 - (100 / (1 + rs))

    return round(float(rsi.iloc[-1]), 2)