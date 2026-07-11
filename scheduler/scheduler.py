from collectors.collector_manager import CollectorManager

from market.collection_request import CollectionRequest
from market.collected_data import CollectedData


class Scheduler:
    """
    Executes one complete market data collection cycle.

    Responsibility:
        - Receive a CollectionRequest
        - Delegate to CollectorManager
        - Return CollectedData

    Not Responsible:
        - Infinite loops
        - Time scheduling
        - Threading
        - Trading decisions
        - Order execution
    """

    def __init__(
        self,
        collector_manager: CollectorManager,
    ):
        self._collector_manager = collector_manager

    def run(
        self,
        request: CollectionRequest,
    ) -> CollectedData:
        """
        Execute one collection cycle.
        """

        return self._collector_manager.collect(request)