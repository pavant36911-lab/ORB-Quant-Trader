"""
Execution Result

Represents how a trade exited.
"""

from dataclasses import dataclass
from datetime import datetime

from backtesting.exit_reason import ExitReason


@dataclass(frozen=True)
class ExecutionResult:
    """
    Result of trade execution.
    """

    exit_time: datetime

    exit_price: float

    exit_reason: ExitReason

    exit_candle_index: int