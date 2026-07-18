from market.instruments import (
    NIFTY_50,
    NIFTY_BANK,
    NIFTY_FIN_SERVICE,
    NIFTY_MIDCAP_SELECT,
    INDIA_VIX,
)

print("\nTesting Instrument Registry...\n")

assert NIFTY_50 == "NSE_INDEX|Nifty 50"
assert NIFTY_BANK == "NSE_INDEX|Nifty Bank"
assert NIFTY_FIN_SERVICE == "NSE_INDEX|Nifty Fin Service"
assert NIFTY_MIDCAP_SELECT == "NSE_INDEX|Nifty Midcap Select"
assert INDIA_VIX == "NSE_INDEX|India VIX"

print("\n✅ Instrument Registry Test Passed")