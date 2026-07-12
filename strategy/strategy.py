"""
Strategy Definitions

Responsibility
--------------
Define common enumerations used throughout the Strategy Engine.

Not Responsible
---------------
- Trade planning
- Strategy implementation
- Risk management
- Order execution
"""

from enum import Enum, auto


class StrategyType(Enum):
    """
    Supported trading strategies.
    """

    ORB = auto()


class TradePlanStatus(Enum):
    """
    Result of strategy evaluation.
    """

    VALID = auto()

    INVALID = auto()


class ExitReason(Enum):
    """
    Reasons for exiting a trade.
    """

    TARGET_1 = auto()

    TARGET_2 = auto()

    STOP_LOSS = auto()

    TRAILING_STOP = auto()

    TIME_EXIT = auto()

    MANUAL = auto()

    UNKNOWN = auto()