"""
Shared test data builders for market domain objects.

This module contains reusable builders and market scenarios
used by Market Context, Evidence Manager, Decision Manager,
Strategy Engine, and other unit tests.
"""

from datetime import date, datetime, timedelta
import pytest
from dataclasses import replace
from dataclasses import dataclass, replace
from market.institutional_snapshot import InstitutionalSnapshot
from market.news_snapshot import NewsArticle, NewsSnapshot
from market.collected_data import CollectedData
from market.historical_candles import Candle, HistoricalCandles
from market.option_chain_snapshot import (
    OptionGreeks,
    OptionLeg,
    OptionStrike,
    OptionChainSnapshot,
)
from market.price_quote import PriceQuote
from market.macro_snapshot import (
    MacroEvent,
    MacroSnapshot,
)
from market.global_market_snapshot import (
    GlobalMarketIndex,
    GlobalMarketSnapshot,
)
from market.vix_snapshot import VIXSnapshot
# ==========================================================
# VIX
# ==========================================================

DEFAULT_VIX_VALUE = 15.0
DEFAULT_VIX_NET_CHANGE = 0.
# ==========================================================
# Institutional Data
# ==========================================================

DEFAULT_FII_BUY = 15000.0
DEFAULT_FII_SELL = 14500.0

DEFAULT_DII_BUY = 12000.0
DEFAULT_DII_SELL = 11800.0

# ==========================================================
# News
# ==========================================================

DEFAULT_NEWS_SOURCE = "MockNewsAPI"
DEFAULT_NEWS_PUBLISHER = "Mock Publisher"

DEFAULT_ARTICLE_ID = "article-001"

DEFAULT_ARTICLE_URL = "https://example.com/news/001"

DEFAULT_ARTICLE_TITLE = "Market trades sideways"

DEFAULT_ARTICLE_SUMMARY = "Neutral market session."

DEFAULT_ARTICLE_LANGUAGE = "en"

DEFAULT_ARTICLE_CATEGORY = "Market"

# ==========================================================
# Global Market
# ==========================================================

DEFAULT_GLOBAL_INDEX_NAME = "S&P 500"
DEFAULT_GLOBAL_LAST_PRICE = 6200.0
DEFAULT_GLOBAL_NET_CHANGE = 15.0
DEFAULT_GLOBAL_PERCENT_CHANGE = 0.25

# ==========================================================
# Macro
# ==========================================================

DEFAULT_MACRO_EVENT = "RBI Policy"
DEFAULT_MACRO_COUNTRY = "India"
DEFAULT_MACRO_IMPORTANCE = "Medium"

DEFAULT_MACRO_ACTUAL = None
DEFAULT_MACRO_FORECAST = None
DEFAULT_MACRO_PREVIOUS = None

# ==========================================================
# Default Test Data
# ==========================================================

DEFAULT_TIMESTAMP = datetime(2026, 7, 17, 9, 30)

DEFAULT_INSTRUMENT_KEY = "NSE_INDEX|Nifty 50"

# Price Quote
DEFAULT_LAST_PRICE = 25000.0
DEFAULT_OPEN_PRICE = 24950.0
DEFAULT_HIGH_PRICE = 25050.0
DEFAULT_LOW_PRICE = 24900.0
DEFAULT_CLOSE_PRICE = 25000.0
DEFAULT_VOLUME = 100000

# Historical Candles
DEFAULT_INTERVAL = "5minute"
DEFAULT_CANDLE_COUNT = 75

# Option Chain
DEFAULT_EXPIRY = "2026-07-30"
DEFAULT_PCR = 1.0
DEFAULT_STRIKE_STEP = 50
DEFAULT_BASE_OI = 10000
DEFAULT_BASE_IV = 15.0
DEFAULT_DELTA = 0.50
DEFAULT_GAMMA = 0.02
DEFAULT_THETA = -5.0
DEFAULT_VEGA = 10.0

# ============================================================
# Scenario Constants
# ============================================================

# Market Trend
BULLISH_PRICE_OFFSET = 250
BEARISH_PRICE_OFFSET = -250

# Put/Call Ratio (PCR)
BULLISH_PCR = 1.20
BEARISH_PCR = 0.80

# India VIX
LOW_VIX = 12.5
LOW_VIX_NET_CHANGE = -0.8

HIGH_VIX = 20.0
HIGH_VIX_NET_CHANGE = 1.5

