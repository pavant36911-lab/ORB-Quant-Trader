from market.global_market_provider import GlobalMarketProvider
from market.global_market_snapshot import GlobalMarketIndex


class DummyGlobalProvider(GlobalMarketProvider):
    """
    Dummy provider for testing.

    Always returns deterministic market data.
    """

    @property
    def source_name(self) -> str:
        return "dummy"

    def collect(self) -> list[GlobalMarketIndex]:

        return [
            GlobalMarketIndex(
                name="Dow Jones",
                last_price=45231.25,
                net_change=215.40,
                percent_change=0.48,
            ),
            GlobalMarketIndex(
                name="Nasdaq",
                last_price=20156.80,
                net_change=-82.15,
                percent_change=-0.41,
            ),
            GlobalMarketIndex(
                name="Nikkei 225",
                last_price=40122.90,
                net_change=126.70,
                percent_change=0.32,
            ),
        ]