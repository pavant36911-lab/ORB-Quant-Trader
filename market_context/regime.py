from enum import Enum, auto


class TrendRegime(Enum):
    """
    Primary market trend.
    """

    TRENDING = auto()
    RANGING = auto()
    UNKNOWN = auto()


class VolatilityRegime(Enum):
    """
    Current market volatility.
    """

    NORMAL = auto()
    HIGH = auto()
    EXTREME = auto()
    UNKNOWN = auto()


class EventRegime(Enum):
    """
    Special market events.
    """

    NONE = auto()
    EXPIRY = auto()
    MACRO_EVENT = auto()
    UNKNOWN = auto()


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
        trend: TrendRegime,
        volatility: VolatilityRegime,
        event: EventRegime,
    ):
        self.trend = trend
        self.volatility = volatility
        self.event = event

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
    Converts Evidence Classification
    into a RegimeContext.

    NOTE:
    Actual classification logic will be
    implemented after Market Bias Context
    is completed.
    """

    def classify(self):
        raise NotImplementedError(
            "Regime classification will be implemented later."
        )