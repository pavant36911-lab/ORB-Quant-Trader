from enum import Enum, auto


class PCRBias(Enum):
    """
    Market sentiment derived from Put-Call Ratio.
    """

    STRONG_BULL = auto()
    MILD_BULL = auto()
    NEUTRAL = auto()
    MILD_BEAR = auto()
    STRONG_BEAR = auto()
    UNKNOWN = auto()


class InstitutionalBias(Enum):
    """
    Institutional market sentiment.
    """

    BULLISH = auto()
    NEUTRAL = auto()
    BEARISH = auto()
    UNKNOWN = auto()


class GlobalBias(Enum):
    """
    Global market sentiment.
    """

    BULLISH = auto()
    NEUTRAL = auto()
    BEARISH = auto()
    UNKNOWN = auto()


class MarketBiasContext:
    """
    Market Bias Context

    Responsibility:
        Describe the directional market sentiment.

    This class DOES NOT calculate anything.

    It is simply an immutable snapshot of
    current market bias.
    """

    def __init__(
        self,
        pcr: PCRBias,
        institutional: InstitutionalBias,
        global_bias: GlobalBias,
    ):
        self.pcr = pcr
        self.institutional = institutional
        self.global_bias = global_bias

    # ----------------------------------
    # PCR Bias
    # ----------------------------------

    def is_pcr_bullish(self):
        return self.pcr in (
            PCRBias.STRONG_BULL,
            PCRBias.MILD_BULL,
        )

    def is_pcr_bearish(self):
        return self.pcr in (
            PCRBias.STRONG_BEAR,
            PCRBias.MILD_BEAR,
        )

    def is_pcr_neutral(self):
        return self.pcr == PCRBias.NEUTRAL

    # ----------------------------------
    # Institutional Bias
    # ----------------------------------

    def is_institutional_bullish(self):
        return self.institutional == InstitutionalBias.BULLISH

    def is_institutional_bearish(self):
        return self.institutional == InstitutionalBias.BEARISH

    def is_institutional_neutral(self):
        return self.institutional == InstitutionalBias.NEUTRAL

    # ----------------------------------
    # Global Bias
    # ----------------------------------

    def is_global_bullish(self):
        return self.global_bias == GlobalBias.BULLISH

    def is_global_bearish(self):
        return self.global_bias == GlobalBias.BEARISH

    def is_global_neutral(self):
        return self.global_bias == GlobalBias.NEUTRAL

    def __repr__(self):
        return (
            "MarketBiasContext("
            f"pcr={self.pcr.name}, "
            f"institutional={self.institutional.name}, "
            f"global={self.global_bias.name})"
        )


class MarketBiasClassifier:
    """
    Converts Evidence Classification
    into MarketBiasContext.

    Classification logic will be implemented
    after Market Data Architecture is completed.
    """

    def classify(self):
        raise NotImplementedError(
            "Market Bias classification will be implemented later."
        )