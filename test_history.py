from market.historical import get_history
from market.candle_utils import parse_candles
from strategy.orb import calculate_orb
from strategy.breakout import detect_breakout

from market.instruments import get_nifty_index

instrument = get_nifty_index()

response = get_history(instrument)

candles = parse_candles(response)

orb = calculate_orb(candles)

breakout = detect_breakout(candles, orb)

print("========== ORB ==========")
print(f"High : {orb['high']}")
print(f"Low  : {orb['low']}")

print("\n========== BREAKOUT ==========")
print(breakout)