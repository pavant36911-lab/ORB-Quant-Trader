from datetime import datetime

from market.market_quote import get_market_quote
from market.vix_snapshot import VIXSnapshot


class VIXCollector:
    """
    Collects the latest India VIX data
    and converts it into an immutable VIXSnapshot.
    """

    def collect(
        self,
        instrument_key: str,
    ) -> VIXSnapshot:
        """
        Collect latest India VIX.
        """

        response = get_market_quote(instrument_key)

        response_dict = response.to_dict()

        quote = next(iter(response_dict["data"].values()))

        ohlc = quote["ohlc"]

        timestamp = datetime.fromisoformat(
            quote["timestamp"]
        )

        return VIXSnapshot(
            timestamp=timestamp,

            instrument_key=quote["instrument_token"],

            value=quote["last_price"],

            open=ohlc["open"],

            high=ohlc["high"],

            low=ohlc["low"],

            close=ohlc["close"],

            net_change=quote["net_change"],
        )