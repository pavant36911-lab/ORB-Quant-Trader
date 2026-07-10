from datetime import datetime

from market.price_quote import PriceQuote


quote = PriceQuote(
    instrument_key="NSE_INDEX|Nifty 50",
    last_price=24206.90,
    timestamp=datetime.now(),
    open=24124.70,
    high=24228.45,
    low=24120.35,
    close=24206.90,
    net_change=244.10,
    volume=None,
)

print()
print(quote)