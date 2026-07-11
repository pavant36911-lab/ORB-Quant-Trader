import upstox_client

from market.client import api_client

print("\nTesting Full Market Quote...\n")

api = upstox_client.MarketQuoteApi(api_client)

response = api.get_full_market_quote(
    symbol="NSE_INDEX|Nifty 50",
    api_version="2.0",
)

print(type(response))
print()
print(response.to_dict())