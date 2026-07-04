from market.instrument_resolver import find_current_future
from market.historical import get_history
from indicators.vwap import calculate_vwap

print("===== VWAP TEST =====")

# Get current Nifty Future
future = find_current_future("NIFTY")

print(f"Trading Symbol : {future['trading_symbol']}")

# Download historical candles
response = get_history(future["instrument_key"])

candles = response.data.candles

print(f"Total Candles : {len(candles)}")

# Calculate VWAP
result = calculate_vwap(candles)

print("\n===== VWAP RESULT =====")

print(f"Direction : {result['direction']}")
print(f"Strength  : {result['strength']}")
print(f"VWAP      : {result['values']['vwap']}")
print(f"Price     : {result['values']['current_price']}")
print(f"Distance  : {result['values']['distance']}")
print(f"Distance% : {result['values']['distance_percent']}")