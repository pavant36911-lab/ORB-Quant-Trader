from market.market_snapshot import (
    MarketSnapshot,
    DataQuality,
)


class SnapshotBuilder:
    """
    Builds an immutable MarketSnapshot
    from validated market data.
    """

    def build(
        self,
        timestamp,
        live_price,
        historical_candles,
        option_chain,
        open_interest,
        volume,
        pcr,
        india_vix,
        global_markets,
        institutional_data,
        macro_events,
        data_quality=DataQuality.COMPLETE,
    ):
        """
        Build and return one MarketSnapshot.
        """

        return MarketSnapshot(
            timestamp=timestamp,
            live_price=live_price,
            historical_candles=historical_candles,
            option_chain=option_chain,
            open_interest=open_interest,
            volume=volume,
            pcr=pcr,
            india_vix=india_vix,
            global_markets=global_markets,
            institutional_data=institutional_data,
            macro_events=macro_events,
            data_quality=data_quality,
        )