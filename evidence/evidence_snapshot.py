from dataclasses import dataclass

from evidence.evidence import Evidence


@dataclass(frozen=True)
class EvidenceSnapshot:
    """
    Immutable snapshot of all evidence produced
    during one evaluation cycle.

    Responsibility:
        Store normalized evidence from all providers.

    Not Responsible:
        - Indicator calculation
        - Decision making
        - Trade execution
    """

    ema: Evidence

    rsi: Evidence

    atr: Evidence

    macd: Evidence

    adx: Evidence

    vwap: Evidence

    volume: Evidence

    market_context: Evidence

    news: Evidence

    institutional: Evidence

    global_market: Evidence

    macro: Evidence