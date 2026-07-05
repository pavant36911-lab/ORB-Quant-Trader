from market.historical import get_history
from market.candle_utils import parse_candles
from market.instruments import get_nifty_index

from indicators.atr import generate_signal


print("===== ATR TEST =====")

# Get Instrument
instrument = get_nifty_index()

# Download Historical Data
response = get_history(instrument)

# Parse Candles
candles = parse_candles(response)

print(f"Total Candles : {len(candles)}")

# Generate ATR Signal
result = generate_signal(candles)

print("\n===== ATR SIGNAL =====")

print(f"Direction   : {result['direction']}")
print(f"Strength    : {result['strength']}")

print(f"ATR         : {result['values']['atr']}")
print(f"ATR %       : {result['values']['atr_percent']}")
print(f"Price       : {result['values']['current_price']}")
print(f"Period      : {result['values']['period']}")