"""
Trade Exit Reasons.
"""

from enum import Enum, auto


class ExitReason(Enum):
    """
    Reason why the simulated trade was closed.
    """

    TARGET_1 = auto()

    TARGET_2 = auto()

    STOP_LOSS = auto()

    END_OF_DAY = auto()