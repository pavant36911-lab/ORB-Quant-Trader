from market.historical import get_historical_data
from market.candle_utils import parse_candles
from market.instruments import NIFTY_50

from indicators.adx import calculate


print("===== ADX TEST =====")

response = get_historical_data(
    instrument_key=NIFTY_50,
)

candles = parse_candles(response)

print(f"Total Candles : {len(candles)}")

adx, plus_di, minus_di = calculate(candles)

print("\n===== ADX VALUES =====")

print(f"ADX      : {adx}")
print(f"+DI      : {plus_di}")
print(f"-DI      : {minus_di}")

print("\n✅ ADX Test Passed")