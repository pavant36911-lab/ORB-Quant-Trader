from evidence.evidence import (
    Evidence,
    EvidenceDirection,
    EvidenceStrength,
)


class GlobalMarketProvider:
    """
    Responsibility:
        Convert global market data into standardized evidence.
    """

    def evaluate(
        self,
        collected_data,
    ) -> Evidence:

        return Evidence(
            name="Global Market",
            direction=EvidenceDirection.UNKNOWN,
            strength=EvidenceStrength.UNKNOWN,
            score=0.0,
            reason="Global Market Provider not implemented.",
        )