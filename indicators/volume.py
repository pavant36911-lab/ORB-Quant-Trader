import pandas as pd


def calculate(
    candles,
    period: int = 20,
):
    """
    Calculate Relative Volume.
    """

    df = pd.DataFrame(candles)

    current_volume = df["volume"].iloc[-1]

    average_volume = (
        df["volume"]
        .rolling(period)
        .mean()
        .iloc[-1]
    )

    if (
        pd.isna(average_volume)
        or average_volume == 0
    ):
        raise ValueError(
            "Average volume is zero."
        )

    rvol = current_volume / average_volume

    return (
        round(float(current_volume), 2),
        round(float(average_volume), 2),
        round(float(rvol), 2),
    )