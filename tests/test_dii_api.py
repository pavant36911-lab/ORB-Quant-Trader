import upstox_client

from market.client import api_client


print("\nTesting DII API...\n")

api = upstox_client.MarketApi(api_client)

response = api.get_dii_data(
    data_type="NSE_EQ|CASH",
    interval="1D",
)

print(type(response))
print()
print(response.to_dict())