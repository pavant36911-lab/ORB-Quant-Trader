from dataclasses import dataclass


@dataclass(frozen=True)
class CollectionRequest:
    """
    Immutable request describing one market collection cycle.

    Responsibility:
        Hold all parameters required for data collection.

    Not Responsible:
        - Validation
        - Collection
        - Scheduling
        - Decision making
    """

    instrument_key: str

    interval: str

    option_expiry: str

    lookback_days: int = 20

    news_lookback_minutes: int = 60