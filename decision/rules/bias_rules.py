from typing import List

from decision.decision import EvidenceResult
from evidence.evidence import (
    EvidenceDirection,
    EvidenceStrength,
)


class BiasRules:
    """
    Bias scoring rules.

    These rules evaluate higher-level market bias
    from non-technical evidence.

    They NEVER block trading.

    They contribute only to:
        - Bull Score
        - Bear Score
        - Confidence
    """

    # ============================================================
    # Weight Configuration (Frozen v1)
    # ============================================================

    WEIGHTS = {
        "Market Context": 10,
        "Institutional": 6,
        "Global Market": 5,
        "News": 2,
        "Macro": 2,
    }

    STRENGTH_FACTOR = {
        EvidenceStrength.WEAK: 0.50,
        EvidenceStrength.MODERATE: 0.75,
        EvidenceStrength.STRONG: 1.00,
        EvidenceStrength.UNKNOWN: 0.00,
    }

    def evaluate(
        self,
        evidence_snapshot,
    ) -> List[EvidenceResult]:

        results = []

        bias_evidence = [
            evidence_snapshot.market_context,
            evidence_snapshot.institutional,
            evidence_snapshot.global_market,
            evidence_snapshot.news,
            evidence_snapshot.macro,
        ]

        for evidence in bias_evidence:

            weight = self.WEIGHTS.get(
                evidence.name,
                0,
            )

            multiplier = self.STRENGTH_FACTOR.get(
                evidence.strength,
                0.0,
            )

            score = weight * multiplier

            bull_score = 0.0
            bear_score = 0.0

            if evidence.direction == EvidenceDirection.BULLISH:
                bull_score = score

            elif evidence.direction == EvidenceDirection.BEARISH:
                bear_score = score

            results.append(
                EvidenceResult(
                    name=evidence.name,
                    bull_score=round(bull_score, 2),
                    bear_score=round(bear_score, 2),
                    reason=evidence.reason,
                )
            )

        return results