from dataclasses import dataclass

from market.price_quote import PriceQuote
from market.historical_candles import HistoricalCandles
from market.option_chain_snapshot import OptionChainSnapshot
from market.vix_snapshot import VIXSnapshot
from market.news_snapshot import NewsSnapshot
from market.institutional_snapshot import InstitutionalSnapshot
from market.global_market_snapshot import GlobalMarketSnapshot
from market.macro_snapshot import MacroSnapshot


@dataclass(frozen=True)
class CollectedData:
    """
    Immutable market state collected during one cycle.

    Responsibility:
        Hold every collector output.

    Not Responsible:
        - Data collection
        - Validation
        - Indicator calculation
        - Decision making
    """

    price_quote: PriceQuote

    historical_candles: HistoricalCandles

    option_chain: OptionChainSnapshot

    vix: VIXSnapshot

    institutional: InstitutionalSnapshot

    news: NewsSnapshot

    global_market: GlobalMarketSnapshot

    macro: MacroSnapshot

    # Collection metadata
    option_expiry: str