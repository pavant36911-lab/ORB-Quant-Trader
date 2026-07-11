from evidence.evidence import (
    Evidence,
    EvidenceDirection,
    EvidenceStrength,
)


class MACDProvider:
    """
    Responsibility:
        Convert MACD values into standardized evidence.

    Not Responsible:
        - MACD calculation
        - Decision making
    """

    def evaluate(
        self,
        indicator_snapshot,
    ) -> Evidence:

        macd = indicator_snapshot.macd
        signal = indicator_snapshot.macd_signal
        histogram = indicator_snapshot.macd_histogram

        # --------------------------------------------------
        # Direction
        # --------------------------------------------------

        if macd > signal:
            direction = EvidenceDirection.BULLISH

        elif macd < signal:
            direction = EvidenceDirection.BEARISH

        else:
            direction = EvidenceDirection.NEUTRAL

        # --------------------------------------------------
        # Strength
        # --------------------------------------------------

        score = abs(histogram)

        if score < 0.10:
            strength = EvidenceStrength.WEAK

        elif score < 0.30:
            strength = EvidenceStrength.MODERATE

        else:
            strength = EvidenceStrength.STRONG

        # --------------------------------------------------
        # Reason
        # --------------------------------------------------

        reason = (
            f"MACD={macd:.2f}, "
            f"Signal={signal:.2f}, "
            f"Histogram={histogram:.2f}"
        )

        return Evidence(
            name="MACD",
            direction=direction,
            strength=strength,
            score=round(score, 2),
            reason=reason,
        )