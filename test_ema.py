from market.historical import get_nifty_history
from market.candle_utils import parse_candles
from indicators.ema import analyze_trend

print("Fetching historical data...")

response = get_nifty_history()

candles = parse_candles(response)

print(f"Total Candles: {len(candles)}")

result = analyze_trend(candles)

print("\n===== EMA RESULT =====")
print(f"EMA20 : {result['ema20']}")
print(f"EMA50 : {result['ema50']}")
print(f"Trend : {result['trend']}")