# Institutional Activity
STRONG_FII_BUY = 22000
STRONG_FII_SELL = 22000

NORMAL_DII_BUY = 13000
NORMAL_DII_SELL = 12500

# Gap Scenarios
GAP_POINTS = 150

# ==========================================================
# Builder Functions
# ==========================================================


def _build_price_quote(
    *,
    instrument_key: str = DEFAULT_INSTRUMENT_KEY,
    last_price: float = DEFAULT_LAST_PRICE,
    timestamp: datetime = DEFAULT_TIMESTAMP,
    open: float = DEFAULT_OPEN_PRICE,
    high: float = DEFAULT_HIGH_PRICE,
    low: float = DEFAULT_LOW_PRICE,
    close: float = DEFAULT_CLOSE_PRICE,
    net_change: float | None = None,
    volume: int | None = DEFAULT_VOLUME,
) -> PriceQuote:
    """
    Create a PriceQuote with sensible defaults.

    Individual fields can be overridden by tests.
    """

    return PriceQuote(
        instrument_key=instrument_key,
        last_price=last_price,
        timestamp=timestamp,
        open=open,
        high=high,
        low=low,
        close=close,
        net_change=net_change,
        volume=volume,
    )

def _build_candle(
    *,
    timestamp: datetime = DEFAULT_TIMESTAMP,
    open: float = DEFAULT_OPEN_PRICE,
    high: float = DEFAULT_HIGH_PRICE,
    low: float = DEFAULT_LOW_PRICE,
    close: float = DEFAULT_CLOSE_PRICE,
    volume: int = DEFAULT_VOLUME,
) -> Candle:
    """
    Create a Candle with sensible defaults.

    Individual fields can be overridden by tests.
    """

    return Candle(
        timestamp=timestamp,
        open=open,
        high=high,
        low=low,
        close=close,
        volume=volume,
    )
def _build_historical_candles(
    *,
    instrument_key: str = DEFAULT_INSTRUMENT_KEY,
    interval: str = DEFAULT_INTERVAL,
    candle_count: int = DEFAULT_CANDLE_COUNT,
) -> HistoricalCandles:
    """
    Create a HistoricalCandles object with generated candles.

    By default, generates `candle_count` identical candles spaced
    one interval apart.
    """

    candles = tuple(
        _build_candle(
            timestamp=DEFAULT_TIMESTAMP - timedelta(minutes=5 * i),
        )
        for i in reversed(range(candle_count))
    )

    return HistoricalCandles(
        instrument_key=instrument_key,
        interval=interval,
        candles=candles,
    )

def _build_option_greeks(
    *,
    iv: float = DEFAULT_BASE_IV,
    delta: float = DEFAULT_DELTA,
    gamma: float = DEFAULT_GAMMA,
    theta: float = DEFAULT_THETA,
    vega: float = DEFAULT_VEGA,
) -> OptionGreeks:
    """
    Create OptionGreeks with sensible defaults.
    """

    return OptionGreeks(
        iv=iv,
        delta=delta,
        gamma=gamma,
        theta=theta,
        vega=vega,
    )
def _build_option_leg(
    *,
    instrument_key: str = DEFAULT_INSTRUMENT_KEY,
    ltp: float = DEFAULT_LAST_PRICE,
    volume: int = DEFAULT_VOLUME,
    oi: int = DEFAULT_BASE_OI,
    previous_oi: int | None = None,
    close_price: float | None = None,
    bid_price: float | None = None,
    bid_quantity: int = 100,
    ask_price: float | None = None,
    ask_quantity: int = 100,
    greeks: OptionGreeks | None = None,
) -> OptionLeg:
    """
    Create an OptionLeg with sensible defaults.
    """

    if previous_oi is None:
        previous_oi = oi

    if close_price is None:
        close_price = ltp

    if bid_price is None:
        bid_price = ltp - 0.5

    if ask_price is None:
        ask_price = ltp + 0.5

    if greeks is None:
        greeks = _build_option_greeks()

    return OptionLeg(
        instrument_key=instrument_key,
        ltp=ltp,
        volume=volume,
        oi=oi,
        previous_oi=previous_oi,
        close_price=close_price,
        bid_price=bid_price,
        bid_quantity=bid_quantity,
        ask_price=ask_price,
        ask_quantity=ask_quantity,
        greeks=greeks,
    )
