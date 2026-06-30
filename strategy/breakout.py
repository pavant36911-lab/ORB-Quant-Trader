from datetime import time


def detect_breakout(candles, orb):
    """
    Detect the FIRST valid ORB breakout.

    Rules:
    - Trade only between 09:30 and 10:30
    - BUY when candle CLOSE crosses above ORB High
    - SELL when candle CLOSE crosses below ORB Low
    """

    orb_high = orb["high"]
    orb_low = orb["low"]

    previous = None

    # Process candles in chronological order
    candles = sorted(candles, key=lambda x: x["time"])

    for candle in candles:

        current_time = candle["time"].time()

        if current_time < time(9, 30):
            previous = candle
            continue

        if current_time > time(10, 30):
            break

        if previous is not None:

            # BUY Breakout
            if (
                previous["close"] <= orb_high
                and candle["close"] > orb_high
            ):
                return {
                    "signal": "BUY",
                    "time": candle["time"],
                    "price": candle["close"]
                }

            # SELL Breakout
            if (
                previous["close"] >= orb_low
                and candle["close"] < orb_low
            ):
                return {
                    "signal": "SELL",
                    "time": candle["time"],
                    "price": candle["close"]
                }

        previous = candle

    return {
        "signal": "NONE"
    }