from evidence.evidence import (
    Evidence,
    EvidenceDirection,
    EvidenceStrength,
)


class VolumeProvider:
    """
    Responsibility:
        Convert Relative Volume (RVOL) into standardized evidence.

    Not Responsible:
        - Volume calculation
        - Decision making
    """

    def evaluate(
        self,
        indicator_snapshot,
    ) -> Evidence:

        current_volume = indicator_snapshot.current_volume
        average_volume = indicator_snapshot.average_volume
        rvol = indicator_snapshot.rvol

        # --------------------------------------------------
        # Direction
        # --------------------------------------------------

        direction = EvidenceDirection.NEUTRAL

        # --------------------------------------------------
        # Strength
        # --------------------------------------------------

        if rvol < 0.8:
            strength = EvidenceStrength.WEAK

        elif rvol < 1.2:
            strength = EvidenceStrength.MODERATE

        else:
            strength = EvidenceStrength.STRONG

        # --------------------------------------------------
        # Reason
        # --------------------------------------------------

        reason = (
            f"Current Volume={current_volume:.2f}, "
            f"Average Volume={average_volume:.2f}, "
            f"RVOL={rvol:.2f}"
        )

        return Evidence(
            name="Volume",
            direction=direction,
            strength=strength,
            score=round(rvol, 2),
            reason=reason,
        )