import upstox_client
from config import ACCESS_TOKEN

# Configure API
configuration = upstox_client.Configuration()
configuration.access_token = ACCESS_TOKEN

client = upstox_client.ApiClient(configuration)

# History API
history_api = upstox_client.HistoryV3Api(client)


def get_historical_data(
    instrument_key,
    from_date="2026-06-29",
    to_date="2026-06-29",
    unit="minutes",
    interval="1"
):
    """
    Fetch historical candle data.

    Args:
        instrument_key : Upstox instrument key
        from_date      : Start date (YYYY-MM-DD)
        to_date        : End date (YYYY-MM-DD)
        unit           : minutes | hours | days | weeks | months
        interval       : Interval within the selected unit

    Returns:
        Upstox historical candle response.
    """

    response = history_api.get_historical_candle_data1(
        instrument_key=instrument_key,
        unit=unit,
        interval=interval,
        to_date=to_date,
        from_date=from_date
    )

    return response