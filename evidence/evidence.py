from dataclasses import dataclass
from enum import Enum, auto


class EvidenceDirection(Enum):
    """
    Market direction indicated by one evidence provider.
    """

    BULLISH = auto()
    BEARISH = auto()
    NEUTRAL = auto()
    UNKNOWN = auto()


class EvidenceStrength(Enum):
    """
    Confidence of one evidence provider.
    """

    WEAK = auto()
    MODERATE = auto()
    STRONG = auto()
    UNKNOWN = auto()


@dataclass(frozen=True)
class Evidence:
    """
    Standard evidence produced by one provider.

    Responsibility:
        Represent one normalized evidence.

    Not Responsible:
        - Indicator calculation
        - Decision making
        - Trading execution
    """

    name: str

    direction: EvidenceDirection

    strength: EvidenceStrength

    score: float

    reason: str