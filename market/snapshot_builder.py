from market.market_snapshot import (
    MarketSnapshot,
    DataQuality,
)

from market.collected_data import CollectedData


class SnapshotBuilder:
    """
    Builds an immutable MarketSnapshot
    from collected market data.
    """

    def build(
        self,
        collected_data: CollectedData,
        data_quality=DataQuality.COMPLETE,
    ) -> MarketSnapshot:
        """
        Build one MarketSnapshot from CollectedData.
        """

        return MarketSnapshot(
            timestamp=collected_data.price.timestamp,
            live_price=collected_data.price.last_price,

            # Historical data
            historical_candles=collected_data.historical,

            # Not implemented yet
            option_chain=None,
            open_interest=None,

            # Live price information
            volume=collected_data.price.volume,

            # Future collectors
            pcr=None,
            india_vix=None,
            global_markets=None,
            institutional_data=None,
            macro_events=None,

            data_quality=data_quality,
        )