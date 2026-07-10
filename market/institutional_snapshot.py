from dataclasses import dataclass
from datetime import date, datetime


@dataclass(frozen=True)
class InstitutionalSnapshot:
    """
    Immutable snapshot of institutional activity.

    Responsibility:
        Represent raw FII/DII market participation.

    Not Responsible:
        - Interpretation
        - Bias calculation
        - Decision making
    """

    timestamp: datetime

    trading_date: date

    fii_buy: float
    fii_sell: float
    fii_net: float

    dii_buy: float
    dii_sell: float
    dii_net: float