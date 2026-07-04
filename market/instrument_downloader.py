import os
import requests
from datetime import datetime

# Upstox Instrument Master URL
INSTRUMENT_MASTER_URL = (
    "https://assets.upstox.com/market-quote/instruments/exchange/NSE.json.gz"
)


def download_instrument_master():
    """
    Downloads the latest Instrument Master
    and stores it locally.
    """

    today = datetime.now().strftime("%Y-%m-%d")

    folder = "data/instruments"

    os.makedirs(folder, exist_ok=True)

    filename = os.path.join(folder, f"{today}.json.gz")

    print("Downloading Instrument Master...")

    response = requests.get(INSTRUMENT_MASTER_URL, timeout=30)

    response.raise_for_status()

    with open(filename, "wb") as file:
        file.write(response.content)

    print(f"Saved to: {filename}")

    return filename