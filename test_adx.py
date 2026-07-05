from market.historical import get_history
from market.candle_utils import parse_candles
from market.instruments import get_nifty_index

from indicators.adx import generate_signal


print("===== ADX TEST =====")

# Get Instrument
instrument = get_nifty_index()

# Download Historical Data
response = get_history(instrument)

# Parse Candles
candles = parse_candles(response)

print(f"Total Candles : {len(candles)}")

# Generate Signal
result = generate_signal(candles)

print("\n===== ADX SIGNAL =====")

print(f"Direction : {result['direction']}")
print(f"Strength  : {result['strength']}")

print(f"ADX        : {result['values']['adx']}")
print(f"+DI        : {result['values']['plus_di']}")
print(f"-DI        : {result['values']['minus_di']}")
print(f"Period     : {result['values']['period']}")