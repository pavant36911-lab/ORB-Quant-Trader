from datetime import date

from market.option_chain import (
    get_option_contracts,
    get_option_chain,
)
from market.instruments import NIFTY_50


print("\nTesting Option Contracts...\n")

contracts = get_option_contracts(NIFTY_50)
contracts_dict = contracts.to_dict()

assert contracts_dict["status"] == "success"

print("Contracts:", len(contracts_dict["data"]))

# --------------------------------------------------
# Find all unique expiry dates
# --------------------------------------------------

expiries = sorted(
    {
        contract["expiry"].date()
        for contract in contracts_dict["data"]
        if contract["expiry"].date() >= date.today()
    }
)

print("\nAvailable Expiries:")

for expiry in expiries:
    print(expiry)

nearest_expiry = expiries[0]

print("\nNearest Expiry:", nearest_expiry)

# --------------------------------------------------
# Fetch option chain
# --------------------------------------------------

chain = get_option_chain(
    instrument_key=NIFTY_50,
    expiry_date=nearest_expiry.strftime("%Y-%m-%d"),
)

chain_dict = chain.to_dict()

assert chain_dict["status"] == "success"

print("\nRows:", len(chain_dict["data"]))

assert len(chain_dict["data"]) > 0

print("\n✅ Option Chain API Test Passed")