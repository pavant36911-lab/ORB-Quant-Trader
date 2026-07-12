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
    # Weight Configuration (Frozen v1)
    # ============================================================

    WEIGHTS = {
        "ORB": 12,
        "Gap": 8,
        "PCR": 5,
        "OI": 3,
        "Regime": 2,
    }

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
        # Gap
        # ============================================================

        bull = 0.0
        bear = 0.0

        if market_context.gap_percent > 0:
            bull = self.WEIGHTS["Gap"]

        elif market_context.gap_percent < 0:
            bear = self.WEIGHTS["Gap"]

        results.append(
            EvidenceResult(
                name="Gap",
                bull_score=bull,
                bear_score=bear,
                reason=f"Gap = {market_context.gap_percent:.2f}%",
            )
        )

        # ============================================================
        # PCR
        # ============================================================

        bull = 0.0
        bear = 0.0

        if market_context.pcr > 1.0:
            bull = self.WEIGHTS["PCR"]

        elif market_context.pcr < 1.0:
            bear = self.WEIGHTS["PCR"]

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