from datetime import datetime

from market.market_quote import get_market_quote
from market.price_quote import PriceQuote


class PriceCollector:
    """
    Responsibility:
        Collect the latest market price and convert the
        Upstox response into a PriceQuote.

    Not Responsible:
        - Validation
        - Snapshot creation
        - Decision making
    """

    def collect(
        self,
        instrument_key: str,
    ) -> PriceQuote:
        """
        Collect the latest market price.
        """

        response = get_market_quote(instrument_key)

        quote = response.data[instrument_key.replace("|", ":")]

        return PriceQuote(
            instrument_key=quote.instrument_token,
            last_price=quote.last_price,
            timestamp=datetime.fromisoformat(quote.timestamp),
            open=quote.ohlc.open,
            high=quote.ohlc.high,
            low=quote.ohlc.low,
            close=quote.ohlc.close,
            net_change=quote.net_change,
            volume=quote.volume,
        )