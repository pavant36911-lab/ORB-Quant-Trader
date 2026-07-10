from collectors.price_collector import PriceCollector
from collectors.historical_collector import HistoricalCollector

from market.collected_data import CollectedData


class CollectorManager:
    """
    Responsibility:
        Coordinate all collectors and return one
        CollectedData object.

    Not Responsible:
        - Validation
        - Snapshot creation
        - Scheduling
        - Decision making
    """

    def __init__(self):
        self.price_collector = PriceCollector()
        self.historical_collector = HistoricalCollector()

    def collect(
        self,
        instrument_key: str,
        from_date: str,
        to_date: str,
        unit: str = "minutes",
        interval: str = "1",
    ) -> CollectedData:
        """
        Collect all market data required for one
        collection cycle.
        """

        price = self.price_collector.get_latest_price(
            instrument_key
        )

        historical = self.historical_collector.get_historical_candles(
            instrument_key=instrument_key,
            from_date=from_date,
            to_date=to_date,
            unit=unit,
            interval=interval,
        )

        return CollectedData(
            price=price,
            historical=historical,
        )