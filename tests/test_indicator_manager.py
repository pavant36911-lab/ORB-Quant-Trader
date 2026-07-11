from datetime import datetime

from indicators.indicator_manager import IndicatorManager

from market.collected_data import CollectedData
from market.historical_candles import (
    Candle,
    HistoricalCandles,
)
from market.price_quote import PriceQuote
from market.option_chain_snapshot import (
    OptionChainSnapshot,
)
from market.vix_snapshot import VIXSnapshot
from market.institutional_snapshot import InstitutionalSnapshot
from market.news_snapshot import NewsSnapshot
from market.global_market_snapshot import GlobalMarketSnapshot
from market.macro_snapshot import MacroSnapshot


print("===== Indicator Manager Test =====")

now = datetime.now()

# --------------------------------------------------
# Historical Candles
# --------------------------------------------------

candles = []

price = 24000.0

for i in range(60):

    candles.append(

        Candle(
            timestamp=now,

            open=price,

            high=price + 20,

            low=price - 20,

            close=price + 5,

            volume=1000 + i * 10,
        )
    )

    price += 5

historical = HistoricalCandles(
    instrument_key="NSE_INDEX|Nifty 50",
    interval="1minute",
    candles=tuple(candles),
)

# --------------------------------------------------
# Dummy objects
# --------------------------------------------------

price_quote = PriceQuote(
    instrument_key="NSE_INDEX|Nifty 50",
    last_price=24300.0,
    timestamp=now,
    open=24250.0,
    high=24320.0,
    low=24240.0,
    close=24300.0,
)

option_chain = OptionChainSnapshot(
    timestamp=now,
    instrument_key="NSE_INDEX|Nifty 50",
    expiry="2026-07-30",
    spot_price=24300.0,
    pcr=1.0,
    strikes=(),
)

vix = VIXSnapshot(
    timestamp=now,
    instrument_key="NSE_INDEX|India VIX",
    value=12.5,
    open=12.4,
    high=12.8,
    low=12.1,
    close=12.5,
    net_change=0.2,
)

institutional = InstitutionalSnapshot(
    timestamp=now,
    trading_date=now.date(),
    fii_buy=0,
    fii_sell=0,
    fii_net=0,
    dii_buy=0,
    dii_sell=0,
    dii_net=0,
)

news = NewsSnapshot(
    timestamp=now,
    source="dummy",
    articles=(),
)

global_market = GlobalMarketSnapshot(
    timestamp=now,
    indices=(),
)

macro = MacroSnapshot(
    timestamp=now,
    events=(),
)

collected_data = CollectedData(
    price_quote=price_quote,
    historical_candles=historical,
    option_chain=option_chain,
    vix=vix,
    institutional=institutional,
    news=news,
    global_market=global_market,
    macro=macro,
)

manager = IndicatorManager()

snapshot = manager.calculate(collected_data)

print(snapshot)

print("\n===== Indicator Values =====")

print(f"EMA20           : {snapshot.ema20}")
print(f"EMA50           : {snapshot.ema50}")
print(f"RSI             : {snapshot.rsi}")
print(f"ATR             : {snapshot.atr}")
print(f"MACD            : {snapshot.macd}")
print(f"MACD Signal     : {snapshot.macd_signal}")
print(f"MACD Histogram  : {snapshot.macd_histogram}")
print(f"ADX             : {snapshot.adx}")
print(f"+DI             : {snapshot.plus_di}")
print(f"-DI             : {snapshot.minus_di}")
print(f"VWAP            : {snapshot.vwap}")
print(f"Current Volume  : {snapshot.current_volume}")
print(f"Average Volume  : {snapshot.average_volume}")
print(f"RVOL            : {snapshot.rvol}")

print("\n✅ IndicatorManager Test Passed")