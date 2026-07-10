from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class MacroEvent:
    """
    Represents one macro-economic event.

    Responsibility:
        Store immutable raw macro-economic event data.

    Not Responsible:
        - Impact analysis
        - Decision making
        - Market interpretation
    """

    event: str

    country: str

    event_time: datetime

    actual: str | None

    forecast: str | None

    previous: str | None

    importance: str


@dataclass(frozen=True)
class MacroSnapshot:
    """
    Immutable snapshot of macro-economic events.

    Responsibility:
        Represent all macro events known
        during one collection cycle.

    Not Responsible:
        - Economic analysis
        - Impact scoring
        - Trading decisions
    """

    timestamp: datetime

    events: tuple[MacroEvent, ...]