def _build_option_strike(
    *,
    strike_price: float = 25000.0,
    call: OptionLeg | None = None,
    put: OptionLeg | None = None,
) -> OptionStrike:
    """
    Create one option strike containing
    both Call and Put contracts.
    """

    if call is None:
        call = _build_option_leg()

    if put is None:
        put = _build_option_leg()

    return OptionStrike(
        strike_price=strike_price,
        call=call,
        put=put,
    )
def _build_option_chain(
    *,
    instrument_key: str = DEFAULT_INSTRUMENT_KEY,
    expiry: str = DEFAULT_EXPIRY,
    timestamp: datetime = DEFAULT_TIMESTAMP,
    spot_price: float = DEFAULT_LAST_PRICE,
    pcr: float = DEFAULT_PCR,
    strike_count: int = 21,
    strike_step: int = DEFAULT_STRIKE_STEP,
) -> OptionChainSnapshot:
    """
    Create a complete OptionChainSnapshot centered around the spot price.
    """

    atm_strike = round(spot_price / strike_step) * strike_step
    half = strike_count // 2

    strikes = tuple(
        _build_option_strike(
            strike_price=atm_strike + (i - half) * strike_step,
        )
        for i in range(strike_count)
    )

    return OptionChainSnapshot(
        timestamp=timestamp,
        instrument_key=instrument_key,
        expiry=expiry,
        spot_price=spot_price,
        pcr=pcr,
        strikes=strikes,
    )

def _build_vix_snapshot(
    *,
    timestamp: datetime = DEFAULT_TIMESTAMP,
    instrument_key: str = "NSE_INDEX|India VIX",
    value: float = DEFAULT_VIX_VALUE,
    open: float | None = None,
    high: float | None = None,
    low: float | None = None,
    close: float | None = None,
    net_change: float = DEFAULT_VIX_NET_CHANGE,
) -> VIXSnapshot:
    """
    Create a VIXSnapshot with sensible defaults.
    """

    if open is None:
        open = value

    if high is None:
        high = value + 0.5

    if low is None:
        low = value - 0.5

    if close is None:
        close = value

    return VIXSnapshot(
        timestamp=timestamp,
        instrument_key=instrument_key,
        value=value,
        open=open,
        high=high,
        low=low,
        close=close,
        net_change=net_change,
    )
def _build_institutional_snapshot(
    *,
    timestamp: datetime = DEFAULT_TIMESTAMP,
    trading_date: date | None = None,
    fii_buy: float = DEFAULT_FII_BUY,
    fii_sell: float = DEFAULT_FII_SELL,
    dii_buy: float = DEFAULT_DII_BUY,
    dii_sell: float = DEFAULT_DII_SELL,
) -> InstitutionalSnapshot:
    """
    Create an InstitutionalSnapshot with sensible defaults.
    """

    if trading_date is None:
        trading_date = timestamp.date()

    return InstitutionalSnapshot(
        timestamp=timestamp,
        trading_date=trading_date,
        fii_buy=fii_buy,
        fii_sell=fii_sell,
        fii_net=fii_buy - fii_sell,
        dii_buy=dii_buy,
        dii_sell=dii_sell,
        dii_net=dii_buy - dii_sell,
    )
def _build_news_article(
    *,
    article_id: str = DEFAULT_ARTICLE_ID,
    url: str = DEFAULT_ARTICLE_URL,
    title: str = DEFAULT_ARTICLE_TITLE,
    summary: str | None = DEFAULT_ARTICLE_SUMMARY,
    source: str = DEFAULT_NEWS_SOURCE,
    publisher: str | None = DEFAULT_NEWS_PUBLISHER,
    language: str = DEFAULT_ARTICLE_LANGUAGE,
    category: str | None = DEFAULT_ARTICLE_CATEGORY,
    tags: tuple[str, ...] = (),
    mentioned_symbols: tuple[str, ...] = (),
    published_at: datetime = DEFAULT_TIMESTAMP,
    fetched_at: datetime = DEFAULT_TIMESTAMP,
) -> NewsArticle:
    """
    Create a NewsArticle with sensible defaults.
    """

    return NewsArticle(
        article_id=article_id,
        url=url,
        title=title,
        summary=summary,
        source=source,
        publisher=publisher,
        language=language,
        category=category,
        tags=tags,
        mentioned_symbols=mentioned_symbols,
        published_at=published_at,
        fetched_at=fetched_at,
    )
