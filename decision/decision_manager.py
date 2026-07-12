from decision.decision import (
    DecisionDirection,
    DecisionAction,
    TradePermission,
    RiskLevel,
)

from decision.decision_snapshot import DecisionSnapshot

from decision.rules.gate_rules import GateRules
from decision.rules.technical_rules import TechnicalRules
from decision.rules.context_rules import ContextRules
from decision.rules.bias_rules import BiasRules


class DecisionManager:
    """
    Quant Decision Engine (QDE)

    Responsibilities
    ----------------
    1. Evaluate gate rules.
    2. Evaluate all scoring rules.
    3. Aggregate Bull/Bear scores.
    4. Calculate confidence.
    5. Apply gate overrides.
    6. Produce immutable DecisionSnapshot.

    This is the ONLY class allowed to make
    a trading decision.
    """

    # ----------------------------------------------------------
    # Constructor
    # ----------------------------------------------------------

    def __init__(self):

        self.gate_rules = GateRules()

        self.technical_rules = TechnicalRules()

        self.context_rules = ContextRules()

        self.bias_rules = BiasRules()

    # ----------------------------------------------------------
    # Public API
    # ----------------------------------------------------------

    def evaluate(
        self,
        evidence_snapshot,
        market_context,
    ) -> DecisionSnapshot:

        # ======================================================
        # Stage 1
        # Evaluate Gate Rules
        # ======================================================

        gate_results = tuple(
            self.gate_rules.evaluate(
                market_context
            )
        )

        blocked_by = tuple(
            gate.name
            for gate in gate_results
            if not gate.passed
        )

        blocked = len(blocked_by) > 0

        # ======================================================
        # Stage 2
        # Evaluate Technical Rules
        # ======================================================

        technical_results = tuple(
            self.technical_rules.evaluate(
                evidence_snapshot
            )
        )

        # ======================================================
        # Stage 3
        # Evaluate Context Rules
        # ======================================================

        context_results = tuple(
            self.context_rules.evaluate(
                market_context
            )
        )

        # ======================================================
        # Stage 4
        # Evaluate Bias Rules
        # ======================================================

        bias_results = tuple(
            self.bias_rules.evaluate(
                evidence_snapshot
            )
        )

        # ======================================================
        # Combine Evidence
        # ======================================================

        evidence_results = (
            technical_results
            + context_results
            + bias_results
        )

        # ======================================================
        # Bull Score
        # ======================================================

        bull_score = round(
            sum(
                evidence.bull_score
                for evidence in evidence_results
            ),
            2,
        )

        # ======================================================
        # Bear Score
        # ======================================================

        bear_score = round(
            sum(
                evidence.bear_score
                for evidence in evidence_results
            ),
            2,
        )

        # ======================================================
        # Raw Confidence
        #
        # Confidence measures how strongly one
        # side dominates the other.
        # ======================================================

        raw_confidence = round(
            abs(
                bull_score - bear_score
            ),
            2,
        )

        # ======================================================
        # Apply Gate Override
        # ======================================================

        if blocked:

            confidence = 0.0

        else:

            confidence = raw_confidence

        # ======================================================
        # Final Decision
        # ======================================================

        if blocked:

            direction = DecisionDirection.NO_TRADE

            action = DecisionAction.NONE

            permission = TradePermission.BLOCK

        else:

            if confidence < 20:

                direction = DecisionDirection.NO_TRADE

                action = DecisionAction.NONE

                permission = TradePermission.BLOCK

            elif bull_score > bear_score:

                direction = DecisionDirection.BUY_CALL

                action = DecisionAction.ENTER

                permission = TradePermission.ALLOW

            elif bear_score > bull_score:

                direction = DecisionDirection.BUY_PUT

                action = DecisionAction.ENTER

                permission = TradePermission.ALLOW

            else:

                direction = DecisionDirection.NO_TRADE

                action = DecisionAction.NONE

                permission = TradePermission.BLOCK

        # ======================================================
        # Risk
        # ======================================================

        if blocked:

            risk = RiskLevel.HIGH

        else:

            if confidence >= 60:

                risk = RiskLevel.LOW

            elif confidence >= 35:

                risk = RiskLevel.MEDIUM

            else:

                risk = RiskLevel.HIGH

        # ======================================================
        # Reasons
        # ======================================================

        reasons = tuple(
            evidence.reason
            for evidence in evidence_results
        )

        gate_reasons = tuple(
            gate.reason
            for gate in gate_results
            if not gate.passed
        )

        reasons += gate_reasons

        # ======================================================
        # Snapshot
        # ======================================================

        return DecisionSnapshot(

            direction=direction,

            action=action,

            permission=permission,

            risk=risk,

            blocked=blocked,

            blocked_by=blocked_by,

            bull_score=bull_score,

            bear_score=bear_score,

            confidence=confidence,

            gate_results=gate_results,

            evidence_results=evidence_results,

            reasons=reasons,

        )