from market.instrument_resolver import find_current_future
from market.historical import get_history

future = find_current_future("NIFTY")

print("Trading Symbol :", future["trading_symbol"])

response = get_history(future["instrument_key"])

print("History downloaded successfully!")

print(response)