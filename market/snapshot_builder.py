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
            # Timestamp
            timestamp=collected_data.price_quote.timestamp,

            # Core Market Data
            live_price=collected_data.price_quote.last_price,
            historical_candles=collected_data.historical_candles,
            option_chain=collected_data.option_chain,
            open_interest=None,
            volume=collected_data.price_quote.volume,

            # Market Metrics
            pcr=collected_data.option_chain.pcr,
            india_vix=collected_data.vix,

            # Market Bias Inputs
            global_markets=collected_data.global_market,
            institutional_data=collected_data.institutional,
            macro_events=collected_data.macro,

            # Metadata
            data_quality=data_quality,
        )