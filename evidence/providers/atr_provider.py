from evidence.evidence import (
    Evidence,
    EvidenceDirection,
    EvidenceStrength,
)


class ATRProvider:
    """
    Responsibility:
        Convert ATR into standardized evidence.

    Not Responsible:
        - ATR calculation
        - Decision making
    """

    def evaluate(
        self,
        indicator_snapshot,
    ) -> Evidence:

        atr = indicator_snapshot.atr

        # --------------------------------------------------
        # Direction
        # --------------------------------------------------

        direction = EvidenceDirection.NEUTRAL

        # --------------------------------------------------
        # Strength
        # --------------------------------------------------

        if atr < 20:
            strength = EvidenceStrength.WEAK

        elif atr < 50:
            strength = EvidenceStrength.MODERATE

        else:
            strength = EvidenceStrength.STRONG

        # --------------------------------------------------
        # Reason
        # --------------------------------------------------

        reason = f"ATR={atr:.2f}"

        return Evidence(
            name="ATR",
            direction=direction,
            strength=strength,
            score=round(atr, 2),
            reason=reason,
        )