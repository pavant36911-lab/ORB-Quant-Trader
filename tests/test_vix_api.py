from market.market_quote import get_market_quote

# India VIX instrument key
INDIA_VIX = "NSE_INDEX|India VIX"

print("\nTesting India VIX API...\n")

response = get_market_quote(INDIA_VIX)

print(response)