from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class OptionGreeks:
    """
    Greeks associated with one option contract.
    """

    iv: float
    delta: float
    gamma: float
    theta: float
    vega: float


@dataclass(frozen=True)
class OptionLeg:
    """
    Represents one option contract (Call or Put).

    Contains raw market data only.
    """

    instrument_key: str

    ltp: float

    volume: int

    oi: int

    previous_oi: int

    close_price: float

    bid_price: float
    bid_quantity: int

    ask_price: float
    ask_quantity: int

    greeks: OptionGreeks


@dataclass(frozen=True)
class OptionStrike:
    """
    Represents one strike containing
    both Call and Put contracts.
    """

    strike_price: float

    call: OptionLeg

    put: OptionLeg


@dataclass(frozen=True)
class OptionChainSnapshot:
    """
    Immutable snapshot of the complete
    option chain for one expiry.
    """

    timestamp: datetime

    instrument_key: str

    expiry: str

    spot_price: float

    pcr: float

    strikes: tuple[OptionStrike, ...]