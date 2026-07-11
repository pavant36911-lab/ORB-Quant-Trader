from dataclasses import FrozenInstanceError

from market.collection_request import CollectionRequest


print("\nTesting CollectionRequest...\n")

request = CollectionRequest(
    instrument_key="NSE_INDEX|Nifty 50",
    interval="1minute",
    option_expiry="2026-07-14",
)

print(request)

assert request.instrument_key == "NSE_INDEX|Nifty 50"
assert request.interval == "1minute"
assert request.option_expiry == "2026-07-14"

assert request.lookback_days == 20
assert request.news_lookback_minutes == 60

try:
    request.instrument_key = "NSE_INDEX|Bank Nifty"
except FrozenInstanceError:
    print("\n✅ CollectionRequest is immutable")

print("\n✅ CollectionRequest Test Passed")