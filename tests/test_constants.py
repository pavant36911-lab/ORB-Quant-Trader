"""
Shared constants used by the QDE test suite.

Responsibility:
    Provide one canonical place for all test values.

Not Responsible:
    - Building objects
    - Assertions
    - Printing
"""

from datetime import datetime


# ============================================================
# General
# ============================================================

DEFAULT_TIMESTAMP = datetime(2026, 7, 30, 9, 30)

DEFAULT_SYMBOL = "NSE_INDEX|Nifty 50"


# ============================================================
# Market Prices
# ============================================================

DEFAULT_OPEN = 24250.0

DEFAULT_HIGH = 24320.0

DEFAULT_LOW = 24240.0

DEFAULT_CLOSE = 24300.0

DEFAULT_LAST_PRICE = 24300.0


# ============================================================
# Volume
# ============================================================

DEFAULT_VOLUME = 1000.0

DEFAULT_CANDLE_COUNT = 60


# ============================================================
# India VIX
# ============================================================

DEFAULT_VIX = 12.5


# ============================================================
# Option Chain
# ============================================================

DEFAULT_PCR = 1.10

DEFAULT_EXPIRY = "2026-07-30"


# ============================================================
# Historical Data
# ============================================================

DEFAULT_PRICE_INCREMENT = 5.0

DEFAULT_HIGH_OFFSET = 20.0

DEFAULT_LOW_OFFSET = 20.0