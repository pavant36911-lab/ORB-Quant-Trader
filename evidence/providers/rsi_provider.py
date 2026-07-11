from evidence.evidence import (
    Evidence,
    EvidenceDirection,
    EvidenceStrength,
)


class RSIProvider:
    """
    Responsibility:
        Convert RSI into standardized evidence.

    Not Responsible:
        - RSI calculation
        - Decision making
    """

    def evaluate(
        self,
        indicator_snapshot,
    ) -> Evidence:

        rsi = indicator_snapshot.rsi

        # --------------------------------------------------
        # Direction
        # --------------------------------------------------

        if rsi >= 70:
            direction = EvidenceDirection.BEARISH

        elif rsi >= 60:
            direction = EvidenceDirection.BULLISH

        elif rsi >= 40:
            direction = EvidenceDirection.NEUTRAL

        elif rsi >= 30:
            direction = EvidenceDirection.BEARISH

        else:
            direction = EvidenceDirection.BULLISH

        # --------------------------------------------------
        # Strength
        # --------------------------------------------------

        score = abs(rsi - 50)

        if score < 5:
            strength = EvidenceStrength.WEAK

        elif score < 15:
            strength = EvidenceStrength.MODERATE

        else:
            strength = EvidenceStrength.STRONG

        # --------------------------------------------------
        # Reason
        # --------------------------------------------------

        reason = f"RSI={rsi:.2f}"

        return Evidence(
            name="RSI",
            direction=direction,
            strength=strength,
            score=round(score, 2),
            reason=reason,
        )