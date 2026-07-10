import upstox_client

from market.client import api_client


# Official Upstox Options API
options_api = upstox_client.OptionsApi(api_client)


def get_option_contracts(instrument_key):
    """
    Fetch all available option contracts for an instrument.

    Example:
        NIFTY 50
        BANKNIFTY
        FINNIFTY

    Returns:
        Upstox GetOptionContractResponse
    """

    return options_api.get_option_contracts(
        instrument_key=instrument_key
    )


def get_option_chain(
    instrument_key,
    expiry_date,
):
    """
    Fetch complete Put/Call option chain
    for a given expiry.

    Args:
        instrument_key : Upstox Instrument Key
        expiry_date    : YYYY-MM-DD

    Returns:
        Upstox GetOptionChainResponse
    """

    return options_api.get_put_call_option_chain(
        instrument_key=instrument_key,
        expiry_date=expiry_date,
    )