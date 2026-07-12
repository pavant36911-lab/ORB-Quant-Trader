from dataclasses import dataclass
from enum import Enum, auto


# ============================================================
# Decision Direction
# ============================================================

class DecisionDirection(Enum):
    """
    Final directional decision produced by QDE.
    """

    BUY_CALL = auto()
    BUY_PUT = auto()
    NO_TRADE = auto()


# ============================================================
# Decision Action
# ============================================================

class DecisionAction(Enum):
    """
    Action requested from the execution engine.
    """

    ENTER = auto()
    EXIT = auto()
    HOLD = auto()
    TRAIL = auto()
    NONE = auto()


# ============================================================
# Trade Permission
# ============================================================

class TradePermission(Enum):
    """
    Whether trading is currently allowed.
    """

    ALLOW = auto()
    BLOCK = auto()


# ============================================================
# Risk Level
# ============================================================

class RiskLevel(Enum):
    """
    Overall trading risk.
    """

    LOW = auto()
    MEDIUM = auto()
    HIGH = auto()


# ============================================================
# Gate Result
# ============================================================

@dataclass(frozen=True)
class GateResult:
    """
    Result of a gate rule.
    """

    name: str

    passed: bool

    reason: str


# ============================================================
# Evidence Result
# ============================================================

@dataclass(frozen=True)
class EvidenceResult:
    """
    Contribution of one rule to confidence.
    """

    name: str

    bull_score: float

    bear_score: float

    reason: str