def _build_news_snapshot(
    *,
    timestamp: datetime = DEFAULT_TIMESTAMP,
    source: str = DEFAULT_NEWS_SOURCE,
    articles: tuple[NewsArticle, ...] | None = None,
) -> NewsSnapshot:
    """
    Create a NewsSnapshot with sensible defaults.
    """

    if articles is None:
        articles = ()

    return NewsSnapshot(
        timestamp=timestamp,
        source=source,
        articles=articles,
    )

def _build_global_market_index(
    *,
    name: str = DEFAULT_GLOBAL_INDEX_NAME,
    last_price: float = DEFAULT_GLOBAL_LAST_PRICE,
    net_change: float = DEFAULT_GLOBAL_NET_CHANGE,
    percent_change: float = DEFAULT_GLOBAL_PERCENT_CHANGE,
) -> GlobalMarketIndex:
    """
    Create one global market index.
    """

    return GlobalMarketIndex(
        name=name,
        last_price=last_price,
        net_change=net_change,
        percent_change=percent_change,
    )


def _build_global_market_snapshot(
    *,
    timestamp: datetime = DEFAULT_TIMESTAMP,
    indices: tuple[GlobalMarketIndex, ...] | None = None,
) -> GlobalMarketSnapshot:
    """
    Create a GlobalMarketSnapshot with sensible defaults.
    """

    if indices is None:
        indices = ()

    return GlobalMarketSnapshot(
        timestamp=timestamp,
        indices=indices,
    )

def _build_macro_event(
    *,
    event: str = DEFAULT_MACRO_EVENT,
    country: str = DEFAULT_MACRO_COUNTRY,
    event_time: datetime = DEFAULT_TIMESTAMP,
    actual: str | None = DEFAULT_MACRO_ACTUAL,
    forecast: str | None = DEFAULT_MACRO_FORECAST,
    previous: str | None = DEFAULT_MACRO_PREVIOUS,
    importance: str = DEFAULT_MACRO_IMPORTANCE,
) -> MacroEvent:
    """
    Create one macro-economic event.
    """

    return MacroEvent(
        event=event,
        country=country,
        event_time=event_time,
        actual=actual,
        forecast=forecast,
        previous=previous,
        importance=importance,
    )


def _build_macro_snapshot(
    *,
    timestamp: datetime = DEFAULT_TIMESTAMP,
    events: tuple[MacroEvent, ...] | None = None,
) -> MacroSnapshot:
    """
    Create a MacroSnapshot with sensible defaults.
    """

    if events is None:
        events = ()

    return MacroSnapshot(
        timestamp=timestamp,
        events=events,
    )
def build_neutral_market(
    *,
    instrument_key: str = DEFAULT_INSTRUMENT_KEY,
    last_price: float = DEFAULT_LAST_PRICE,
    timestamp: datetime = DEFAULT_TIMESTAMP,
) -> CollectedData:
    """
    Build a complete neutral market snapshot.

    This is the default scenario used by most tests.
    """

    return CollectedData(
        price_quote=_build_price_quote(
            instrument_key=instrument_key,
            last_price=last_price,
            timestamp=timestamp,
            open=last_price,
            high=last_price + 25,
            low=last_price - 25,
            close=last_price,
        ),
        historical_candles=_build_historical_candles(
            instrument_key=instrument_key,
        ),
        option_chain=_build_option_chain(
            instrument_key=instrument_key,
            spot_price=last_price,
            timestamp=timestamp,
            pcr=DEFAULT_PCR,
        ),
        option_expiry=DEFAULT_EXPIRY,
        vix=_build_vix_snapshot(
            timestamp=timestamp,
        ),
        institutional=_build_institutional_snapshot(
            timestamp=timestamp,
        ),
        news=_build_news_snapshot(
            timestamp=timestamp,
        ),
        global_market=_build_global_market_snapshot(
            timestamp=timestamp,
        ),
        macro=_build_macro_snapshot(
            timestamp=timestamp,
        ),
    )
