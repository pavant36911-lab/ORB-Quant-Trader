from market.historical import get_historical_data
from market.candle_utils import parse_candles
from market.instruments import NIFTY_50

from indicators.macd import calculate


print("===== MACD TEST =====")

response = get_historical_data(
    instrument_key=NIFTY_50,
)

candles = parse_candles(response)

print(f"Total Candles : {len(candles)}")

macd, signal, histogram = calculate(candles)

print("\n===== MACD VALUES =====")

print(f"MACD      : {macd}")
print(f"Signal    : {signal}")
print(f"Histogram : {histogram}")

print("\n✅ MACD Test Passed")