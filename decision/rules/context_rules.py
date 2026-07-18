from typing import List

from decision.decision import EvidenceResult

from market_context.market_context_snapshot import (
    ORBState,
    MarketRegime,
)


class ContextRules:
    """
    Context scoring rules.

    Context Rules evaluate whether the current
    market environment supports a trade setup.

    These rules NEVER block trading.

    They contribute only to:
        - Bull Score
        - Bear Score
        - Confidence
    """

    # ============================================================
    # Weight Configuration (Frozen v2)
    # ============================================================

    WEIGHTS = {
        "ORB": 12,
        "Gap": 8,
        "PCR": 5,
        "OI": 3,
        "Regime": 2,
    }

    # ============================================================
    # PCR Thresholds (Frozen v2)
    # ============================================================

    PCR_STRONG_BULL = 1.30
    PCR_MILD_BULL = 1.10
    PCR_MILD_BEAR = 0.90
    PCR_STRONG_BEAR = 0.70

    PCR_STRONG_SCORE = 5
    PCR_MILD_SCORE = 3

    # ============================================================
    # Gap Thresholds (Frozen v2)
    # ============================================================

    GAP_STRONG_UP = 0.50
    GAP_MILD_UP = 0.15

    GAP_MILD_DOWN = -0.15
    GAP_STRONG_DOWN = -0.50

    GAP_STRONG_SCORE = 6
    GAP_MILD_SCORE = 8

    def evaluate(
        self,
        market_context,
    ) -> List[EvidenceResult]:

        results = []

        # ============================================================
        # ORB
        # ============================================================

        bull = 0.0
        bear = 0.0

        if market_context.orb_state == ORBState.BREAKOUT:
            bull = self.WEIGHTS["ORB"]

        elif market_context.orb_state == ORBState.BREAKDOWN:
            bear = self.WEIGHTS["ORB"]

        results.append(
            EvidenceResult(
                name="ORB",
                bull_score=bull,
                bear_score=bear,
                reason=f"ORB State = {market_context.orb_state.name}",
            )
        )

        # ============================================================
        # Gap (Frozen v2)
        # ============================================================

        bull = 0.0
        bear = 0.0

        classification = "Neutral"

        if market_context.gap_percent > self.GAP_STRONG_UP:

            bull = self.GAP_STRONG_SCORE
            classification = "Strong Gap Up"

        elif market_context.gap_percent >= self.GAP_MILD_UP:

            bull = self.GAP_MILD_SCORE
            classification = "Mild Gap Up"

        elif market_context.gap_percent < self.GAP_STRONG_DOWN:

            bear = self.GAP_STRONG_SCORE
            classification = "Strong Gap Down"

        elif market_context.gap_percent <= self.GAP_MILD_DOWN:

            bear = self.GAP_MILD_SCORE
            classification = "Mild Gap Down"

        results.append(
            EvidenceResult(
                name="Gap",
                bull_score=bull,
                bear_score=bear,
                reason=(
                    f"Gap = {market_context.gap_percent:.2f}% "
                    f"({classification})"
                ),
            )
        )

        # ============================================================
        # PCR (Frozen v2)
        # ============================================================

        bull = 0.0
        bear = 0.0

        if market_context.pcr > self.PCR_STRONG_BULL:

            bull = self.PCR_STRONG_SCORE

        elif market_context.pcr > self.PCR_MILD_BULL:

            bull = self.PCR_MILD_SCORE

        elif market_context.pcr < self.PCR_STRONG_BEAR:

            bear = self.PCR_STRONG_SCORE

        elif market_context.pcr < self.PCR_MILD_BEAR:

            bear = self.PCR_MILD_SCORE

        results.append(
            EvidenceResult(
                name="PCR",
                bull_score=bull,
                bear_score=bear,
                reason=f"PCR = {market_context.pcr:.2f}",
            )
        )

        # ============================================================
        # OI Bias
        # ============================================================

        bull = 0.0
        bear = 0.0

        if market_context.oi_bias > 0:
            bull = self.WEIGHTS["OI"]

        elif market_context.oi_bias < 0:
            bear = self.WEIGHTS["OI"]

        results.append(
            EvidenceResult(
                name="OI Bias",
                bull_score=bull,
                bear_score=bear,
                reason=f"OI Bias = {market_context.oi_bias:.2f}",
            )
        )

        # ============================================================
        # Regime
        # ============================================================

        bull = 0.0
        bear = 0.0

        if market_context.regime == MarketRegime.TRENDING:
            bull = self.WEIGHTS["Regime"]

        results.append(
            EvidenceResult(
                name="Regime",
                bull_score=bull,
                bear_score=bear,
                reason=f"Regime = {market_context.regime.name}",
            )
        )

        return results