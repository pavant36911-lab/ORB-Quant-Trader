from datetime import time


def calculate_orb(candles):

    orb_candles = []

    for candle in candles:

        candle_time = candle["time"].time()

        if time(9, 15) <= candle_time < time(9, 30):

            orb_candles.append(candle)

    orb_high = max(candle["high"] for candle in orb_candles)

    orb_low = min(candle["low"] for candle in orb_candles)

    return {

        "high": orb_high,

        "low": orb_low,

        "start": min(candle["time"] for candle in orb_candles),

        "end": max(candle["time"] for candle in orb_candles),

        "count": len(orb_candles)

    }