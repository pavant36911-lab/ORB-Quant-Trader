from market.historical import get_history
from market.candle_utils import parse_candles
from market.instruments import get_nifty_index

from indicators.ema import analyze_trend


print("===== EMA TEST =====")

# Get Instrument
instrument = get_nifty_index()

# Download Historical Data
response = get_history(instrument)

# Parse Candles
candles = parse_candles(response)

print(f"Total Candles : {len(candles)}")

# Analyze EMA
result = analyze_trend(candles)

print("\n===== EMA RESULT =====")

print(f"Direction : {result['direction']}")
print(f"Strength  : {result['strength']}")

print(f"EMA20     : {result['values']['ema20']}")
print(f"EMA50     : {result['values']['ema50']}")

print(f"Difference: {result['values']['difference']}")