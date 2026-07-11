import upstox_client

from market.client import api_client


print("\nTesting News API...\n")

api = upstox_client.NewsApi(api_client)

response = api.get_news(
    category="instrument_keys",
    instrument_keys="NSE_INDEX|Nifty 50",
    page_number=1,
    page_size=5,
)

print(type(response))
print()
print(response.to_dict())