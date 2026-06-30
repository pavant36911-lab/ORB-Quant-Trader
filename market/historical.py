import upstox_client
from config import ACCESS_TOKEN

configuration = upstox_client.Configuration()
configuration.access_token = ACCESS_TOKEN

client = upstox_client.ApiClient(configuration)

history_api = upstox_client.HistoryV3Api(client)

def get_nifty_history():
    response = history_api.get_historical_candle_data1(
        instrument_key="NSE_INDEX|Nifty 50",
        unit="minutes",
        interval="1",
        to_date="2026-06-29",
        from_date="2026-06-29"
    )
    return response