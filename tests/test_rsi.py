from market.historical import get_historical_data
from market.candle_utils import parse_candles
from market.instruments import NIFTY_50

from indicators.rsi import calculate


print("===== RSI TEST =====")

response = get_historical_data(
    instrument_key=NIFTY_50,
)

candles = parse_candles(response)

print(f"Total Candles : {len(candles)}")

rsi = calculate(candles)

print("\n===== RSI VALUE =====")

print(f"RSI : {rsi}")

print("\n✅ RSI Test Passed")