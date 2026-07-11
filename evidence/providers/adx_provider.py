from evidence.evidence import (
    Evidence,
    EvidenceDirection,
    EvidenceStrength,
)


class ADXProvider:
    """
    Responsibility:
        Convert ADX values into standardized evidence.

    Not Responsible:
        - ADX calculation
        - Decision making
    """

    def evaluate(
        self,
        indicator_snapshot,
    ) -> Evidence:

        adx = indicator_snapshot.adx
        plus_di = indicator_snapshot.plus_di
        minus_di = indicator_snapshot.minus_di

        # --------------------------------------------------
        # Direction
        # --------------------------------------------------

        if plus_di > minus_di:
            direction = EvidenceDirection.BULLISH

        elif minus_di > plus_di:
            direction = EvidenceDirection.BEARISH

        else:
            direction = EvidenceDirection.NEUTRAL

        # --------------------------------------------------
        # Strength
        # --------------------------------------------------

        if adx < 20:
            strength = EvidenceStrength.WEAK

        elif adx < 25:
            strength = EvidenceStrength.MODERATE

        else:
            strength = EvidenceStrength.STRONG

        # --------------------------------------------------
        # Reason
        # --------------------------------------------------

        reason = (
            f"ADX={adx:.2f}, "
            f"+DI={plus_di:.2f}, "
            f"-DI={minus_di:.2f}"
        )

        return Evidence(
            name="ADX",
            direction=direction,
            strength=strength,
            score=round(adx, 2),
            reason=reason,
        )