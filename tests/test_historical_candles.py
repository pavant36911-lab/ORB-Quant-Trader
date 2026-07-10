from datetime import datetime

from market.historical_candles import (
    Candle,
    HistoricalCandles,
)

candles = HistoricalCandles(
    instrument_key="NSE_INDEX|Nifty 50",
    interval="1minute",
    candles=(
        Candle(
            timestamp=datetime.now(),
            open=24100,
            high=24120,
            low=24090,
            close=24115,
            volume=1000,
        ),
        Candle(
            timestamp=datetime.now(),
            open=24115,
            high=24140,
            low=24110,
            close=24135,
            volume=1200,
        ),
    ),
)

print()
print(candles)