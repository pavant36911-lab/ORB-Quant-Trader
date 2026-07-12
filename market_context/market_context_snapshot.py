from dataclasses import dataclass
from enum import Enum, auto


# ============================================================
# Session
# ============================================================

class SessionState(Enum):
    PRE_MARKET = auto()
    ORB_FORMING = auto()
    ENTRY_WINDOW = auto()
    POSITION_MANAGEMENT = auto()
    FORCE_EXIT = auto()
    CLOSED = auto()


# ============================================================
# Market Regime
# ============================================================

class MarketRegime(Enum):
    TRENDING = auto()
    RANGING = auto()
    UNKNOWN = auto()


# ============================================================
# ORB State
# ============================================================

class ORBState(Enum):
    NOT_FORMED = auto()
    FORMED = auto()
    BREAKOUT = auto()
    BREAKDOWN = auto()


# ============================================================
# Market Context Snapshot
# ============================================================

@dataclass(frozen=True)
class MarketContextSnapshot:
    """
    Immutable snapshot containing market facts.

    These are objective facts about the market.
    They are NOT trading opinions.
    """

    session: SessionState

    regime: MarketRegime

    orb_state: ORBState

    # ORB Levels
    orb_high: float

    orb_low: float

    gap_percent: float

    pcr: float

    oi_bias: float

    vix: float

    expiry_day: bool