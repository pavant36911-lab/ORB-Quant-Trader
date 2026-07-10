"""
Central registry of instruments used by QDE.

Responsibility:
    Provide one canonical place for instrument keys.

Not Responsible:
    - Downloading instruments
    - Resolving symbols
    - API communication
"""


# ============================================================
# NSE Indices
# ============================================================

NIFTY_50 = "NSE_INDEX|Nifty 50"

NIFTY_BANK = "NSE_INDEX|Nifty Bank"

NIFTY_FIN_SERVICE = "NSE_INDEX|Nifty Fin Service"

NIFTY_MIDCAP_SELECT = "NSE_INDEX|Nifty Midcap Select"


# ============================================================
# India VIX
# ============================================================

INDIA_VIX = "NSE_INDEX|India VIX"