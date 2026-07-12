from dataclasses import dataclass
from typing import Tuple

from decision.decision import (
    DecisionDirection,
    DecisionAction,
    TradePermission,
    RiskLevel,
    GateResult,
    EvidenceResult,
)


@dataclass(frozen=True)
class DecisionSnapshot:
    """
    Final immutable decision produced by the
    Quant Decision Engine (QDE).

    This is the ONLY object consumed by the
    Strategy Engine.

    It contains:

    - Final trading decision
    - Risk information
    - Confidence
    - Complete decision trace
    """

    # ==========================================================
    # Final Decision
    # ==========================================================

    direction: DecisionDirection

    action: DecisionAction

    permission: TradePermission

    risk: RiskLevel

    blocked: bool

    blocked_by: Tuple[str, ...]

    # ==========================================================
    # Decision Scores
    # ==========================================================

    bull_score: float

    bear_score: float

    confidence: float

    # ==========================================================
    # Decision Trace
    # ==========================================================

    gate_results: Tuple[GateResult, ...]

    evidence_results: Tuple[EvidenceResult, ...]

    reasons: Tuple[str, ...]