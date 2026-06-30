import upstox_client
from config import ACCESS_TOKEN

configuration = upstox_client.Configuration()
configuration.access_token = ACCESS_TOKEN

api_client = upstox_client.ApiClient(configuration)

market_api = upstox_client.MarketQuoteApi(api_client)

try:
    response = market_api.get_full_market_quote(
        "NSE_INDEX|Nifty 50",
        "2.0"
    )

    print(response)

except Exception as e:
    print("Error:", e)