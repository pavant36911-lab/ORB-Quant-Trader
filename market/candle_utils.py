from datetime import datetime


def parse_candles(response):
    """
    Convert Upstox response into a clean list of dictionaries.
    """

    data = response.to_dict()

    raw_candles = data["data"]["candles"]

    candles = []

    for candle in raw_candles:

        candles.append({

            "time": datetime.fromisoformat(candle[0]),

            "open": candle[1],

            "high": candle[2],

            "low": candle[3],

            "close": candle[4],

            "volume": candle[5]

        })

    return candles