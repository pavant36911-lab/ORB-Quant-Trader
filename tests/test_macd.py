from market.historical import get_history
from market.candle_utils import parse_candles
from market.instruments import get_nifty_index

from indicators.macd import generate_signal


print("===== MACD TEST =====")

# Get Instrument
instrument = get_nifty_index()

# Download Historical Data
response = get_history(instrument)

# Parse Candles
candles = parse_candles(response)

print(f"Total Candles : {len(candles)}")

# Generate Signal
result = generate_signal(candles)

print("\n===== MACD SIGNAL =====")

print(f"Direction          : {result['direction']}")
print(f"Strength           : {result['strength']}")

print(f"MACD               : {result['values']['macd']}")
print(f"Signal             : {result['values']['signal']}")
print(f"Histogram          : {result['values']['histogram']}")

print(f"Raw Strength       : {result['values']['raw_strength']}")
print(f"ATR                : {result['values']['atr']}")

print(f"Fast EMA Period    : {result['values']['fast_period']}")
print(f"Slow EMA Period    : {result['values']['slow_period']}")
print(f"Signal EMA Period  : {result['values']['signal_period']}")