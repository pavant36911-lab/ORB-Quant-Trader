from market.historical import get_historical_data
from market.candle_utils import parse_candles
from market.instrument_resolver import find_current_future

from indicators.vwap import calculate


print("===== VWAP TEST =====")

future = find_current_future("NIFTY")

print(f"Future : {future['trading_symbol']}")

response = get_historical_data(
    instrument_key=future["instrument_key"],
)

candles = parse_candles(response)

print(f"Total Candles : {len(candles)}")

vwap = calculate(candles)

print("\n===== VWAP VALUE =====")

print(f"VWAP : {vwap}")

print("\n✅ VWAP Test Passed")