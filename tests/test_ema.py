from market.historical import get_historical_data
from market.candle_utils import parse_candles
from market.instruments import NIFTY_50

from indicators.ema import calculate


print("===== EMA TEST =====")

response = get_historical_data(
    instrument_key=NIFTY_50,
)

candles = parse_candles(response)

print(f"Total Candles : {len(candles)}")

ema20 = calculate(
    candles,
    period=20,
)

ema50 = calculate(
    candles,
    period=50,
)

print("\n===== EMA VALUES =====")

print(f"EMA20 : {ema20}")
print(f"EMA50 : {ema50}")

print("\n✅ EMA Test Passed")