from collectors.collector_manager import CollectorManager

from market.collection_request import CollectionRequest
from market.collected_data import CollectedData


class Scheduler:
    """
    Executes one market data collection cycle.

    Responsibility:
        - Accept a CollectionRequest
        - Delegate collection to CollectorManager
        - Return CollectedData

    Not Responsible:
        - Timing
        - Infinite loops
        - Threading
        - Strategy execution
        - Decision making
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