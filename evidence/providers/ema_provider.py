from evidence.evidence import (
    Evidence,
    EvidenceDirection,
    EvidenceStrength,
)


class EMAProvider:
    """
    Responsibility:
        Convert EMA values into standardized evidence.

    Not Responsible:
        - EMA calculation
        - Decision making
    """

    def evaluate(
        self,
        indicator_snapshot,
    ) -> Evidence:

        ema20 = indicator_snapshot.ema20
        ema50 = indicator_snapshot.ema50

        difference = abs(ema20 - ema50)

        # --------------------------------------------------
        # Direction
        # --------------------------------------------------

        if ema20 > ema50:
            direction = EvidenceDirection.BULLISH

        elif ema20 < ema50:
            direction = EvidenceDirection.BEARISH

        else:
            direction = EvidenceDirection.NEUTRAL

        # --------------------------------------------------
        # Strength
        # --------------------------------------------------

        if difference < 5:
            strength = EvidenceStrength.WEAK

        elif difference < 20:
            strength = EvidenceStrength.MODERATE

        else:
            strength = EvidenceStrength.STRONG

        # --------------------------------------------------
        # Reason
        # --------------------------------------------------

        reason = (
            f"EMA20={ema20:.2f}, "
            f"EMA50={ema50:.2f}, "
            f"Difference={difference:.2f}"
        )

        return Evidence(
            name="EMA",
            direction=direction,
            strength=strength,
            score=round(difference, 2),
            reason=reason,
        )