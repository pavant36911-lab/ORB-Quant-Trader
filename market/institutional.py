import upstox_client

from market.client import api_client


market_api = upstox_client.MarketApi(api_client)


def get_fii_data(
    data_type="NSE_EQ|CASH",
    interval="1D",
):
    """
    Fetch FII activity data.
    """

    return market_api.get_fii_data(
        data_type=data_type,
        interval=interval,
    )


def get_dii_data(
    data_type="NSE_EQ|CASH",
    interval="1D",
):
    """
    Fetch DII activity data.
    """

    return market_api.get_dii_data(
        data_type=data_type,
        interval=interval,
    )