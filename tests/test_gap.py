from market.instrument_resolver import find_current_future
from market.historical import get_history

from market_context.gap import generate_context


print("===== GAP CONTEXT TEST =====")

# Get Current NIFTY Future
future = find_current_future("NIFTY")

print(f"Trading Symbol : {future['trading_symbol']}")

# Download Daily Historical Data
response = get_history(
    instrument_key=future["instrument_key"],
    unit="days",
    interval="1",
    from_date="2026-07-01",
    to_date="2026-07-06"
)

daily_candles = response.data.candles

print(f"Total Daily Candles : {len(daily_candles)}")

# Generate Market Context
result = generate_context(daily_candles)

print("\n===== GAP CONTEXT =====")

print(f"State          : {result['state']}")
print(f"Category       : {result['category']}")

print(f"Previous Close : {result['values']['previous_close']}")
print(f"Today's Open   : {result['values']['today_open']}")

print(f"Gap Points     : {result['values']['gap_points']}")
print(f"Gap %          : {result['values']['gap_percent']}")