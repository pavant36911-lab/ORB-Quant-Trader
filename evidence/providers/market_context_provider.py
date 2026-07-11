from evidence.evidence import (
    Evidence,
    EvidenceDirection,
    EvidenceStrength,
)


class MarketContextProvider:
    """
    Responsibility:
        Convert overall market context into standardized evidence.
    """

    def evaluate(
        self,
        collected_data,
        indicator_snapshot,
    ) -> Evidence:

        return Evidence(
            name="Market Context",
            direction=EvidenceDirection.UNKNOWN,
            strength=EvidenceStrength.UNKNOWN,
            score=0.0,
            reason="Market Context Provider not implemented.",
        )