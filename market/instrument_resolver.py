import os
import gzip
import json
from pathlib import Path

DATA_FOLDER = Path("data/instruments")


def get_latest_instrument_file():
    """
    Returns the latest downloaded Instrument Master file.
    """

    files = list(DATA_FOLDER.glob("*.json.gz"))

    if not files:
        raise FileNotFoundError(
            "No Instrument Master found. Run instrument_downloader first."
        )

    return max(files, key=os.path.getmtime)


def load_instrument_master():
    """
    Loads the latest Instrument Master JSON.
    """

    latest_file = get_latest_instrument_file()

    with gzip.open(latest_file, "rt", encoding="utf-8") as f:
        instruments = json.load(f)

    return instruments


def find_current_future(symbol):
    """
    Returns the nearest expiry FUT instrument for the given symbol.
    """

    instruments = load_instrument_master()

    futures = []

    for instrument in instruments:

        if (
            instrument.get("segment") == "NSE_FO"
            and instrument.get("instrument_type") == "FUT"
            and instrument.get("underlying_symbol") == symbol
        ):
            futures.append(instrument)

    if not futures:
        raise Exception(f"No futures found for {symbol}")

    futures.sort(key=lambda x: x["expiry"])

    return futures[0]