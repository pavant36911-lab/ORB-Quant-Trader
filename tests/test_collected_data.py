from dataclasses import FrozenInstanceError
from datetime import date, datetime

from market.collected_data import CollectedData
from market.global_market_snapshot import (
    GlobalMarketIndex,
    GlobalMarketSnapshot,
)
from market.historical_candles import (
    Candle,
    HistoricalCandles,
)
from market.institutional_snapshot import InstitutionalSnapshot
from market.macro_snapshot import MacroSnapshot
from market.news_snapshot import NewsSnapshot
from market.option_chain_snapshot import (
    OptionChainSnapshot,
    OptionGreeks,
    OptionLeg,
    OptionStrike,
)
from market.price_quote import PriceQuote
from market.vix_snapshot import VIXSnapshot


print("\nTesting CollectedData...\n")

now = datetime.now()

price_quote = PriceQuote(
    instrument_key="NSE_INDEX|Nifty 50",
    last_price=24206.90,
    timestamp=now,
    open=24150.00,
    high=24250.00,
    low=24120.00,
    close=24180.00,
    net_change=26.90,
    volume=100000,
)

historical_candles = HistoricalCandles(
    instrument_key="NSE_INDEX|Nifty 50",
    interval="1minute",
    candles=(
        Candle(
            timestamp=now,
            open=24180.00,
            high=24200.00,
            low=24170.00,
            close=24195.00,
            volume=1000,
        ),
    ),
)

greeks = OptionGreeks(
    iv=15.0,
    delta=0.50,
    gamma=0.10,
    theta=-0.20,
    vega=0.30,
)

option_leg = OptionLeg(
    instrument_key="NSE_FO|12345",
    ltp=100.0,
    volume=1000,
    oi=5000,
    previous_oi=4800,
    close_price=98.0,
    bid_price=99.50,
    bid_quantity=10,
    ask_price=100.50,
    ask_quantity=12,
    greeks=greeks,
)

option_chain = OptionChainSnapshot(
    timestamp=now,
    instrument_key="NSE_INDEX|Nifty 50",
    expiry="2026-07-14",
    spot_price=24206.90,
    pcr=1.02,
    strikes=(
        OptionStrike(
            strike_price=24200.00,
            call=option_leg,
            put=option_leg,
        ),
    ),
)

vix = VIXSnapshot(
    timestamp=now,
    instrument_key="NSE_INDEX|India VIX",
    value=12.25,
    open=13.36,
    high=13.36,
    low=12.13,
    close=12.25,
    net_change=-1.11,
)

institutional = InstitutionalSnapshot(
    timestamp=now,
    trading_date=date.today(),
    fii_buy=100.0,
    fii_sell=90.0,
    fii_net=10.0,
    dii_buy=80.0,
    dii_sell=70.0,
    dii_net=10.0,
)

news = NewsSnapshot(
    timestamp=now,
    source="dummy",
    articles=(),
)

global_market = GlobalMarketSnapshot(
    timestamp=now,
    indices=(
        GlobalMarketIndex(
            name="Dow Jones",
            last_price=45231.25,
            net_change=215.40,
            percent_change=0.48,
        ),
    ),
)

macro = MacroSnapshot(
    timestamp=now,
    events=(),
)

collected_data = CollectedData(
    price_quote=price_quote,
    historical_candles=historical_candles,
    option_chain=option_chain,
    vix=vix,
    institutional=institutional,
    news=news,
    global_market=global_market,
    macro=macro,
    option_expiry="2026-07-14",

)

print(collected_data)

assert collected_data.price_quote == price_quote
assert collected_data.historical_candles == historical_candles
assert collected_data.option_chain == option_chain
assert collected_data.vix == vix
assert collected_data.institutional == institutional
assert collected_data.news == news
assert collected_data.global_market == global_market
assert collected_data.macro == macro

try:
    collected_data.price_quote = None
except FrozenInstanceError:
    print("\n✅ CollectedData is immutable")

print("\n✅ CollectedData Test Passed")