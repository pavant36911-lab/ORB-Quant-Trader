import upstox_client

from market.client import api_client


market_api = upstox_client.MarketQuoteApi(api_client)


def get_market_quote(instrument_key):
    """
    Fetch the latest market quote for the given instrument.

    Responsibility:
        Call Upstox Market Quote API.

    Not Responsible:
        - Validation
        - Printing
        - Decision making
        - Snapshot creation
    """

    try:
        response = market_api.get_full_market_quote(
            instrument_key,
            "2.0",
        )

        return response

    except Exception as e:
        raise RuntimeError(
            f"Failed to fetch market quote: {e}"
        )