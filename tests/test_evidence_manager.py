from datetime import datetime

from evidence.evidence_manager import EvidenceManager

from indicators.indicator_manager import IndicatorManager

from market.collected_data import CollectedData
from market.historical_candles import (
    Candle,
    HistoricalCandles,
)
from market.price_quote import PriceQuote
from market.option_chain_snapshot import OptionChainSnapshot
from market.vix_snapshot import VIXSnapshot
from market.institutional_snapshot import InstitutionalSnapshot
from market.news_snapshot import NewsSnapshot
from market.global_market_snapshot import GlobalMarketSnapshot
from market.macro_snapshot import MacroSnapshot


print("===== Evidence Manager Test =====")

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
            volume=1000 + (i * 10),
        )
    )

    price += 5

historical = HistoricalCandles(
    instrument_key="NSE_INDEX|Nifty 50",
    interval="1minute",
    candles=tuple(candles),
)

# --------------------------------------------------
# Dummy Market Objects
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

# --------------------------------------------------
# Indicator Engine
# --------------------------------------------------

indicator_manager = IndicatorManager()

indicator_snapshot = indicator_manager.calculate(
    collected_data
)

# --------------------------------------------------
# Evidence Engine
# --------------------------------------------------

evidence_manager = EvidenceManager()

evidence_snapshot = evidence_manager.evaluate(
    collected_data,
    indicator_snapshot,
)

print(evidence_snapshot)

print("\n===== Evidence =====")

print(evidence_snapshot.ema)
print(evidence_snapshot.rsi)
print(evidence_snapshot.atr)
print(evidence_snapshot.macd)
print(evidence_snapshot.adx)
print(evidence_snapshot.vwap)
print(evidence_snapshot.volume)
print(evidence_snapshot.market_context)
print(evidence_snapshot.news)
print(evidence_snapshot.institutional)
print(evidence_snapshot.global_market)
print(evidence_snapshot.macro)

print("\n✅ EvidenceManager Test Passed")