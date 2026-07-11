from market.global_market_provider import GlobalMarketProvider
from market.global_market_snapshot import GlobalMarketIndex


class CompositeGlobalProvider(GlobalMarketProvider):
    """
    Combines multiple global market providers.

    Responsibility:
        Aggregate market indices from multiple providers.

    Rules:
        - Provider order defines priority.
        - Duplicate indices are removed.
        - First provider wins.
    """

    def __init__(
        self,
        providers: list[GlobalMarketProvider],
    ):
        self._providers = providers

    @property
    def source_name(self) -> str:
        return "composite"

    def collect(self) -> list[GlobalMarketIndex]:

        collected: list[GlobalMarketIndex] = []
        seen: set[str] = set()

        for provider in self._providers:

            for index in provider.collect():

                if index.name in seen:
                    continue

                seen.add(index.name)
                collected.append(index)

        return collected