from evidence.evidence import (
    Evidence,
    EvidenceDirection,
    EvidenceStrength,
)


class MacroProvider:
    """
    Responsibility:
        Convert macro events into standardized evidence.
    """

    def evaluate(
        self,
        collected_data,
    ) -> Evidence:

        return Evidence(
            name="Macro",
            direction=EvidenceDirection.UNKNOWN,
            strength=EvidenceStrength.UNKNOWN,
            score=0.0,
            reason="Macro Provider not implemented.",
        )