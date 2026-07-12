"""
Risk Engine Enums

Responsibility
--------------
Common enums used by the Risk Engine.
"""

from enum import Enum, auto


# ============================================================
# Risk Status
# ============================================================

class RiskStatus(Enum):
    """
    Overall risk evaluation status.
    """

    READY = auto()

    INVALID = auto()


# ============================================================
# Trade Permission
# ============================================================

class TradePermission(Enum):
    """
    Whether trading is allowed after
    risk validation.
    """

    ALLOW = auto()

    BLOCK = auto()