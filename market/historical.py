import upstox_client
from config import ACCESS_TOKEN

# Configure API
configuration = upstox_client.Configuration()
configuration.access_token = ACCESS_TOKEN

client = upstox_client.ApiClient(configuration)

# History API
history_api = upstox_client.HistoryV3Api(client)


def get_history(
    instrument_key,
    from_date="2026-06-29",
    to_date="2026-06-29",
    interval="1"
):
    """
    Fetch historical candle data for any instrument.
    """

    response = history_api.get_historical_candle_data1(
        instrument_key=instrument_key,
        unit="minutes",
        interval=interval,
        to_date=to_date,
        from_date=from_date
    )

    return response