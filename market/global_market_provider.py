from abc import ABC, abstractmethod

from market.global_market_snapshot import GlobalMarketIndex


class GlobalMarketProvider(ABC):
    """
    Abstract provider for global market data.

    Responsibility:
        Fetch raw global market indices and return
        domain GlobalMarketIndex objects.

    Not Responsible:
        - Market interpretation
        - Trading decisions
        - Snapshot creation
    """

    @property
    @abstractmethod
    def source_name(self) -> str:
        """Provider name."""
        pass

    @abstractmethod
    def collect(
        self,
    ) -> list[GlobalMarketIndex]:
        """
        Collect global market indices.
        """
        pass