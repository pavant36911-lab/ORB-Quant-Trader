from evidence.evidence import (
    Evidence,
    EvidenceDirection,
    EvidenceStrength,
)


class NewsProvider:
    """
    Responsibility:
        Convert news into standardized evidence.
    """

    def evaluate(
        self,
        collected_data,
    ) -> Evidence:

        return Evidence(
            name="News",
            direction=EvidenceDirection.UNKNOWN,
            strength=EvidenceStrength.UNKNOWN,
            score=0.0,
            reason="News Provider not implemented.",
        )