def build_bullish_market(
    *,
    instrument_key: str = DEFAULT_INSTRUMENT_KEY,
    last_price: float = DEFAULT_LAST_PRICE + BULLISH_PRICE_OFFSET,
    timestamp: datetime = DEFAULT_TIMESTAMP,
) -> CollectedData:
    """
    Build a bullish market scenario.
    """

    market = build_neutral_market(
        instrument_key=instrument_key,
        last_price=last_price,
        timestamp=timestamp,
    )

    bullish_price = _build_price_quote(
        instrument_key=instrument_key,
        last_price=last_price,
        timestamp=timestamp,
        open=last_price - 40,
        high=last_price + 30,
        low=last_price - 60,
        close=last_price,
    )

    bullish_option_chain = _build_option_chain(
        instrument_key=instrument_key,
        spot_price=last_price,
        timestamp=timestamp,
        pcr=BULLISH_PCR,
    )

    bullish_vix = _build_vix_snapshot(
        timestamp=timestamp,
        value=LOW_VIX,
        net_change=LOW_VIX_NET_CHANGE,
    )

    bullish_institutional = _build_institutional_snapshot(
        timestamp=timestamp,
        fii_buy=STRONG_FII_BUY,
        fii_sell=15000,
        dii_buy=NORMAL_DII_BUY,
        dii_sell=NORMAL_DII_SELL,
    )

    return replace(
        market,
        price_quote=bullish_price,
        option_chain=bullish_option_chain,
        vix=bullish_vix,
        institutional=bullish_institutional,
    )

def build_bearish_market(
    *,
    instrument_key: str = DEFAULT_INSTRUMENT_KEY,
    last_price: float = DEFAULT_LAST_PRICE + BEARISH_PRICE_OFFSET,
    timestamp: datetime = DEFAULT_TIMESTAMP,
) -> CollectedData:
    """
    Build a bearish market scenario.
    """

    market = build_neutral_market(
        instrument_key=instrument_key,
        last_price=last_price,
        timestamp=timestamp,
    )

    bearish_price = _build_price_quote(
        instrument_key=instrument_key,
        last_price=last_price,
        timestamp=timestamp,
        open=last_price + 40,
        high=last_price + 60,
        low=last_price - 30,
        close=last_price,
    )

    bearish_option_chain = _build_option_chain(
        instrument_key=instrument_key,
        spot_price=last_price,
        timestamp=timestamp,
        pcr=BEARISH_PCR,
    )

    bearish_vix = _build_vix_snapshot(
        timestamp=timestamp,
        value=HIGH_VIX,
        net_change=HIGH_VIX_NET_CHANGE,
    )

    bearish_institutional = _build_institutional_snapshot(
        timestamp=timestamp,
        fii_buy=14000,
        fii_sell=STRONG_FII_SELL,
        dii_buy=NORMAL_DII_BUY,
        dii_sell=12000,
    )

    return replace(
        market,
        price_quote=bearish_price,
        option_chain=bearish_option_chain,
        vix=bearish_vix,
        institutional=bearish_institutional,
    )
def build_gap_up_market(
    *,
    instrument_key: str = DEFAULT_INSTRUMENT_KEY,
    last_price: float = DEFAULT_LAST_PRICE,
    timestamp: datetime = DEFAULT_TIMESTAMP,
) -> CollectedData:
    """
    Build a gap-up market scenario.
    """

    market = build_neutral_market(
        instrument_key=instrument_key,
        last_price=last_price,
        timestamp=timestamp,
    )

    previous_close = market.price_quote.close
    today_open = previous_close + GAP_POINTS

    gap_price = replace(
        market.price_quote,
        open=today_open,
        high=today_open + 50,
        low=previous_close,
        close=previous_close,
    )

    return replace(
        market,
        price_quote=gap_price,
    )
def build_gap_down_market(
    *,
    instrument_key: str = DEFAULT_INSTRUMENT_KEY,
    last_price: float = DEFAULT_LAST_PRICE,
    timestamp: datetime = DEFAULT_TIMESTAMP,
) -> CollectedData:
    """
    Build a gap-down market scenario.
    """

    market = build_neutral_market(
        instrument_key=instrument_key,
        last_price=last_price,
        timestamp=timestamp,
    )

    previous_close = market.price_quote.close
    today_open = previous_close - GAP_POINTS

    gap_price = replace(
        market.price_quote,
        open=today_open,
        high=previous_close,
        low=today_open - 50,
        close=previous_close,
    )

    return replace(
        market,
        price_quote=gap_price,
    )
