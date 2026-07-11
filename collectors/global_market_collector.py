from datetime import datetime

from market.global_market_provider import GlobalMarketProvider
from market.global_market_snapshot import GlobalMarketSnapshot


class GlobalMarketCollector:
    """
    Collects global market data from any GlobalMarketProvider
    and converts it into an immutable GlobalMarketSnapshot.
    """

    def __init__(
        self,
        provider: GlobalMarketProvider,
    ):
        self._provider = provider

    def collect(
        self,
    ) -> GlobalMarketSnapshot:
        """
        Collect global market data.
        """

        indices = self._provider.collect()

        return GlobalMarketSnapshot(
            timestamp=datetime.now(),
            indices=tuple(indices),
        )