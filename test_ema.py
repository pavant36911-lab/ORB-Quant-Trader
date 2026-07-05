from market.historical import get_history
from market.candle_utils import parse_candles
from market.instruments import get_nifty_index

from indicators.ema import generate_signal


print("===== EMA TEST =====")

# Get Instrument
instrument = get_nifty_index()

# Download Historical Data
response = get_history(instrument)

# Parse Candles
candles = parse_candles(response)

print(f"Total Candles : {len(candles)}")

# Generate EMA Signal
result = generate_signal(candles)

print("\n===== EMA SIGNAL =====")

print(f"Direction : {result['direction']}")
print(f"Strength  : {result['strength']}")

print(f"EMA20     : {result['values']['ema20']}")
print(f"EMA50     : {result['values']['ema50']}")

print(f"Difference: {result['values']['difference']}")