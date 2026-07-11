from evidence.evidence import (
    Evidence,
    EvidenceDirection,
    EvidenceStrength,
)


class InstitutionalProvider:
    """
    Responsibility:
        Convert FII/DII activity into standardized evidence.
    """

    def evaluate(
        self,
        collected_data,
    ) -> Evidence:

        return Evidence(
            name="Institutional",
            direction=EvidenceDirection.UNKNOWN,
            strength=EvidenceStrength.UNKNOWN,
            score=0.0,
            reason="Institutional Provider not implemented.",
        )