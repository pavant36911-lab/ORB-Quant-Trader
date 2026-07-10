from market.market_quote import get_market_quote

print("\nFetching NIFTY 50 Quote...\n")

response = get_market_quote("NSE_INDEX|Nifty 50")

assert response.status == "success"

quote = response.data["NSE_INDEX:Nifty 50"]

assert quote.last_price is not None
assert quote.timestamp is not None

print(f"LTP       : {quote.last_price}")
print(f"Timestamp : {quote.timestamp}")

print("\n✅ Market Quote Test Passed")