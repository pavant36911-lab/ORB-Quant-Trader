from market.historical import get_historical_data
from market.candle_utils import parse_candles
from market.instruments import NIFTY_50

from indicators.atr import calculate


print("===== ATR TEST =====")

response = get_historical_data(
    instrument_key=NIFTY_50,
)

candles = parse_candles(response)

print(f"Total Candles : {len(candles)}")

atr = calculate(candles)

print("\n===== ATR VALUE =====")

print(f"ATR : {atr}")

print("\n✅ ATR Test Passed")