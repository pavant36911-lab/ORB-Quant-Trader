import upstox_client

from market.client import api_client
from market.instruments import NIFTY_50

print("\nTesting Put Call Option Chain...\n")

api = upstox_client.OptionsApi(api_client)

response = api.get_put_call_option_chain(
    instrument_key=NIFTY_50,
    expiry_date="2026-07-14",
)

print(type(response))

print()

data = response.to_dict()

print("Status:", data["status"])
print("Rows:", len(data["data"]))

if data["data"]:
    print("\nFirst Row:\n")
    print(data["data"][0])