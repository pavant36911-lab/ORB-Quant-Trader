from market.historical import get_historical_data

print("\nFetching Historical Data...\n")

response = get_historical_data(
    instrument_key="NSE_INDEX|Nifty 50",
    from_date="2026-07-09",
    to_date="2026-07-10",
)

print(type(response))
print()
print(response)