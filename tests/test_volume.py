from market.historical import get_historical_data
from market.candle_utils import parse_candles
from market.instrument_resolver import find_current_future

from indicators.volume import calculate


print("===== VOLUME TEST =====")

future = find_current_future("NIFTY")

print(f"Future : {future['trading_symbol']}")

response = get_historical_data(
    instrument_key=future["instrument_key"],
)

candles = parse_candles(response)

print(f"Total Candles : {len(candles)}")

current_volume, average_volume, rvol = calculate(candles)

print("\n===== VOLUME VALUES =====")

print(f"Current Volume : {current_volume}")
print(f"Average Volume : {average_volume}")
print(f"RVOL           : {rvol}")

print("\n✅ Volume Test Passed")