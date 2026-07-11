from evidence.evidence import (
    Evidence,
    EvidenceDirection,
    EvidenceStrength,
)


class VWAPProvider:
    """
    Responsibility:
        Convert VWAP values into standardized evidence.

    Not Responsible:
        - VWAP calculation
        - Decision making
    """

    def evaluate(
        self,
        collected_data,
        indicator_snapshot,
    ) -> Evidence:

        current_price = collected_data.price_quote.last_price

        vwap = indicator_snapshot.vwap

        distance = current_price - vwap

        distance_percent = (
            distance / vwap
        ) * 100

        # --------------------------------------------------
        # Direction
        # --------------------------------------------------

        if abs(distance_percent) < 0.05:
            direction = EvidenceDirection.NEUTRAL

        elif distance_percent > 0:
            direction = EvidenceDirection.BULLISH

        else:
            direction = EvidenceDirection.BEARISH

        # --------------------------------------------------
        # Strength
        # --------------------------------------------------

        score = abs(distance_percent)

        if score < 0.05:
            strength = EvidenceStrength.WEAK

        elif score < 0.25:
            strength = EvidenceStrength.MODERATE

        else:
            strength = EvidenceStrength.STRONG

        # --------------------------------------------------
        # Reason
        # --------------------------------------------------

        reason = (
            f"Price={current_price:.2f}, "
            f"VWAP={vwap:.2f}, "
            f"Distance={distance_percent:.2f}%"
        )

        return Evidence(
            name="VWAP",
            direction=direction,
            strength=strength,
            score=round(score, 2),
            reason=reason,
        )