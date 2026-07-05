from market.historical import get_history
from market.candle_utils import parse_candles
from market.instruments import get_nifty_index

from indicators.rsi import generate_signal


print("===== RSI TEST =====")

# Get Instrument
instrument = get_nifty_index()

# Download Historical Data
response = get_history(instrument)

# Parse Candles
candles = parse_candles(response)

print(f"Total Candles : {len(candles)}")

# Generate RSI Signal
result = generate_signal(candles)

print("\n===== RSI SIGNAL =====")

print(f"Direction : {result['direction']}")
print(f"Strength  : {result['strength']}")

print(f"RSI        : {result['values']['rsi']}")
print(f"Period     : {result['values']['period']}")