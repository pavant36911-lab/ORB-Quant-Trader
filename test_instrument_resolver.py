from market.instrument_resolver import find_current_future

print("===== CURRENT NIFTY FUTURE =====\n")

future = find_current_future("NIFTY")

print(f"Trading Symbol : {future['trading_symbol']}")
print(f"Instrument Key : {future['instrument_key']}")
print(f"Expiry         : {future['expiry']}")