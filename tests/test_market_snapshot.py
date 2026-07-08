from datetime import datetime

from market.market_snapshot import (
    MarketSnapshot,
    DataQuality,
)

snapshot = MarketSnapshot(
    timestamp=datetime.now(),

    live_price=25120.45,
    historical_candles="1-minute candles",

    option_chain="Option Chain",

    open_interest="OI Data",

    volume=125000,

    pcr=1.08,

    india_vix=13.75,

    global_markets="Bullish",

    institutional_data="Neutral",

    macro_events="None",

    data_quality=DataQuality.COMPLETE,
)

print()
print(snapshot)