def calculate_vwap(candles):
    """
    Calculate VWAP using historical candles.

    Candle Format:
    [datetime, open, high, low, close, volume]
    """

    cumulative_pv = 0.0
    cumulative_volume = 0.0

    for candle in candles:

        high = candle[2]
        low = candle[3]
        close = candle[4]
        volume = candle[5]

        typical_price = (high + low + close) / 3

        cumulative_pv += typical_price * volume
        cumulative_volume += volume

    if cumulative_volume == 0:
        raise ValueError("Volume cannot be zero.")

    vwap = cumulative_pv / cumulative_volume

    current_price = candles[-1][4]

    distance = current_price - vwap
    distance_percent = (distance / vwap) * 100

    if abs(distance_percent) < 0.05:
        direction = "Neutral"
        strength = "At VWAP"

    elif distance_percent > 0:
        direction = "Bullish"

        if distance_percent < 0.25:
            strength = "Moderate"
        else:
            strength = "Strong"

    else:
        direction = "Bearish"

        if abs(distance_percent) < 0.25:
            strength = "Moderate"
        else:
            strength = "Strong"

    return {
        "name": "VWAP",
        "direction": direction,
        "strength": strength,
        "values": {
            "vwap": round(vwap, 2),
            "current_price": current_price,
            "distance": round(distance, 2),
            "distance_percent": round(distance_percent, 4)
        }
    }