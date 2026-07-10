from market.instruments import *

print("\nTesting Instrument Registry...\n")

print("NIFTY 50        :", NIFTY_50)
print("BANK NIFTY      :", NIFTY_BANK)
print("FIN NIFTY       :", NIFTY_FIN_SERVICE)
print("MIDCAP SELECT   :", NIFTY_MIDCAP_SELECT)
print("INDIA VIX       :", INDIA_VIX)

assert NIFTY_50 == "NSE_INDEX|Nifty 50"
assert INDIA_VIX == "NSE_INDEX|India VIX"

print("\n✅ Instrument Registry Test Passed")