def calculate(candles):
    """
    Calculate VWAP.

    Args:
        candles : Parsed candle dictionaries.

    Returns:
        Latest VWAP.
    """

    cumulative_pv = 0.0
    cumulative_volume = 0.0

    for candle in candles:

        typical_price = (
            candle["high"]
            + candle["low"]
            + candle["close"]
        ) / 3

        volume = candle["volume"]

        cumulative_pv += typical_price * volume
        cumulative_volume += volume

    if cumulative_volume == 0:
        raise ValueError("Volume cannot be zero.")

    return round(
        cumulative_pv / cumulative_volume,
        2,
    )