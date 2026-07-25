from indicators.indicator_manager import IndicatorManager
from evidence.evidence_manager import EvidenceManager

from market.collected_data import CollectedData
from evidence.evidence_snapshot import EvidenceSnapshot


class MarketAnalysisPipeline:
    """
    Responsibility
    --------------
    Execute the complete market analysis pipeline.

    Pipeline
    --------
    CollectedData
            ↓
    IndicatorManager
            ↓
    IndicatorSnapshot
            ↓
    EvidenceManager
            ↓
    EvidenceSnapshot

    Not Responsible
    ----------------
    - Data collection
    - Decision making
    - Strategy
    - Risk
    - Execution
    """

    def __init__(
        self,
        indicator_manager: IndicatorManager,
        evidence_manager: EvidenceManager,
    ) -> None:

        self._indicator_manager = indicator_manager

        self._evidence_manager = evidence_manager

    def analyze(
        self,
        collected_data: CollectedData,
    ) -> EvidenceSnapshot:
        """
        Analyse one collected market snapshot.
        """

        indicator_snapshot = self._indicator_manager.calculate(
            collected_data=collected_data,
        )

        evidence_snapshot = self._evidence_manager.evaluate(
            collected_data=collected_data,
            indicator_snapshot=indicator_snapshot,
        )

        return evidence_snapshot