from market.instrument_resolver import find_current_future
from market.historical import get_history

from indicators.vwap import generate_signal


print("===== VWAP TEST =====")

# Get Current NIFTY Future
future = find_current_future("NIFTY")

print(f"Trading Symbol : {future['trading_symbol']}")

# Download Historical Data
response = get_history(future["instrument_key"])

candles = response.data.candles

print(f"Total Candles : {len(candles)}")

# Generate VWAP Signal
result = generate_signal(candles)

print("\n===== VWAP SIGNAL =====")

print(f"Direction : {result['direction']}")
print(f"Strength  : {result['strength']}")

print(f"VWAP      : {result['values']['vwap']}")
print(f"Price     : {result['values']['current_price']}")

print(f"Distance  : {result['values']['distance']}")
print(f"Distance% : {result['values']['distance_percent']}")