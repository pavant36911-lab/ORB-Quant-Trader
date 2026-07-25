from enum import Enum, auto


class TrendRegime(Enum):
    """
    Primary market trend.
    """

    TRENDING = auto()
    RANGING  = auto()
    UNKNOWN  = auto()


class VolatilityRegime(Enum):
    """
    Current market volatility.
    """

    NORMAL  = auto()
    HIGH    = auto()
    EXTREME = auto()
    UNKNOWN = auto()


class EventRegime(Enum):
    """
    Special market events.
    """

    NONE        = auto()
    EXPIRY      = auto()
    MACRO_EVENT = auto()
    UNKNOWN     = auto()


class RegimeContext:
    """
    Market Regime Context

    Responsibility:
        Describe the current market regime.

    This class DOES NOT calculate anything.

    It is simply an immutable snapshot of
    today's market conditions.
    """

    def __init__(
        self,
        trend:      TrendRegime,
        volatility: VolatilityRegime,
        event:      EventRegime,
    ):
        self.trend      = trend
        self.volatility = volatility
        self.event      = event

    # ----------------------------------
    # Trend
    # ----------------------------------

    def is_trending(self):
        return self.trend == TrendRegime.TRENDING

    def is_ranging(self):
        return self.trend == TrendRegime.RANGING

    # ----------------------------------
    # Volatility
    # ----------------------------------

    def is_normal_volatility(self):
        return self.volatility == VolatilityRegime.NORMAL

    def is_high_volatility(self):
        return self.volatility == VolatilityRegime.HIGH

    def is_extreme_volatility(self):
        return self.volatility == VolatilityRegime.EXTREME

    # ----------------------------------
    # Events
    # ----------------------------------

    def is_expiry_day(self):
        return self.event == EventRegime.EXPIRY

    def is_macro_event(self):
        return self.event == EventRegime.MACRO_EVENT

    def __repr__(self):
        return (
            "RegimeContext("
            f"trend={self.trend.name}, "
            f"volatility={self.volatility.name}, "
            f"event={self.event.name})"
        )


class RegimeClassifier:
    """
    Converts IndicatorSnapshot and VIX value
    into a RegimeContext.

    Responsibility:
        Classify the current market regime.

    Not Responsible:
        - Fetching data
        - Decision making
        - Trading execution

    Rules (Framework v3.1)
    ----------------------
    TrendRegime:
        ADX > 25 AND EMA20/EMA50 aligned  -> TRENDING
        ADX < 20                           -> RANGING
        ADX 20-25 (grey zone)              -> RANGING (never TRENDING)

    VolatilityRegime:
        VIX > 22  -> EXTREME
        VIX > 20  -> HIGH
        otherwise -> NORMAL
    """

    # ── Thresholds (frozen v1) ──────────────────────────────
    ADX_TRENDING = 25.0
    ADX_RANGING  = 20.0
    VIX_EXTREME  = 22.0
    VIX_HIGH     = 20.0
    EMA_FLAT_PCT = 0.001    # 0.1% — EMAs within this = no clear trend

    def classify(
        self,
        indicator_snapshot,
        vix_value: float,
    ) -> RegimeContext:

        trend      = self._classify_trend(indicator_snapshot)
        volatility = self._classify_volatility(vix_value)

        # EventRegime is handled by expiry detection
        # in MarketContextManager — not here.
        event = EventRegime.NONE

        return RegimeContext(
            trend=trend,
            volatility=volatility,
            event=event,
        )

    # ── private ─────────────────────────────────────────────

    def _classify_trend(self, indicator_snapshot) -> TrendRegime:

        adx   = indicator_snapshot.adx
        ema20 = indicator_snapshot.ema20
        ema50 = indicator_snapshot.ema50

        # Grey zone or ranging — treat as RANGING (Golden Rule 19)
        if adx < self.ADX_TRENDING:
            return TrendRegime.RANGING

        # ADX > 25 — only TRENDING if EMAs are clearly separated
        if ema50 == 0:
            return TrendRegime.UNKNOWN

        ema_diff_pct = abs(ema20 - ema50) / ema50

        if ema_diff_pct <= self.EMA_FLAT_PCT:
            return TrendRegime.RANGING

        # ADX > 25 AND EMAs clearly separated -> TRENDING
        return TrendRegime.TRENDING

    def _classify_volatility(self, vix_value: float) -> VolatilityRegime:

        if vix_value is None or vix_value <= 0:
            return VolatilityRegime.UNKNOWN

        if vix_value > self.VIX_EXTREME:
            return VolatilityRegime.EXTREME

        if vix_value > self.VIX_HIGH:
            return VolatilityRegime.HIGH

        return VolatilityRegime.NORMAL