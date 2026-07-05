from market.instrument_resolver import find_current_future
from market.historical import get_history

from indicators.volume import generate_signal


print("===== VOLUME TEST =====")

# Get Current NIFTY Future
future = find_current_future("NIFTY")

print(f"Trading Symbol : {future['trading_symbol']}")

# Download Historical Data
response = get_history(future["instrument_key"])

candles = response.data.candles

print(f"Total Candles : {len(candles)}")

# Generate Signal
result = generate_signal(candles)

print("\n===== VOLUME SIGNAL =====")

print(f"Direction      : {result['direction']}")
print(f"Strength       : {result['strength']}")

print(f"Current Volume : {result['values']['current_volume']}")
print(f"Average Volume : {result['values']['average_volume']}")
print(f"RVOL           : {result['values']['rvol']}")
print(f"Period         : {result['values']['period']}")