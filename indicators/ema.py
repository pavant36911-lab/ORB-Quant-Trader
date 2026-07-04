import pandas as pd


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


def analyze_trend(candles):
    """
    Determine market trend using EMA20 and EMA50.
    """

    ema20 = calculate_ema(candles, 20)
    ema50 = calculate_ema(candles, 50)

    trend = "Bullish" if ema20 > ema50 else "Bearish"

    return {
        "ema20": ema20,
        "ema50": ema50,
        "trend": trend
    }