def build_high_vix_market(
    *,
    instrument_key: str = DEFAULT_INSTRUMENT_KEY,
    last_price: float = DEFAULT_LAST_PRICE,
    timestamp: datetime = DEFAULT_TIMESTAMP,
) -> CollectedData:
    """
    Build a high volatility market scenario.
    """

    market = build_neutral_market(
        instrument_key=instrument_key,
        last_price=last_price,
        timestamp=timestamp,
    )

    high_vix = replace(
        market.vix,
        value=HIGH_VIX,
        net_change=HIGH_VIX_NET_CHANGE,
        open=HIGH_VIX,
        high=HIGH_VIX + 0.5,
        low=HIGH_VIX - 0.5,
        close=HIGH_VIX,
    )

    return replace(
        market,
        vix=high_vix,
    )
def build_low_vix_market(
    *,
    instrument_key: str = DEFAULT_INSTRUMENT_KEY,
    last_price: float = DEFAULT_LAST_PRICE,
    timestamp: datetime = DEFAULT_TIMESTAMP,
) -> CollectedData:
    """
    Build a low volatility market scenario.
    """

    market = build_neutral_market(
        instrument_key=instrument_key,
        last_price=last_price,
        timestamp=timestamp,
    )

    low_vix = replace(
        market.vix,
        value=LOW_VIX,
        net_change=LOW_VIX_NET_CHANGE,
        open=LOW_VIX,
        high=LOW_VIX + 0.5,
        low=LOW_VIX - 0.5,
        close=LOW_VIX,
    )

    return replace(
        market,
        vix=low_vix,
    )
def build_high_pcr_market(
    *,
    instrument_key: str = DEFAULT_INSTRUMENT_KEY,
    last_price: float = DEFAULT_LAST_PRICE,
    timestamp: datetime = DEFAULT_TIMESTAMP,
) -> CollectedData:
    """
    Build a high PCR market scenario.
    """

    market = build_neutral_market(
        instrument_key=instrument_key,
        last_price=last_price,
        timestamp=timestamp,
    )

    high_pcr_option_chain = replace(
        market.option_chain,
        pcr=BULLISH_PCR,
    )

    return replace(
        market,
        option_chain=high_pcr_option_chain,
    )
def build_low_pcr_market(
    *,
    instrument_key: str = DEFAULT_INSTRUMENT_KEY,
    last_price: float = DEFAULT_LAST_PRICE,
    timestamp: datetime = DEFAULT_TIMESTAMP,
) -> CollectedData:
    """
    Build a low PCR market scenario.
    """

    market = build_neutral_market(
        instrument_key=instrument_key,
        last_price=last_price,
        timestamp=timestamp,
    )

    low_pcr_option_chain = replace(
        market.option_chain,
        pcr=BEARISH_PCR,
    )

    return replace(
        market,
        option_chain=low_pcr_option_chain,
    )

def test_build_neutral_market():
    """
    Smoke test to verify the default market scenario.
    """

    market = build_neutral_market()

    assert market.price_quote is not None
    assert market.historical_candles is not None
    assert market.option_chain is not None
    assert market.vix is not None
    assert market.institutional is not None
    assert market.news is not None
    assert market.global_market is not None
    assert market.macro is not None


def test_build_bullish_market():
    market = build_bullish_market()

    assert market.price_quote.last_price > DEFAULT_LAST_PRICE
    assert market.option_chain.pcr > DEFAULT_PCR
    assert market.vix.value < DEFAULT_VIX_VALUE
    assert market.institutional.fii_net > 0


def test_build_bearish_market():
    market = build_bearish_market()

    assert market.price_quote.last_price < DEFAULT_LAST_PRICE
    assert market.option_chain.pcr < DEFAULT_PCR
    assert market.vix.value > DEFAULT_VIX_VALUE
    assert market.institutional.fii_net < 0

def test_build_gap_up_market():
    market = build_gap_up_market()

    assert market.price_quote.open > market.price_quote.close

def test_build_gap_down_market():
    market = build_gap_down_market()

    assert market.price_quote.open < market.price_quote.close

def test_build_high_vix_market():
    market = build_high_vix_market()

    assert market.vix.value == HIGH_VIX
    assert market.vix.net_change == HIGH_VIX_NET_CHANGE
def test_build_low_vix_market():
    market = build_low_vix_market()

    assert market.vix.value == LOW_VIX
    assert market.vix.net_change == LOW_VIX_NET_CHANGE
def test_build_high_pcr_market():
    market = build_high_pcr_market()

    assert market.option_chain.pcr == BULLISH_PCR

def test_build_low_pcr_market():
    market = build_low_pcr_market()

    assert market.option_chain.pcr == BEARISH_PCR